from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.provider_key_list import ProviderKeyList
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/provider-keys",
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ProviderKeyList:
    if response.status_code == 200:
        response_200 = ProviderKeyList.from_dict(response.json())

        return response_200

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
) -> Response[Error | ProviderKeyList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | ProviderKeyList]:
    """List stored provider credentials

     Returns one entry per stored key, sorted by provider name and then by
    `position`, in one response. Secrets are never returned. `last4` shows the last four
    characters of the key so you can tell which one is stored. For `custom` it always shows `****`.

    An API key sees the keys of its own project. A signed-in person who sends
    `x-meadow-project` sees that project's keys. A signed-in person who sends no
    project sees every key of the projects they may see, each with its
    `project_id`.

    A `daytona`, `modal`, `e2b`, `blaxel`, `vercel`, `instabox`, `boat`, `primeintellect`, `munito`,
    `blacksmith`, `hyperbrowser`, `boxesdev`, `sail`, `openrelay`, `agent37`, `kernel`, `offstage`,
    `starsling`, `digitalocean`, `boxd`, `byoc`, `aws`, `gcp`, `runpod`, `lambda` or `beam` entry also
    carries `machine_health`: whether recent
    machine creates on that provider failed, and whether Meadow is trying it last
    for now. It is read-only.

    Scope: `admin`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProviderKeyList]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> Error | ProviderKeyList | None:
    """List stored provider credentials

     Returns one entry per stored key, sorted by provider name and then by
    `position`, in one response. Secrets are never returned. `last4` shows the last four
    characters of the key so you can tell which one is stored. For `custom` it always shows `****`.

    An API key sees the keys of its own project. A signed-in person who sends
    `x-meadow-project` sees that project's keys. A signed-in person who sends no
    project sees every key of the projects they may see, each with its
    `project_id`.

    A `daytona`, `modal`, `e2b`, `blaxel`, `vercel`, `instabox`, `boat`, `primeintellect`, `munito`,
    `blacksmith`, `hyperbrowser`, `boxesdev`, `sail`, `openrelay`, `agent37`, `kernel`, `offstage`,
    `starsling`, `digitalocean`, `boxd`, `byoc`, `aws`, `gcp`, `runpod`, `lambda` or `beam` entry also
    carries `machine_health`: whether recent
    machine creates on that provider failed, and whether Meadow is trying it last
    for now. It is read-only.

    Scope: `admin`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProviderKeyList
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | ProviderKeyList]:
    """List stored provider credentials

     Returns one entry per stored key, sorted by provider name and then by
    `position`, in one response. Secrets are never returned. `last4` shows the last four
    characters of the key so you can tell which one is stored. For `custom` it always shows `****`.

    An API key sees the keys of its own project. A signed-in person who sends
    `x-meadow-project` sees that project's keys. A signed-in person who sends no
    project sees every key of the projects they may see, each with its
    `project_id`.

    A `daytona`, `modal`, `e2b`, `blaxel`, `vercel`, `instabox`, `boat`, `primeintellect`, `munito`,
    `blacksmith`, `hyperbrowser`, `boxesdev`, `sail`, `openrelay`, `agent37`, `kernel`, `offstage`,
    `starsling`, `digitalocean`, `boxd`, `byoc`, `aws`, `gcp`, `runpod`, `lambda` or `beam` entry also
    carries `machine_health`: whether recent
    machine creates on that provider failed, and whether Meadow is trying it last
    for now. It is read-only.

    Scope: `admin`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProviderKeyList]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> Error | ProviderKeyList | None:
    """List stored provider credentials

     Returns one entry per stored key, sorted by provider name and then by
    `position`, in one response. Secrets are never returned. `last4` shows the last four
    characters of the key so you can tell which one is stored. For `custom` it always shows `****`.

    An API key sees the keys of its own project. A signed-in person who sends
    `x-meadow-project` sees that project's keys. A signed-in person who sends no
    project sees every key of the projects they may see, each with its
    `project_id`.

    A `daytona`, `modal`, `e2b`, `blaxel`, `vercel`, `instabox`, `boat`, `primeintellect`, `munito`,
    `blacksmith`, `hyperbrowser`, `boxesdev`, `sail`, `openrelay`, `agent37`, `kernel`, `offstage`,
    `starsling`, `digitalocean`, `boxd`, `byoc`, `aws`, `gcp`, `runpod`, `lambda` or `beam` entry also
    carries `machine_health`: whether recent
    machine creates on that provider failed, and whether Meadow is trying it last
    for now. It is read-only.

    Scope: `admin`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProviderKeyList
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
