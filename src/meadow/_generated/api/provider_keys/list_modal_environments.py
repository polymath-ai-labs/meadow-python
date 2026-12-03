from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.modal_environment_list import ModalEnvironmentList
from ...models.modal_environments_request import ModalEnvironmentsRequest
from ...types import Response


def _get_kwargs(
    *,
    body: ModalEnvironmentsRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/provider-keys/modal/environments",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ModalEnvironmentList:
    if response.status_code == 200:
        response_200 = ModalEnvironmentList.from_dict(response.json())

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

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())

        return response_502

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | ModalEnvironmentList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ModalEnvironmentsRequest,
) -> Response[Error | ModalEnvironmentList]:
    """ List the environments a Modal token can see

     Asks Modal for the environments a Modal token can see (Modal's
    `EnvironmentList` call), so you can pick the `environment` of a `modal` key
    before you store it. Send the token in the body. Meadow stores nothing,
    writes no audit entry and logs neither field.

    The list is in Modal's order. `default` is true for the workspace's default
    environment, the one a key with no `environment` uses. `role` is the token's
    role there as Modal reports it: `contributor`, `viewer` or `custom`, and left
    out when Modal sends none. Creating sandboxes needs `contributor`. In a live
    call on 2026-12-01, a service user with the Contributor role in one
    environment got that environment and the default one (as `viewer`), and none
    of the other eight. Meadow also leaves out any environment Modal marks with
    the no-access role.

    A token Modal refuses returns 400 `provider_credentials_rejected`. A token
    Modal accepts but does not let list environments returns 400 `invalid_request`. If
    Modal cannot be reached, or sends a reply Meadow cannot read, the call
    returns 502 and you can retry. None of these errors carries the token.

    Scope: `admin`. People: `owner` and `admin`, with `x-meadow-project`, as for
    `PUT /v1/provider-keys/{provider}`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/provider-keys/modal/environments" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"token_id":"'"$MODAL_TOKEN_ID"'","token_secret":"'"$MODAL_TOKEN_SECRET"'"}'
    ```

    Args:
        body (ModalEnvironmentsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ModalEnvironmentList]
     """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: ModalEnvironmentsRequest,
) -> Error | ModalEnvironmentList | None:
    """ List the environments a Modal token can see

     Asks Modal for the environments a Modal token can see (Modal's
    `EnvironmentList` call), so you can pick the `environment` of a `modal` key
    before you store it. Send the token in the body. Meadow stores nothing,
    writes no audit entry and logs neither field.

    The list is in Modal's order. `default` is true for the workspace's default
    environment, the one a key with no `environment` uses. `role` is the token's
    role there as Modal reports it: `contributor`, `viewer` or `custom`, and left
    out when Modal sends none. Creating sandboxes needs `contributor`. In a live
    call on 2026-12-01, a service user with the Contributor role in one
    environment got that environment and the default one (as `viewer`), and none
    of the other eight. Meadow also leaves out any environment Modal marks with
    the no-access role.

    A token Modal refuses returns 400 `provider_credentials_rejected`. A token
    Modal accepts but does not let list environments returns 400 `invalid_request`. If
    Modal cannot be reached, or sends a reply Meadow cannot read, the call
    returns 502 and you can retry. None of these errors carries the token.

    Scope: `admin`. People: `owner` and `admin`, with `x-meadow-project`, as for
    `PUT /v1/provider-keys/{provider}`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/provider-keys/modal/environments" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"token_id":"'"$MODAL_TOKEN_ID"'","token_secret":"'"$MODAL_TOKEN_SECRET"'"}'
    ```

    Args:
        body (ModalEnvironmentsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ModalEnvironmentList
     """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ModalEnvironmentsRequest,
) -> Response[Error | ModalEnvironmentList]:
    """ List the environments a Modal token can see

     Asks Modal for the environments a Modal token can see (Modal's
    `EnvironmentList` call), so you can pick the `environment` of a `modal` key
    before you store it. Send the token in the body. Meadow stores nothing,
    writes no audit entry and logs neither field.

    The list is in Modal's order. `default` is true for the workspace's default
    environment, the one a key with no `environment` uses. `role` is the token's
    role there as Modal reports it: `contributor`, `viewer` or `custom`, and left
    out when Modal sends none. Creating sandboxes needs `contributor`. In a live
    call on 2026-12-01, a service user with the Contributor role in one
    environment got that environment and the default one (as `viewer`), and none
    of the other eight. Meadow also leaves out any environment Modal marks with
    the no-access role.

    A token Modal refuses returns 400 `provider_credentials_rejected`. A token
    Modal accepts but does not let list environments returns 400 `invalid_request`. If
    Modal cannot be reached, or sends a reply Meadow cannot read, the call
    returns 502 and you can retry. None of these errors carries the token.

    Scope: `admin`. People: `owner` and `admin`, with `x-meadow-project`, as for
    `PUT /v1/provider-keys/{provider}`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/provider-keys/modal/environments" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"token_id":"'"$MODAL_TOKEN_ID"'","token_secret":"'"$MODAL_TOKEN_SECRET"'"}'
    ```

    Args:
        body (ModalEnvironmentsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ModalEnvironmentList]
     """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: ModalEnvironmentsRequest,
) -> Error | ModalEnvironmentList | None:
    """ List the environments a Modal token can see

     Asks Modal for the environments a Modal token can see (Modal's
    `EnvironmentList` call), so you can pick the `environment` of a `modal` key
    before you store it. Send the token in the body. Meadow stores nothing,
    writes no audit entry and logs neither field.

    The list is in Modal's order. `default` is true for the workspace's default
    environment, the one a key with no `environment` uses. `role` is the token's
    role there as Modal reports it: `contributor`, `viewer` or `custom`, and left
    out when Modal sends none. Creating sandboxes needs `contributor`. In a live
    call on 2026-12-01, a service user with the Contributor role in one
    environment got that environment and the default one (as `viewer`), and none
    of the other eight. Meadow also leaves out any environment Modal marks with
    the no-access role.

    A token Modal refuses returns 400 `provider_credentials_rejected`. A token
    Modal accepts but does not let list environments returns 400 `invalid_request`. If
    Modal cannot be reached, or sends a reply Meadow cannot read, the call
    returns 502 and you can retry. None of these errors carries the token.

    Scope: `admin`. People: `owner` and `admin`, with `x-meadow-project`, as for
    `PUT /v1/provider-keys/{provider}`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/provider-keys/modal/environments" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"token_id":"'"$MODAL_TOKEN_ID"'","token_secret":"'"$MODAL_TOKEN_SECRET"'"}'
    ```

    Args:
        body (ModalEnvironmentsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ModalEnvironmentList
     """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
