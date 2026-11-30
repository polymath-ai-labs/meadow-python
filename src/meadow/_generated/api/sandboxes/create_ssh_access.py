from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.ssh_access import SshAccess
from ...types import Response


def _get_kwargs(
    sandbox_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/sandboxes/{sandbox_id}/ssh".format(
            sandbox_id=quote(str(sandbox_id), safe=""),
        ),
    }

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
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | SshAccess]:
    """ Get SSH access to a sandbox

     Returns what an SSH client needs to connect. The sandbox must have been created
    with `ssh: true`. Otherwise this returns 404 with `code: ssh_not_enabled`, which
    tells it apart from a sandbox that does not exist. The request has no body.

    Meadow returns the vendor's address and does not proxy SSH. Port forwarding
    (`ssh -L`) reaches any port in the sandbox.

    The response is a credential: anyone holding it can log in until `expires_at`.
    Do not log it. Each call returns a new credential, and the credential from the
    previous call stops working on both vendors.

    The vendors differ:

    - Daytona. The credential is the `username`, which is a token.
      `private_key` and `host_key` are null, so a client cannot pin the server.
      `expires_at` is the token's expiry, about one hour ahead.
    - Modal. `username` is `root`, `private_key` is a new OpenSSH key and `host_key`
      is the server's public key. `port` is not 22. `expires_at` is the sandbox's
      own `expires_at`: the key works until the sandbox ends or the next call.
      Keys already in the image's `/root/.ssh/authorized_keys` are kept. Meadow
      starts `sshd` in the sandbox. An image without `sshd` needs
      `apt-get` and network access to install it. Put `openssh-server` in the image
      when an allow list blocks the package mirror. Modal cannot serve SSH with
      `network.block_all`, and is skipped at create for that combination.

    A client that pins `host_key` must offer only that key's algorithm. OpenSSH does
    this from `known_hosts`.

    Scope: `sandboxes`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/ssh" \\
      -H "Authorization: Bearer $MEADOW_API_KEY"
    ```

    Args:
        sandbox_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SshAccess]
     """

    kwargs = _get_kwargs(
        sandbox_id=sandbox_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Error | SshAccess | None:
    """ Get SSH access to a sandbox

     Returns what an SSH client needs to connect. The sandbox must have been created
    with `ssh: true`. Otherwise this returns 404 with `code: ssh_not_enabled`, which
    tells it apart from a sandbox that does not exist. The request has no body.

    Meadow returns the vendor's address and does not proxy SSH. Port forwarding
    (`ssh -L`) reaches any port in the sandbox.

    The response is a credential: anyone holding it can log in until `expires_at`.
    Do not log it. Each call returns a new credential, and the credential from the
    previous call stops working on both vendors.

    The vendors differ:

    - Daytona. The credential is the `username`, which is a token.
      `private_key` and `host_key` are null, so a client cannot pin the server.
      `expires_at` is the token's expiry, about one hour ahead.
    - Modal. `username` is `root`, `private_key` is a new OpenSSH key and `host_key`
      is the server's public key. `port` is not 22. `expires_at` is the sandbox's
      own `expires_at`: the key works until the sandbox ends or the next call.
      Keys already in the image's `/root/.ssh/authorized_keys` are kept. Meadow
      starts `sshd` in the sandbox. An image without `sshd` needs
      `apt-get` and network access to install it. Put `openssh-server` in the image
      when an allow list blocks the package mirror. Modal cannot serve SSH with
      `network.block_all`, and is skipped at create for that combination.

    A client that pins `host_key` must offer only that key's algorithm. OpenSSH does
    this from `known_hosts`.

    Scope: `sandboxes`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/ssh" \\
      -H "Authorization: Bearer $MEADOW_API_KEY"
    ```

    Args:
        sandbox_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SshAccess
     """

    return sync_detailed(
        sandbox_id=sandbox_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | SshAccess]:
    """ Get SSH access to a sandbox

     Returns what an SSH client needs to connect. The sandbox must have been created
    with `ssh: true`. Otherwise this returns 404 with `code: ssh_not_enabled`, which
    tells it apart from a sandbox that does not exist. The request has no body.

    Meadow returns the vendor's address and does not proxy SSH. Port forwarding
    (`ssh -L`) reaches any port in the sandbox.

    The response is a credential: anyone holding it can log in until `expires_at`.
    Do not log it. Each call returns a new credential, and the credential from the
    previous call stops working on both vendors.

    The vendors differ:

    - Daytona. The credential is the `username`, which is a token.
      `private_key` and `host_key` are null, so a client cannot pin the server.
      `expires_at` is the token's expiry, about one hour ahead.
    - Modal. `username` is `root`, `private_key` is a new OpenSSH key and `host_key`
      is the server's public key. `port` is not 22. `expires_at` is the sandbox's
      own `expires_at`: the key works until the sandbox ends or the next call.
      Keys already in the image's `/root/.ssh/authorized_keys` are kept. Meadow
      starts `sshd` in the sandbox. An image without `sshd` needs
      `apt-get` and network access to install it. Put `openssh-server` in the image
      when an allow list blocks the package mirror. Modal cannot serve SSH with
      `network.block_all`, and is skipped at create for that combination.

    A client that pins `host_key` must offer only that key's algorithm. OpenSSH does
    this from `known_hosts`.

    Scope: `sandboxes`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/ssh" \\
      -H "Authorization: Bearer $MEADOW_API_KEY"
    ```

    Args:
        sandbox_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SshAccess]
     """

    kwargs = _get_kwargs(
        sandbox_id=sandbox_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Error | SshAccess | None:
    """ Get SSH access to a sandbox

     Returns what an SSH client needs to connect. The sandbox must have been created
    with `ssh: true`. Otherwise this returns 404 with `code: ssh_not_enabled`, which
    tells it apart from a sandbox that does not exist. The request has no body.

    Meadow returns the vendor's address and does not proxy SSH. Port forwarding
    (`ssh -L`) reaches any port in the sandbox.

    The response is a credential: anyone holding it can log in until `expires_at`.
    Do not log it. Each call returns a new credential, and the credential from the
    previous call stops working on both vendors.

    The vendors differ:

    - Daytona. The credential is the `username`, which is a token.
      `private_key` and `host_key` are null, so a client cannot pin the server.
      `expires_at` is the token's expiry, about one hour ahead.
    - Modal. `username` is `root`, `private_key` is a new OpenSSH key and `host_key`
      is the server's public key. `port` is not 22. `expires_at` is the sandbox's
      own `expires_at`: the key works until the sandbox ends or the next call.
      Keys already in the image's `/root/.ssh/authorized_keys` are kept. Meadow
      starts `sshd` in the sandbox. An image without `sshd` needs
      `apt-get` and network access to install it. Put `openssh-server` in the image
      when an allow list blocks the package mirror. Modal cannot serve SSH with
      `network.block_all`, and is skipped at create for that combination.

    A client that pins `host_key` must offer only that key's algorithm. OpenSSH does
    this from `known_hosts`.

    Scope: `sandboxes`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/ssh" \\
      -H "Authorization: Bearer $MEADOW_API_KEY"
    ```

    Args:
        sandbox_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SshAccess
     """

    return (
        await asyncio_detailed(
            sandbox_id=sandbox_id,
            client=client,
        )
    ).parsed
