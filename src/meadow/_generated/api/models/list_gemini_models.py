from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.anthropic_error import AnthropicError
from ...models.gemini_model_list import GeminiModelList
from ...models.open_ai_error import OpenAIError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["pageSize"] = page_size

    params["pageToken"] = page_token

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1beta/models",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AnthropicError | OpenAIError | GeminiModelList:
    if response.status_code == 200:
        response_200 = GeminiModelList.from_dict(response.json())

        return response_200

    def _parse_response_default(data: object) -> AnthropicError | OpenAIError:
        try:
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_model_route_error_type_0 = OpenAIError.from_dict(data)

            return componentsschemas_model_route_error_type_0
        except (TypeError, ValueError, AttributeError, KeyError):
            pass
        if not isinstance(data, dict):
            raise TypeError()
        componentsschemas_model_route_error_type_1 = AnthropicError.from_dict(data)

        return componentsschemas_model_route_error_type_1

    response_default = _parse_response_default(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[AnthropicError | OpenAIError | GeminiModelList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
) -> Response[AnthropicError | OpenAIError | GeminiModelList]:
    """List models in the Gemini API format

     The Gemini API's `models.list` for a Google GenAI SDK pointed at Meadow. It
    lists the models `GET /v1/models` lists for the calling key that a provider
    serves in the Gemini `generateContent` format, sorted by id, each as
    `models/{id}`. `supportedGenerationMethods` names the methods Meadow serves for
    it. Pages hold `pageSize` models (default 50, at most 1000); send
    `nextPageToken` back as `pageToken` for the next. An invalid `pageToken`
    answers 400 `INVALID_ARGUMENT`. Errors use Google's envelope.

    This route is off for a new account. While it is off, the path answers 404
    `route_not_found`, as a path Meadow does not serve.

    Scope: `models`.

    Args:
        page_size (int | Unset):
        page_token (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AnthropicError | OpenAIError | GeminiModelList]
    """

    kwargs = _get_kwargs(
        page_size=page_size,
        page_token=page_token,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
) -> AnthropicError | OpenAIError | GeminiModelList | None:
    """List models in the Gemini API format

     The Gemini API's `models.list` for a Google GenAI SDK pointed at Meadow. It
    lists the models `GET /v1/models` lists for the calling key that a provider
    serves in the Gemini `generateContent` format, sorted by id, each as
    `models/{id}`. `supportedGenerationMethods` names the methods Meadow serves for
    it. Pages hold `pageSize` models (default 50, at most 1000); send
    `nextPageToken` back as `pageToken` for the next. An invalid `pageToken`
    answers 400 `INVALID_ARGUMENT`. Errors use Google's envelope.

    This route is off for a new account. While it is off, the path answers 404
    `route_not_found`, as a path Meadow does not serve.

    Scope: `models`.

    Args:
        page_size (int | Unset):
        page_token (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AnthropicError | OpenAIError | GeminiModelList
    """

    return sync_detailed(
        client=client,
        page_size=page_size,
        page_token=page_token,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
) -> Response[AnthropicError | OpenAIError | GeminiModelList]:
    """List models in the Gemini API format

     The Gemini API's `models.list` for a Google GenAI SDK pointed at Meadow. It
    lists the models `GET /v1/models` lists for the calling key that a provider
    serves in the Gemini `generateContent` format, sorted by id, each as
    `models/{id}`. `supportedGenerationMethods` names the methods Meadow serves for
    it. Pages hold `pageSize` models (default 50, at most 1000); send
    `nextPageToken` back as `pageToken` for the next. An invalid `pageToken`
    answers 400 `INVALID_ARGUMENT`. Errors use Google's envelope.

    This route is off for a new account. While it is off, the path answers 404
    `route_not_found`, as a path Meadow does not serve.

    Scope: `models`.

    Args:
        page_size (int | Unset):
        page_token (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AnthropicError | OpenAIError | GeminiModelList]
    """

    kwargs = _get_kwargs(
        page_size=page_size,
        page_token=page_token,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
) -> AnthropicError | OpenAIError | GeminiModelList | None:
    """List models in the Gemini API format

     The Gemini API's `models.list` for a Google GenAI SDK pointed at Meadow. It
    lists the models `GET /v1/models` lists for the calling key that a provider
    serves in the Gemini `generateContent` format, sorted by id, each as
    `models/{id}`. `supportedGenerationMethods` names the methods Meadow serves for
    it. Pages hold `pageSize` models (default 50, at most 1000); send
    `nextPageToken` back as `pageToken` for the next. An invalid `pageToken`
    answers 400 `INVALID_ARGUMENT`. Errors use Google's envelope.

    This route is off for a new account. While it is off, the path answers 404
    `route_not_found`, as a path Meadow does not serve.

    Scope: `models`.

    Args:
        page_size (int | Unset):
        page_token (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AnthropicError | OpenAIError | GeminiModelList
    """

    return (
        await asyncio_detailed(
            client=client,
            page_size=page_size,
            page_token=page_token,
        )
    ).parsed
