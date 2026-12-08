from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.get_image_build_logs_provider import GetImageBuildLogsProvider
from ...models.image_build_log_list import ImageBuildLogList
from ...types import UNSET, Response, Unset


def _get_kwargs(
    image_id: str,
    provider: GetImageBuildLogsProvider,
    *,
    limit: int | Unset = 500,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/images/{image_id}/builds/{provider}/logs".format(
            image_id=quote(str(image_id), safe=""),
            provider=quote(str(provider), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ImageBuildLogList:
    if response.status_code == 200:
        response_200 = ImageBuildLogList.from_dict(response.json())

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


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | ImageBuildLogList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    image_id: str,
    provider: GetImageBuildLogsProvider,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 500,
) -> Response[Error | ImageBuildLogList]:
    """Read the provider's build log for an image build

     Returns the provider's build log for one provider build of an image, oldest first.
    Meadow reads the log from the provider on each call and passes it through without
    storing the lines, writing them to its own logs, or sending them to analytics. Build
    logs can contain anything a Dockerfile printed, secrets included, so the answer says
    `Cache-Control: no-store`.

    Meadow reads build logs from Daytona, Modal, E2B, and Agent 37. An image with no build on
    `provider` returns 404. A build on another provider returns 400 `unsupported`. Images whose builds
    carried `registry_auth` return 400
    `invalid_request` and no provider text, because build logs can repeat registry
    credentials.

    A response holds at most `limit` lines (default 500, max 2000) and about 1 MiB of
    message text; a line longer than 16 KiB is cut and marked `truncated`. When lines
    were dropped past the cap, the response's `truncated` is `true`.

    Off by default, behind the `image-build-logs` feature flag. While it is off for your
    account or project, this returns 403 `feature_disabled` with
    `details.feature: image-build-logs`.

    Scope: `machines`. API keys only: a build log can hold secrets, so a dashboard
    session gets 403 `user_token_not_allowed` for every role, as for machine logs.
    A key minted into a machine and a key with `machine_scope: own` get 403
    `forbidden`. A key whose `allowed_machine_providers` leaves out `provider` gets 403
    `key_provider_access_denied`. A provider whose feature flag is off for your account
    or project returns 404.

    Args:
        image_id (str):
        provider (GetImageBuildLogsProvider):
        limit (int | Unset):  Default: 500.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ImageBuildLogList]
    """

    kwargs = _get_kwargs(
        image_id=image_id,
        provider=provider,
        limit=limit,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    image_id: str,
    provider: GetImageBuildLogsProvider,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 500,
) -> Error | ImageBuildLogList | None:
    """Read the provider's build log for an image build

     Returns the provider's build log for one provider build of an image, oldest first.
    Meadow reads the log from the provider on each call and passes it through without
    storing the lines, writing them to its own logs, or sending them to analytics. Build
    logs can contain anything a Dockerfile printed, secrets included, so the answer says
    `Cache-Control: no-store`.

    Meadow reads build logs from Daytona, Modal, E2B, and Agent 37. An image with no build on
    `provider` returns 404. A build on another provider returns 400 `unsupported`. Images whose builds
    carried `registry_auth` return 400
    `invalid_request` and no provider text, because build logs can repeat registry
    credentials.

    A response holds at most `limit` lines (default 500, max 2000) and about 1 MiB of
    message text; a line longer than 16 KiB is cut and marked `truncated`. When lines
    were dropped past the cap, the response's `truncated` is `true`.

    Off by default, behind the `image-build-logs` feature flag. While it is off for your
    account or project, this returns 403 `feature_disabled` with
    `details.feature: image-build-logs`.

    Scope: `machines`. API keys only: a build log can hold secrets, so a dashboard
    session gets 403 `user_token_not_allowed` for every role, as for machine logs.
    A key minted into a machine and a key with `machine_scope: own` get 403
    `forbidden`. A key whose `allowed_machine_providers` leaves out `provider` gets 403
    `key_provider_access_denied`. A provider whose feature flag is off for your account
    or project returns 404.

    Args:
        image_id (str):
        provider (GetImageBuildLogsProvider):
        limit (int | Unset):  Default: 500.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ImageBuildLogList
    """

    return sync_detailed(
        image_id=image_id,
        provider=provider,
        client=client,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    image_id: str,
    provider: GetImageBuildLogsProvider,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 500,
) -> Response[Error | ImageBuildLogList]:
    """Read the provider's build log for an image build

     Returns the provider's build log for one provider build of an image, oldest first.
    Meadow reads the log from the provider on each call and passes it through without
    storing the lines, writing them to its own logs, or sending them to analytics. Build
    logs can contain anything a Dockerfile printed, secrets included, so the answer says
    `Cache-Control: no-store`.

    Meadow reads build logs from Daytona, Modal, E2B, and Agent 37. An image with no build on
    `provider` returns 404. A build on another provider returns 400 `unsupported`. Images whose builds
    carried `registry_auth` return 400
    `invalid_request` and no provider text, because build logs can repeat registry
    credentials.

    A response holds at most `limit` lines (default 500, max 2000) and about 1 MiB of
    message text; a line longer than 16 KiB is cut and marked `truncated`. When lines
    were dropped past the cap, the response's `truncated` is `true`.

    Off by default, behind the `image-build-logs` feature flag. While it is off for your
    account or project, this returns 403 `feature_disabled` with
    `details.feature: image-build-logs`.

    Scope: `machines`. API keys only: a build log can hold secrets, so a dashboard
    session gets 403 `user_token_not_allowed` for every role, as for machine logs.
    A key minted into a machine and a key with `machine_scope: own` get 403
    `forbidden`. A key whose `allowed_machine_providers` leaves out `provider` gets 403
    `key_provider_access_denied`. A provider whose feature flag is off for your account
    or project returns 404.

    Args:
        image_id (str):
        provider (GetImageBuildLogsProvider):
        limit (int | Unset):  Default: 500.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ImageBuildLogList]
    """

    kwargs = _get_kwargs(
        image_id=image_id,
        provider=provider,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    image_id: str,
    provider: GetImageBuildLogsProvider,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 500,
) -> Error | ImageBuildLogList | None:
    """Read the provider's build log for an image build

     Returns the provider's build log for one provider build of an image, oldest first.
    Meadow reads the log from the provider on each call and passes it through without
    storing the lines, writing them to its own logs, or sending them to analytics. Build
    logs can contain anything a Dockerfile printed, secrets included, so the answer says
    `Cache-Control: no-store`.

    Meadow reads build logs from Daytona, Modal, E2B, and Agent 37. An image with no build on
    `provider` returns 404. A build on another provider returns 400 `unsupported`. Images whose builds
    carried `registry_auth` return 400
    `invalid_request` and no provider text, because build logs can repeat registry
    credentials.

    A response holds at most `limit` lines (default 500, max 2000) and about 1 MiB of
    message text; a line longer than 16 KiB is cut and marked `truncated`. When lines
    were dropped past the cap, the response's `truncated` is `true`.

    Off by default, behind the `image-build-logs` feature flag. While it is off for your
    account or project, this returns 403 `feature_disabled` with
    `details.feature: image-build-logs`.

    Scope: `machines`. API keys only: a build log can hold secrets, so a dashboard
    session gets 403 `user_token_not_allowed` for every role, as for machine logs.
    A key minted into a machine and a key with `machine_scope: own` get 403
    `forbidden`. A key whose `allowed_machine_providers` leaves out `provider` gets 403
    `key_provider_access_denied`. A provider whose feature flag is off for your account
    or project returns 404.

    Args:
        image_id (str):
        provider (GetImageBuildLogsProvider):
        limit (int | Unset):  Default: 500.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ImageBuildLogList
    """

    return (
        await asyncio_detailed(
            image_id=image_id,
            provider=provider,
            client=client,
            limit=limit,
        )
    ).parsed
