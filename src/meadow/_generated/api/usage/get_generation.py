from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.generation_response import GenerationResponse
from ...types import UNSET, Response


def _get_kwargs(
    *,
    id: str,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["id"] = id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/generation",
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GenerationResponse:
    if response.status_code == 200:
        response_200 = GenerationResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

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
) -> Response[Error | GenerationResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    id: str,
) -> Response[Error | GenerationResponse]:
    """Read one model call by id, in OpenRouter's generation shape

     Returns the record of one model call in the shape of OpenRouter's
    `GET /api/v1/generation?id=`
    (https://openrouter.ai/docs/api/api-reference/generations/get-request-%26-usage-metadata-for-a-
    generation.md):
    the provider that answered, the model, why the answer ended, the tokens, the
    latency and the cost. It is also served as `GET /api/v1/generation`.

    `id` is either Meadow's request id (the `x-request-id` header of the call, `req_...`)
    or the `id` in the provider's answer (`chatcmpl-...`, `resp_...`, `msg_...`, or
    Gemini's `responseId`). So a client that reads `completion.id` from the body and
    passes it here works as it does on OpenRouter. An id that matches several calls
    returns the newest. A call that no provider answered has no provider id: look it up
    by its request id.

    Meadow stores no prompt and no answer, so this route returns neither. Fields
    OpenRouter fills from data Meadow does not hold are `null`, or `""` for `origin`;
    the schema says which. Every call through Meadow uses your own provider key, so
    `is_byok` is always `true` and `usage` (what Meadow charged) is always 0. `total_cost`
    and `upstream_inference_cost` are the provider's charge as Meadow measured or
    estimated it (`cost_status` says which), and `null` when it is unknown. Meadow adds
    the fields after `workspace_id`.

    The record is written when the call ends, so a lookup right after the answer can
    return 404 for a moment. A key with the `admin` scope reads any call in the account,
    any other key its own calls only.

    Scope: any. Calls of other keys need `admin`.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GenerationResponse]
    """

    kwargs = _get_kwargs(
        id=id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    id: str,
) -> Error | GenerationResponse | None:
    """Read one model call by id, in OpenRouter's generation shape

     Returns the record of one model call in the shape of OpenRouter's
    `GET /api/v1/generation?id=`
    (https://openrouter.ai/docs/api/api-reference/generations/get-request-%26-usage-metadata-for-a-
    generation.md):
    the provider that answered, the model, why the answer ended, the tokens, the
    latency and the cost. It is also served as `GET /api/v1/generation`.

    `id` is either Meadow's request id (the `x-request-id` header of the call, `req_...`)
    or the `id` in the provider's answer (`chatcmpl-...`, `resp_...`, `msg_...`, or
    Gemini's `responseId`). So a client that reads `completion.id` from the body and
    passes it here works as it does on OpenRouter. An id that matches several calls
    returns the newest. A call that no provider answered has no provider id: look it up
    by its request id.

    Meadow stores no prompt and no answer, so this route returns neither. Fields
    OpenRouter fills from data Meadow does not hold are `null`, or `""` for `origin`;
    the schema says which. Every call through Meadow uses your own provider key, so
    `is_byok` is always `true` and `usage` (what Meadow charged) is always 0. `total_cost`
    and `upstream_inference_cost` are the provider's charge as Meadow measured or
    estimated it (`cost_status` says which), and `null` when it is unknown. Meadow adds
    the fields after `workspace_id`.

    The record is written when the call ends, so a lookup right after the answer can
    return 404 for a moment. A key with the `admin` scope reads any call in the account,
    any other key its own calls only.

    Scope: any. Calls of other keys need `admin`.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GenerationResponse
    """

    return sync_detailed(
        client=client,
        id=id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    id: str,
) -> Response[Error | GenerationResponse]:
    """Read one model call by id, in OpenRouter's generation shape

     Returns the record of one model call in the shape of OpenRouter's
    `GET /api/v1/generation?id=`
    (https://openrouter.ai/docs/api/api-reference/generations/get-request-%26-usage-metadata-for-a-
    generation.md):
    the provider that answered, the model, why the answer ended, the tokens, the
    latency and the cost. It is also served as `GET /api/v1/generation`.

    `id` is either Meadow's request id (the `x-request-id` header of the call, `req_...`)
    or the `id` in the provider's answer (`chatcmpl-...`, `resp_...`, `msg_...`, or
    Gemini's `responseId`). So a client that reads `completion.id` from the body and
    passes it here works as it does on OpenRouter. An id that matches several calls
    returns the newest. A call that no provider answered has no provider id: look it up
    by its request id.

    Meadow stores no prompt and no answer, so this route returns neither. Fields
    OpenRouter fills from data Meadow does not hold are `null`, or `""` for `origin`;
    the schema says which. Every call through Meadow uses your own provider key, so
    `is_byok` is always `true` and `usage` (what Meadow charged) is always 0. `total_cost`
    and `upstream_inference_cost` are the provider's charge as Meadow measured or
    estimated it (`cost_status` says which), and `null` when it is unknown. Meadow adds
    the fields after `workspace_id`.

    The record is written when the call ends, so a lookup right after the answer can
    return 404 for a moment. A key with the `admin` scope reads any call in the account,
    any other key its own calls only.

    Scope: any. Calls of other keys need `admin`.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GenerationResponse]
    """

    kwargs = _get_kwargs(
        id=id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    id: str,
) -> Error | GenerationResponse | None:
    """Read one model call by id, in OpenRouter's generation shape

     Returns the record of one model call in the shape of OpenRouter's
    `GET /api/v1/generation?id=`
    (https://openrouter.ai/docs/api/api-reference/generations/get-request-%26-usage-metadata-for-a-
    generation.md):
    the provider that answered, the model, why the answer ended, the tokens, the
    latency and the cost. It is also served as `GET /api/v1/generation`.

    `id` is either Meadow's request id (the `x-request-id` header of the call, `req_...`)
    or the `id` in the provider's answer (`chatcmpl-...`, `resp_...`, `msg_...`, or
    Gemini's `responseId`). So a client that reads `completion.id` from the body and
    passes it here works as it does on OpenRouter. An id that matches several calls
    returns the newest. A call that no provider answered has no provider id: look it up
    by its request id.

    Meadow stores no prompt and no answer, so this route returns neither. Fields
    OpenRouter fills from data Meadow does not hold are `null`, or `""` for `origin`;
    the schema says which. Every call through Meadow uses your own provider key, so
    `is_byok` is always `true` and `usage` (what Meadow charged) is always 0. `total_cost`
    and `upstream_inference_cost` are the provider's charge as Meadow measured or
    estimated it (`cost_status` says which), and `null` when it is unknown. Meadow adds
    the fields after `workspace_id`.

    The record is written when the call ends, so a lookup right after the answer can
    return 404 for a moment. A key with the `admin` scope reads any call in the account,
    any other key its own calls only.

    Scope: any. Calls of other keys need `admin`.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GenerationResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            id=id,
        )
    ).parsed
