from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.anthropic_error import AnthropicError
from ...models.gemini_model import GeminiModel
from ...models.open_ai_error import OpenAIError
from ...types import Response


def _get_kwargs(
    model: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1beta/models/{model}".format(
            model=quote(str(model), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AnthropicError | OpenAIError | GeminiModel:
    if response.status_code == 200:
        response_200 = GeminiModel.from_dict(response.json())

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
) -> Response[AnthropicError | OpenAIError | GeminiModel]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    model: str,
    *,
    client: AuthenticatedClient,
) -> Response[AnthropicError | OpenAIError | GeminiModel]:
    """Read one model in the Gemini API format

     The Gemini API's `models.get`. Returns one model of `GET /v1beta/models`, or
    404 `NOT_FOUND` in Google's envelope for any model that list would leave out,
    whether unknown, outside the key's `allowed_models`, or with no provider the key
    may use in the Gemini format. Off for a new account, and the same scope, as
    `GET /v1beta/models`.

    Args:
        model (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AnthropicError | OpenAIError | GeminiModel]
    """

    kwargs = _get_kwargs(
        model=model,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    model: str,
    *,
    client: AuthenticatedClient,
) -> AnthropicError | OpenAIError | GeminiModel | None:
    """Read one model in the Gemini API format

     The Gemini API's `models.get`. Returns one model of `GET /v1beta/models`, or
    404 `NOT_FOUND` in Google's envelope for any model that list would leave out,
    whether unknown, outside the key's `allowed_models`, or with no provider the key
    may use in the Gemini format. Off for a new account, and the same scope, as
    `GET /v1beta/models`.

    Args:
        model (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AnthropicError | OpenAIError | GeminiModel
    """

    return sync_detailed(
        model=model,
        client=client,
    ).parsed


async def asyncio_detailed(
    model: str,
    *,
    client: AuthenticatedClient,
) -> Response[AnthropicError | OpenAIError | GeminiModel]:
    """Read one model in the Gemini API format

     The Gemini API's `models.get`. Returns one model of `GET /v1beta/models`, or
    404 `NOT_FOUND` in Google's envelope for any model that list would leave out,
    whether unknown, outside the key's `allowed_models`, or with no provider the key
    may use in the Gemini format. Off for a new account, and the same scope, as
    `GET /v1beta/models`.

    Args:
        model (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AnthropicError | OpenAIError | GeminiModel]
    """

    kwargs = _get_kwargs(
        model=model,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    model: str,
    *,
    client: AuthenticatedClient,
) -> AnthropicError | OpenAIError | GeminiModel | None:
    """Read one model in the Gemini API format

     The Gemini API's `models.get`. Returns one model of `GET /v1beta/models`, or
    404 `NOT_FOUND` in Google's envelope for any model that list would leave out,
    whether unknown, outside the key's `allowed_models`, or with no provider the key
    may use in the Gemini format. Off for a new account, and the same scope, as
    `GET /v1beta/models`.

    Args:
        model (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AnthropicError | OpenAIError | GeminiModel
    """

    return (
        await asyncio_detailed(
            model=model,
            client=client,
        )
    ).parsed
