from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.list_sandboxes_response_200 import ListSandboxesResponse200
from ...models.sandbox_status import SandboxStatus
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    status: SandboxStatus | Unset = UNSET,
    label: list[str] | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status.value

    params["status"] = json_status

    json_label: list[str] | Unset = UNSET
    if not isinstance(label, Unset):
        json_label = label

    params["label"] = json_label

    params["limit"] = limit

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/sandboxes",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | ListSandboxesResponse200:
    if response.status_code == 200:
        response_200 = ListSandboxesResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | ListSandboxesResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    status: SandboxStatus | Unset = UNSET,
    label: list[str] | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
) -> Response[Error | ListSandboxesResponse200]:
    """List sandboxes

     Returns the sandboxes of the key's project, newest first, including ones that
    have ended. Filter by `status` and by labels. This call does not reset any
    sandbox's idle timer, so it is the right call for a dashboard or a poller.

    Scope: `sandboxes`.

    Args:
        status (SandboxStatus | Unset): - `creating`: accepted. Meadow is trying vendors.
            - `running`: ready for exec, file, port, and SSH calls.
            - `terminating`: delete was asked for and the vendor has not confirmed yet.
            - `terminated`: ended by delete, by `timeout_seconds`, by the idle timeout, or by
              the vendor at its own lifetime limit.
            - `failed`: no vendor could create it, or the vendor lost it while it ran. See
              `failure_reason`.
        label (list[str] | Unset):
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListSandboxesResponse200]
    """

    kwargs = _get_kwargs(
        status=status,
        label=label,
        limit=limit,
        cursor=cursor,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    status: SandboxStatus | Unset = UNSET,
    label: list[str] | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
) -> Error | ListSandboxesResponse200 | None:
    """List sandboxes

     Returns the sandboxes of the key's project, newest first, including ones that
    have ended. Filter by `status` and by labels. This call does not reset any
    sandbox's idle timer, so it is the right call for a dashboard or a poller.

    Scope: `sandboxes`.

    Args:
        status (SandboxStatus | Unset): - `creating`: accepted. Meadow is trying vendors.
            - `running`: ready for exec, file, port, and SSH calls.
            - `terminating`: delete was asked for and the vendor has not confirmed yet.
            - `terminated`: ended by delete, by `timeout_seconds`, by the idle timeout, or by
              the vendor at its own lifetime limit.
            - `failed`: no vendor could create it, or the vendor lost it while it ran. See
              `failure_reason`.
        label (list[str] | Unset):
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListSandboxesResponse200
    """

    return sync_detailed(
        client=client,
        status=status,
        label=label,
        limit=limit,
        cursor=cursor,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    status: SandboxStatus | Unset = UNSET,
    label: list[str] | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
) -> Response[Error | ListSandboxesResponse200]:
    """List sandboxes

     Returns the sandboxes of the key's project, newest first, including ones that
    have ended. Filter by `status` and by labels. This call does not reset any
    sandbox's idle timer, so it is the right call for a dashboard or a poller.

    Scope: `sandboxes`.

    Args:
        status (SandboxStatus | Unset): - `creating`: accepted. Meadow is trying vendors.
            - `running`: ready for exec, file, port, and SSH calls.
            - `terminating`: delete was asked for and the vendor has not confirmed yet.
            - `terminated`: ended by delete, by `timeout_seconds`, by the idle timeout, or by
              the vendor at its own lifetime limit.
            - `failed`: no vendor could create it, or the vendor lost it while it ran. See
              `failure_reason`.
        label (list[str] | Unset):
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListSandboxesResponse200]
    """

    kwargs = _get_kwargs(
        status=status,
        label=label,
        limit=limit,
        cursor=cursor,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    status: SandboxStatus | Unset = UNSET,
    label: list[str] | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
) -> Error | ListSandboxesResponse200 | None:
    """List sandboxes

     Returns the sandboxes of the key's project, newest first, including ones that
    have ended. Filter by `status` and by labels. This call does not reset any
    sandbox's idle timer, so it is the right call for a dashboard or a poller.

    Scope: `sandboxes`.

    Args:
        status (SandboxStatus | Unset): - `creating`: accepted. Meadow is trying vendors.
            - `running`: ready for exec, file, port, and SSH calls.
            - `terminating`: delete was asked for and the vendor has not confirmed yet.
            - `terminated`: ended by delete, by `timeout_seconds`, by the idle timeout, or by
              the vendor at its own lifetime limit.
            - `failed`: no vendor could create it, or the vendor lost it while it ran. See
              `failure_reason`.
        label (list[str] | Unset):
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListSandboxesResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            status=status,
            label=label,
            limit=limit,
            cursor=cursor,
        )
    ).parsed
