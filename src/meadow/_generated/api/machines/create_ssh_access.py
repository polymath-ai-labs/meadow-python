from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.ssh_access import SshAccess
from ...models.ssh_access_request import SshAccessRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    machine_id: str,
    *,
    body: SshAccessRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/machines/{machine_id}/ssh".format(
            machine_id=quote(str(machine_id), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | SshAccess:
    if response.status_code == 200:
        response_200 = SshAccess.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())

        return response_409

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())

        return response_502

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | SshAccess]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    machine_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SshAccessRequest | Unset = UNSET,
) -> Response[Error | SshAccess]:
    """ Get SSH access to a machine

     Returns what an SSH client needs to connect. The machine must have been created
    with `ssh: true`. Otherwise this returns 404 with `code: ssh_not_enabled`, which
    tells it apart from a machine that does not exist. The body is optional.

    Meadow returns the provider's address and does not proxy SSH. Port forwarding
    (`ssh -L`) reaches any port in the machine.

    The response is a credential: anyone holding it can log in until `expires_at`.
    Do not log it. Each call returns a new credential.

    The providers differ:

    - Daytona. The credential is the `username`, which is a token.
      `private_key` and `host_key` are null, so a client cannot pin the server.
      `expires_at` is the token's expiry, about one hour ahead.
    - Modal. `username` is `root`, `private_key` is a new OpenSSH key and `host_key`
      is the server's public key. `port` is not 22. `expires_at` is the machine's
      own `expires_at`. Meadow appends each new managed key to
      `/root/.ssh/authorized_keys` and retains up to 16 recent managed keys
      alongside keys already in the image, so concurrent and reused sessions keep
      working until the machine ends or older managed keys age past the 16-key
      cap. Meadow starts `sshd` in the machine. An image without `sshd` needs
      `apt-get` and network access to install it. Put `openssh-server` in the image
      when an allow list blocks the package mirror. Modal cannot serve SSH with
      `network.block_all`, and is skipped at create for that combination.

    The feature flag `sandbox-ssh-providers` (off by default) adds:

    - `ttl_seconds` in the body, from 60 to 86400. Without the flag a body with
      `ttl_seconds` returns 403 `feature_disabled`.
    - A cap at the machine's end: no credential outlives the machine's `expires_at`.
      A machine that ends in less than a minute returns 409 with
      `code: ssh_machine_ending`.
    - `DELETE` on this path, which revokes every SSH credential of the machine.
    - Daytona Linux: the token lasts `ttl_seconds`, one hour by default, at most a
      day, rounded down to whole minutes. `DELETE` revokes every token.
    - Daytona macOS: SSH through Daytona's SSH gateway, usually port 2222. The
      `username` is a machine token limited to SSH. It cannot be revoked, so it
      lasts at most 15 minutes (the default too), and `DELETE` returns 400.
      A session that is already open is not closed when the token expires.
    - InstaBox: the `username` is an InstaBox SSH token. It lasts 15 minutes by
      default, at most an hour. `host_key` is null and `host_key_fingerprint` is
      the server key's SHA256 fingerprint, which `ssh` shows on first connect.
      `DELETE` revokes every token and closes their sessions. Deleting the
      machine revokes them too.
    - Modal: `ttl_seconds` shorter than the machine's remaining life returns 400,
      because Meadow cannot remove the key at that time.

    A client that pins `host_key` must offer only that key's algorithm. OpenSSH does
    this from `known_hosts`.

    Scope: `machines`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/machines/$MACHINE_ID/ssh" \\
      -H "Authorization: Bearer $MEADOW_API_KEY"
    ```

    Args:
        machine_id (str):
        body (SshAccessRequest | Unset): Optional SSH access options.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SshAccess]
     """

    kwargs = _get_kwargs(
        machine_id=machine_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    machine_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SshAccessRequest | Unset = UNSET,
) -> Error | SshAccess | None:
    """ Get SSH access to a machine

     Returns what an SSH client needs to connect. The machine must have been created
    with `ssh: true`. Otherwise this returns 404 with `code: ssh_not_enabled`, which
    tells it apart from a machine that does not exist. The body is optional.

    Meadow returns the provider's address and does not proxy SSH. Port forwarding
    (`ssh -L`) reaches any port in the machine.

    The response is a credential: anyone holding it can log in until `expires_at`.
    Do not log it. Each call returns a new credential.

    The providers differ:

    - Daytona. The credential is the `username`, which is a token.
      `private_key` and `host_key` are null, so a client cannot pin the server.
      `expires_at` is the token's expiry, about one hour ahead.
    - Modal. `username` is `root`, `private_key` is a new OpenSSH key and `host_key`
      is the server's public key. `port` is not 22. `expires_at` is the machine's
      own `expires_at`. Meadow appends each new managed key to
      `/root/.ssh/authorized_keys` and retains up to 16 recent managed keys
      alongside keys already in the image, so concurrent and reused sessions keep
      working until the machine ends or older managed keys age past the 16-key
      cap. Meadow starts `sshd` in the machine. An image without `sshd` needs
      `apt-get` and network access to install it. Put `openssh-server` in the image
      when an allow list blocks the package mirror. Modal cannot serve SSH with
      `network.block_all`, and is skipped at create for that combination.

    The feature flag `sandbox-ssh-providers` (off by default) adds:

    - `ttl_seconds` in the body, from 60 to 86400. Without the flag a body with
      `ttl_seconds` returns 403 `feature_disabled`.
    - A cap at the machine's end: no credential outlives the machine's `expires_at`.
      A machine that ends in less than a minute returns 409 with
      `code: ssh_machine_ending`.
    - `DELETE` on this path, which revokes every SSH credential of the machine.
    - Daytona Linux: the token lasts `ttl_seconds`, one hour by default, at most a
      day, rounded down to whole minutes. `DELETE` revokes every token.
    - Daytona macOS: SSH through Daytona's SSH gateway, usually port 2222. The
      `username` is a machine token limited to SSH. It cannot be revoked, so it
      lasts at most 15 minutes (the default too), and `DELETE` returns 400.
      A session that is already open is not closed when the token expires.
    - InstaBox: the `username` is an InstaBox SSH token. It lasts 15 minutes by
      default, at most an hour. `host_key` is null and `host_key_fingerprint` is
      the server key's SHA256 fingerprint, which `ssh` shows on first connect.
      `DELETE` revokes every token and closes their sessions. Deleting the
      machine revokes them too.
    - Modal: `ttl_seconds` shorter than the machine's remaining life returns 400,
      because Meadow cannot remove the key at that time.

    A client that pins `host_key` must offer only that key's algorithm. OpenSSH does
    this from `known_hosts`.

    Scope: `machines`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/machines/$MACHINE_ID/ssh" \\
      -H "Authorization: Bearer $MEADOW_API_KEY"
    ```

    Args:
        machine_id (str):
        body (SshAccessRequest | Unset): Optional SSH access options.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SshAccess
     """

    return sync_detailed(
        machine_id=machine_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    machine_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SshAccessRequest | Unset = UNSET,
) -> Response[Error | SshAccess]:
    """ Get SSH access to a machine

     Returns what an SSH client needs to connect. The machine must have been created
    with `ssh: true`. Otherwise this returns 404 with `code: ssh_not_enabled`, which
    tells it apart from a machine that does not exist. The body is optional.

    Meadow returns the provider's address and does not proxy SSH. Port forwarding
    (`ssh -L`) reaches any port in the machine.

    The response is a credential: anyone holding it can log in until `expires_at`.
    Do not log it. Each call returns a new credential.

    The providers differ:

    - Daytona. The credential is the `username`, which is a token.
      `private_key` and `host_key` are null, so a client cannot pin the server.
      `expires_at` is the token's expiry, about one hour ahead.
    - Modal. `username` is `root`, `private_key` is a new OpenSSH key and `host_key`
      is the server's public key. `port` is not 22. `expires_at` is the machine's
      own `expires_at`. Meadow appends each new managed key to
      `/root/.ssh/authorized_keys` and retains up to 16 recent managed keys
      alongside keys already in the image, so concurrent and reused sessions keep
      working until the machine ends or older managed keys age past the 16-key
      cap. Meadow starts `sshd` in the machine. An image without `sshd` needs
      `apt-get` and network access to install it. Put `openssh-server` in the image
      when an allow list blocks the package mirror. Modal cannot serve SSH with
      `network.block_all`, and is skipped at create for that combination.

    The feature flag `sandbox-ssh-providers` (off by default) adds:

    - `ttl_seconds` in the body, from 60 to 86400. Without the flag a body with
      `ttl_seconds` returns 403 `feature_disabled`.
    - A cap at the machine's end: no credential outlives the machine's `expires_at`.
      A machine that ends in less than a minute returns 409 with
      `code: ssh_machine_ending`.
    - `DELETE` on this path, which revokes every SSH credential of the machine.
    - Daytona Linux: the token lasts `ttl_seconds`, one hour by default, at most a
      day, rounded down to whole minutes. `DELETE` revokes every token.
    - Daytona macOS: SSH through Daytona's SSH gateway, usually port 2222. The
      `username` is a machine token limited to SSH. It cannot be revoked, so it
      lasts at most 15 minutes (the default too), and `DELETE` returns 400.
      A session that is already open is not closed when the token expires.
    - InstaBox: the `username` is an InstaBox SSH token. It lasts 15 minutes by
      default, at most an hour. `host_key` is null and `host_key_fingerprint` is
      the server key's SHA256 fingerprint, which `ssh` shows on first connect.
      `DELETE` revokes every token and closes their sessions. Deleting the
      machine revokes them too.
    - Modal: `ttl_seconds` shorter than the machine's remaining life returns 400,
      because Meadow cannot remove the key at that time.

    A client that pins `host_key` must offer only that key's algorithm. OpenSSH does
    this from `known_hosts`.

    Scope: `machines`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/machines/$MACHINE_ID/ssh" \\
      -H "Authorization: Bearer $MEADOW_API_KEY"
    ```

    Args:
        machine_id (str):
        body (SshAccessRequest | Unset): Optional SSH access options.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SshAccess]
     """

    kwargs = _get_kwargs(
        machine_id=machine_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    machine_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SshAccessRequest | Unset = UNSET,
) -> Error | SshAccess | None:
    """ Get SSH access to a machine

     Returns what an SSH client needs to connect. The machine must have been created
    with `ssh: true`. Otherwise this returns 404 with `code: ssh_not_enabled`, which
    tells it apart from a machine that does not exist. The body is optional.

    Meadow returns the provider's address and does not proxy SSH. Port forwarding
    (`ssh -L`) reaches any port in the machine.

    The response is a credential: anyone holding it can log in until `expires_at`.
    Do not log it. Each call returns a new credential.

    The providers differ:

    - Daytona. The credential is the `username`, which is a token.
      `private_key` and `host_key` are null, so a client cannot pin the server.
      `expires_at` is the token's expiry, about one hour ahead.
    - Modal. `username` is `root`, `private_key` is a new OpenSSH key and `host_key`
      is the server's public key. `port` is not 22. `expires_at` is the machine's
      own `expires_at`. Meadow appends each new managed key to
      `/root/.ssh/authorized_keys` and retains up to 16 recent managed keys
      alongside keys already in the image, so concurrent and reused sessions keep
      working until the machine ends or older managed keys age past the 16-key
      cap. Meadow starts `sshd` in the machine. An image without `sshd` needs
      `apt-get` and network access to install it. Put `openssh-server` in the image
      when an allow list blocks the package mirror. Modal cannot serve SSH with
      `network.block_all`, and is skipped at create for that combination.

    The feature flag `sandbox-ssh-providers` (off by default) adds:

    - `ttl_seconds` in the body, from 60 to 86400. Without the flag a body with
      `ttl_seconds` returns 403 `feature_disabled`.
    - A cap at the machine's end: no credential outlives the machine's `expires_at`.
      A machine that ends in less than a minute returns 409 with
      `code: ssh_machine_ending`.
    - `DELETE` on this path, which revokes every SSH credential of the machine.
    - Daytona Linux: the token lasts `ttl_seconds`, one hour by default, at most a
      day, rounded down to whole minutes. `DELETE` revokes every token.
    - Daytona macOS: SSH through Daytona's SSH gateway, usually port 2222. The
      `username` is a machine token limited to SSH. It cannot be revoked, so it
      lasts at most 15 minutes (the default too), and `DELETE` returns 400.
      A session that is already open is not closed when the token expires.
    - InstaBox: the `username` is an InstaBox SSH token. It lasts 15 minutes by
      default, at most an hour. `host_key` is null and `host_key_fingerprint` is
      the server key's SHA256 fingerprint, which `ssh` shows on first connect.
      `DELETE` revokes every token and closes their sessions. Deleting the
      machine revokes them too.
    - Modal: `ttl_seconds` shorter than the machine's remaining life returns 400,
      because Meadow cannot remove the key at that time.

    A client that pins `host_key` must offer only that key's algorithm. OpenSSH does
    this from `known_hosts`.

    Scope: `machines`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/machines/$MACHINE_ID/ssh" \\
      -H "Authorization: Bearer $MEADOW_API_KEY"
    ```

    Args:
        machine_id (str):
        body (SshAccessRequest | Unset): Optional SSH access options.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SshAccess
     """

    return (
        await asyncio_detailed(
            machine_id=machine_id,
            client=client,
            body=body,
        )
    ).parsed
