from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.provider_key_copy import ProviderKeyCopy
from ...models.provider_key_copy_list import ProviderKeyCopyList
from ...types import Response


def _get_kwargs(
    project_id: str,
    *,
    body: ProviderKeyCopy,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/projects/{project_id}/provider-keys/copy".format(
            project_id=quote(str(project_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ProviderKeyCopyList:
    if response.status_code == 200:
        response_200 = ProviderKeyCopyList.from_dict(response.json())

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

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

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
) -> Response[Error | ProviderKeyCopyList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    project_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ProviderKeyCopy,
) -> Response[Error | ProviderKeyCopyList]:
    """ Copy provider keys into a project

     Copies provider keys of other projects into this project, as new keys that
    belong to it alone. A provider key belongs to one project, so this is how a
    project starts using a credential another project has. Each copy gets a new
    `id` and the same credential, `last4`, `verified_at`, `disabled` and
    `allowed_models`. It keeps its name when this project has no key of that
    provider by it. Otherwise it takes the name a new key gets: `key-N`, the lowest
    free N from the number of this project's keys of that provider plus one. It goes
    last among this project's keys of its provider. The credential is never returned,
    and a copy changes nothing in the project it came from. Later changes to one key
    do not reach the other. Each copy writes a `provider_key.copied` audit entry.

    All or nothing: a key that does not exist or that you may not see returns 404
    `provider_key_not_found`, a key this project already has returns 400
    `parameter_invalid`, and a provider that would pass 10 keys in this project
    returns 400 `provider_key_limit_reached`. Nothing is copied then.

    Scope: a signed-in person only. People: `owner` and `admin`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/projects/prj_000057e9/provider-keys/copy" \\
      -H "Authorization: Bearer $MEADOW_SESSION_TOKEN" \\
      -H "Content-Type: application/json" \\
      -d '{"key_ids":["pk_3f2a9c0d4b6e4f1a8c7d2e5b9a0c1d2e"]}'
    ```

    Args:
        project_id (str):
        body (ProviderKeyCopy):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProviderKeyCopyList]
     """

    kwargs = _get_kwargs(
        project_id=project_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    project_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ProviderKeyCopy,
) -> Error | ProviderKeyCopyList | None:
    """ Copy provider keys into a project

     Copies provider keys of other projects into this project, as new keys that
    belong to it alone. A provider key belongs to one project, so this is how a
    project starts using a credential another project has. Each copy gets a new
    `id` and the same credential, `last4`, `verified_at`, `disabled` and
    `allowed_models`. It keeps its name when this project has no key of that
    provider by it. Otherwise it takes the name a new key gets: `key-N`, the lowest
    free N from the number of this project's keys of that provider plus one. It goes
    last among this project's keys of its provider. The credential is never returned,
    and a copy changes nothing in the project it came from. Later changes to one key
    do not reach the other. Each copy writes a `provider_key.copied` audit entry.

    All or nothing: a key that does not exist or that you may not see returns 404
    `provider_key_not_found`, a key this project already has returns 400
    `parameter_invalid`, and a provider that would pass 10 keys in this project
    returns 400 `provider_key_limit_reached`. Nothing is copied then.

    Scope: a signed-in person only. People: `owner` and `admin`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/projects/prj_000057e9/provider-keys/copy" \\
      -H "Authorization: Bearer $MEADOW_SESSION_TOKEN" \\
      -H "Content-Type: application/json" \\
      -d '{"key_ids":["pk_3f2a9c0d4b6e4f1a8c7d2e5b9a0c1d2e"]}'
    ```

    Args:
        project_id (str):
        body (ProviderKeyCopy):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProviderKeyCopyList
     """

    return sync_detailed(
        project_id=project_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    project_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ProviderKeyCopy,
) -> Response[Error | ProviderKeyCopyList]:
    """ Copy provider keys into a project

     Copies provider keys of other projects into this project, as new keys that
    belong to it alone. A provider key belongs to one project, so this is how a
    project starts using a credential another project has. Each copy gets a new
    `id` and the same credential, `last4`, `verified_at`, `disabled` and
    `allowed_models`. It keeps its name when this project has no key of that
    provider by it. Otherwise it takes the name a new key gets: `key-N`, the lowest
    free N from the number of this project's keys of that provider plus one. It goes
    last among this project's keys of its provider. The credential is never returned,
    and a copy changes nothing in the project it came from. Later changes to one key
    do not reach the other. Each copy writes a `provider_key.copied` audit entry.

    All or nothing: a key that does not exist or that you may not see returns 404
    `provider_key_not_found`, a key this project already has returns 400
    `parameter_invalid`, and a provider that would pass 10 keys in this project
    returns 400 `provider_key_limit_reached`. Nothing is copied then.

    Scope: a signed-in person only. People: `owner` and `admin`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/projects/prj_000057e9/provider-keys/copy" \\
      -H "Authorization: Bearer $MEADOW_SESSION_TOKEN" \\
      -H "Content-Type: application/json" \\
      -d '{"key_ids":["pk_3f2a9c0d4b6e4f1a8c7d2e5b9a0c1d2e"]}'
    ```

    Args:
        project_id (str):
        body (ProviderKeyCopy):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProviderKeyCopyList]
     """

    kwargs = _get_kwargs(
        project_id=project_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    project_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ProviderKeyCopy,
) -> Error | ProviderKeyCopyList | None:
    """ Copy provider keys into a project

     Copies provider keys of other projects into this project, as new keys that
    belong to it alone. A provider key belongs to one project, so this is how a
    project starts using a credential another project has. Each copy gets a new
    `id` and the same credential, `last4`, `verified_at`, `disabled` and
    `allowed_models`. It keeps its name when this project has no key of that
    provider by it. Otherwise it takes the name a new key gets: `key-N`, the lowest
    free N from the number of this project's keys of that provider plus one. It goes
    last among this project's keys of its provider. The credential is never returned,
    and a copy changes nothing in the project it came from. Later changes to one key
    do not reach the other. Each copy writes a `provider_key.copied` audit entry.

    All or nothing: a key that does not exist or that you may not see returns 404
    `provider_key_not_found`, a key this project already has returns 400
    `parameter_invalid`, and a provider that would pass 10 keys in this project
    returns 400 `provider_key_limit_reached`. Nothing is copied then.

    Scope: a signed-in person only. People: `owner` and `admin`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/projects/prj_000057e9/provider-keys/copy" \\
      -H "Authorization: Bearer $MEADOW_SESSION_TOKEN" \\
      -H "Content-Type: application/json" \\
      -d '{"key_ids":["pk_3f2a9c0d4b6e4f1a8c7d2e5b9a0c1d2e"]}'
    ```

    Args:
        project_id (str):
        body (ProviderKeyCopy):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProviderKeyCopyList
     """

    return (
        await asyncio_detailed(
            project_id=project_id,
            client=client,
            body=body,
        )
    ).parsed
