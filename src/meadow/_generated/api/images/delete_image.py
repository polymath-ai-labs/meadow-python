from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.image import Image
from ...types import Response


def _get_kwargs(
    image_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/images/{image_id}".format(
            image_id=quote(str(image_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Any | Error | Image:
    if response.status_code == 200:
        response_200 = Image.from_dict(response.json())

        return response_200

    if response.status_code == 202:
        response_202 = Image.from_dict(response.json())

        return response_202

    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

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
) -> Response[Any | Error | Image]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    image_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | Error | Image]:
    """Delete an image

     Deletes the image and its built image on every provider. Running sandboxes that
    were created from it are not affected. A registered build (`registered: true`)
    is never deleted at the provider: Meadow removes only its own record, and the
    provider's image stays in your account. Neither are the per-size Daytona
    snapshots Meadow made from a registered snapshot, named
    `<snapshot name>-c<cpu>m<memory>d<disk>`; delete those at Daytona by hand. The rule is the same as
    for
    `DELETE /v1/sandboxes/{sandbox_id}`: Meadow waits a short time for each provider.

    - 204: every provider image is gone.
    - 202: a provider delete is still under way. The body is the image with `status`
      `deleting`. Meadow finishes the delete in the background. Poll
      `GET /v1/images/{image_id}` until it returns 404, or call delete again. A
      `deleting` image cannot start a sandbox.
    - 200: the image is deleted in Meadow and a copy may remain at a provider. See
      below.

    A slow or failing provider never makes this call return 502. Before 2026-11-24 it
    returned 502 `image deletion is still in progress; retry delete`. Calling delete
    again while the image is `deleting` is safe. Once the image is gone the call
    returns 404.

    Meadow deletes the provider image with your current provider key for that provider,
    whatever key built the image. If that key is gone, or the provider keeps refusing,
    Meadow tries at most 10 times over at most 24 hours. Then it finishes the delete
    on its side and stops. The image then reads `deleted` with
    `vendor_copies_may_remain` naming the provider, and this call and
    `GET /v1/images/{image_id}` return it with 200 from then on, so that you can
    remove the copy at the provider by hand. The same happens at once when you changed
    the provider key and the provider reports no such image under the new key: the
    image may still sit in the old provider account.

    The files of a build context that were copied to a provider's storage stay there.
    Neither provider offers a way to remove them, so keep secrets out of build
    contexts.

    Scope: `sandboxes`.

    Args:
        image_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | Image]
    """

    kwargs = _get_kwargs(
        image_id=image_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    image_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | Error | Image | None:
    """Delete an image

     Deletes the image and its built image on every provider. Running sandboxes that
    were created from it are not affected. A registered build (`registered: true`)
    is never deleted at the provider: Meadow removes only its own record, and the
    provider's image stays in your account. Neither are the per-size Daytona
    snapshots Meadow made from a registered snapshot, named
    `<snapshot name>-c<cpu>m<memory>d<disk>`; delete those at Daytona by hand. The rule is the same as
    for
    `DELETE /v1/sandboxes/{sandbox_id}`: Meadow waits a short time for each provider.

    - 204: every provider image is gone.
    - 202: a provider delete is still under way. The body is the image with `status`
      `deleting`. Meadow finishes the delete in the background. Poll
      `GET /v1/images/{image_id}` until it returns 404, or call delete again. A
      `deleting` image cannot start a sandbox.
    - 200: the image is deleted in Meadow and a copy may remain at a provider. See
      below.

    A slow or failing provider never makes this call return 502. Before 2026-11-24 it
    returned 502 `image deletion is still in progress; retry delete`. Calling delete
    again while the image is `deleting` is safe. Once the image is gone the call
    returns 404.

    Meadow deletes the provider image with your current provider key for that provider,
    whatever key built the image. If that key is gone, or the provider keeps refusing,
    Meadow tries at most 10 times over at most 24 hours. Then it finishes the delete
    on its side and stops. The image then reads `deleted` with
    `vendor_copies_may_remain` naming the provider, and this call and
    `GET /v1/images/{image_id}` return it with 200 from then on, so that you can
    remove the copy at the provider by hand. The same happens at once when you changed
    the provider key and the provider reports no such image under the new key: the
    image may still sit in the old provider account.

    The files of a build context that were copied to a provider's storage stay there.
    Neither provider offers a way to remove them, so keep secrets out of build
    contexts.

    Scope: `sandboxes`.

    Args:
        image_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | Image
    """

    return sync_detailed(
        image_id=image_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    image_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | Error | Image]:
    """Delete an image

     Deletes the image and its built image on every provider. Running sandboxes that
    were created from it are not affected. A registered build (`registered: true`)
    is never deleted at the provider: Meadow removes only its own record, and the
    provider's image stays in your account. Neither are the per-size Daytona
    snapshots Meadow made from a registered snapshot, named
    `<snapshot name>-c<cpu>m<memory>d<disk>`; delete those at Daytona by hand. The rule is the same as
    for
    `DELETE /v1/sandboxes/{sandbox_id}`: Meadow waits a short time for each provider.

    - 204: every provider image is gone.
    - 202: a provider delete is still under way. The body is the image with `status`
      `deleting`. Meadow finishes the delete in the background. Poll
      `GET /v1/images/{image_id}` until it returns 404, or call delete again. A
      `deleting` image cannot start a sandbox.
    - 200: the image is deleted in Meadow and a copy may remain at a provider. See
      below.

    A slow or failing provider never makes this call return 502. Before 2026-11-24 it
    returned 502 `image deletion is still in progress; retry delete`. Calling delete
    again while the image is `deleting` is safe. Once the image is gone the call
    returns 404.

    Meadow deletes the provider image with your current provider key for that provider,
    whatever key built the image. If that key is gone, or the provider keeps refusing,
    Meadow tries at most 10 times over at most 24 hours. Then it finishes the delete
    on its side and stops. The image then reads `deleted` with
    `vendor_copies_may_remain` naming the provider, and this call and
    `GET /v1/images/{image_id}` return it with 200 from then on, so that you can
    remove the copy at the provider by hand. The same happens at once when you changed
    the provider key and the provider reports no such image under the new key: the
    image may still sit in the old provider account.

    The files of a build context that were copied to a provider's storage stay there.
    Neither provider offers a way to remove them, so keep secrets out of build
    contexts.

    Scope: `sandboxes`.

    Args:
        image_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | Image]
    """

    kwargs = _get_kwargs(
        image_id=image_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    image_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | Error | Image | None:
    """Delete an image

     Deletes the image and its built image on every provider. Running sandboxes that
    were created from it are not affected. A registered build (`registered: true`)
    is never deleted at the provider: Meadow removes only its own record, and the
    provider's image stays in your account. Neither are the per-size Daytona
    snapshots Meadow made from a registered snapshot, named
    `<snapshot name>-c<cpu>m<memory>d<disk>`; delete those at Daytona by hand. The rule is the same as
    for
    `DELETE /v1/sandboxes/{sandbox_id}`: Meadow waits a short time for each provider.

    - 204: every provider image is gone.
    - 202: a provider delete is still under way. The body is the image with `status`
      `deleting`. Meadow finishes the delete in the background. Poll
      `GET /v1/images/{image_id}` until it returns 404, or call delete again. A
      `deleting` image cannot start a sandbox.
    - 200: the image is deleted in Meadow and a copy may remain at a provider. See
      below.

    A slow or failing provider never makes this call return 502. Before 2026-11-24 it
    returned 502 `image deletion is still in progress; retry delete`. Calling delete
    again while the image is `deleting` is safe. Once the image is gone the call
    returns 404.

    Meadow deletes the provider image with your current provider key for that provider,
    whatever key built the image. If that key is gone, or the provider keeps refusing,
    Meadow tries at most 10 times over at most 24 hours. Then it finishes the delete
    on its side and stops. The image then reads `deleted` with
    `vendor_copies_may_remain` naming the provider, and this call and
    `GET /v1/images/{image_id}` return it with 200 from then on, so that you can
    remove the copy at the provider by hand. The same happens at once when you changed
    the provider key and the provider reports no such image under the new key: the
    image may still sit in the old provider account.

    The files of a build context that were copied to a provider's storage stay there.
    Neither provider offers a way to remove them, so keep secrets out of build
    contexts.

    Scope: `sandboxes`.

    Args:
        image_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | Image
    """

    return (
        await asyncio_detailed(
            image_id=image_id,
            client=client,
        )
    ).parsed
