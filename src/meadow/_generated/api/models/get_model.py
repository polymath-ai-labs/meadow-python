from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.anthropic_error import AnthropicError
from ...models.model import Model
from ...models.open_ai_error import OpenAIError
from ...types import Response


def _get_kwargs(
    model: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/models/{model}".format(
            model=quote(str(model), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AnthropicError | OpenAIError | Model:
    if response.status_code == 200:
        response_200 = Model.from_dict(response.json())

        return response_200

    if response.status_code == 401:

        def _parse_response_401(data: object) -> AnthropicError | OpenAIError:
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

        response_401 = _parse_response_401(response.json())

        return response_401

    if response.status_code == 403:

        def _parse_response_403(data: object) -> AnthropicError | OpenAIError:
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

        response_403 = _parse_response_403(response.json())

        return response_403

    if response.status_code == 404:

        def _parse_response_404(data: object) -> AnthropicError | OpenAIError:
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

        response_404 = _parse_response_404(response.json())

        return response_404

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
) -> Response[AnthropicError | OpenAIError | Model]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    model: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[AnthropicError | OpenAIError | Model]:
    """Read one model this key can reach

     Returns one model from `GET /v1/models`: its `id`, `object`, `created`,
    `owned_by` and `providers`, with what Meadow's catalog knows about it:
    `max_output_tokens`, and for a Claude model its `thinking` types and
    `efforts`. A field the catalog does not hold is left out. It never carries the
    list fields `source`, `context_length`, `price_source`, `pricing` and
    `spend_limit_callable`: read them on `GET /v1/models`. The model must be one
    `GET /v1/models` lists for the calling key: a model outside the key's
    `allowed_models`, or with no provider the key and project may use, answers 404
    `model_not_found`, the same as an unknown id. Send an id with a `/` with the
    slash escaped as `%2F`.

    This route is off for a new account. While it is off, the path answers 404
    `route_not_found`, as a path Meadow does not serve.

    Scope: `models`.

    Args:
        model (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AnthropicError | OpenAIError | Model]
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
    client: AuthenticatedClient | Client,
) -> AnthropicError | OpenAIError | Model | None:
    """Read one model this key can reach

     Returns one model from `GET /v1/models`: its `id`, `object`, `created`,
    `owned_by` and `providers`, with what Meadow's catalog knows about it:
    `max_output_tokens`, and for a Claude model its `thinking` types and
    `efforts`. A field the catalog does not hold is left out. It never carries the
    list fields `source`, `context_length`, `price_source`, `pricing` and
    `spend_limit_callable`: read them on `GET /v1/models`. The model must be one
    `GET /v1/models` lists for the calling key: a model outside the key's
    `allowed_models`, or with no provider the key and project may use, answers 404
    `model_not_found`, the same as an unknown id. Send an id with a `/` with the
    slash escaped as `%2F`.

    This route is off for a new account. While it is off, the path answers 404
    `route_not_found`, as a path Meadow does not serve.

    Scope: `models`.

    Args:
        model (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AnthropicError | OpenAIError | Model
    """

    return sync_detailed(
        model=model,
        client=client,
    ).parsed


async def asyncio_detailed(
    model: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[AnthropicError | OpenAIError | Model]:
    """Read one model this key can reach

     Returns one model from `GET /v1/models`: its `id`, `object`, `created`,
    `owned_by` and `providers`, with what Meadow's catalog knows about it:
    `max_output_tokens`, and for a Claude model its `thinking` types and
    `efforts`. A field the catalog does not hold is left out. It never carries the
    list fields `source`, `context_length`, `price_source`, `pricing` and
    `spend_limit_callable`: read them on `GET /v1/models`. The model must be one
    `GET /v1/models` lists for the calling key: a model outside the key's
    `allowed_models`, or with no provider the key and project may use, answers 404
    `model_not_found`, the same as an unknown id. Send an id with a `/` with the
    slash escaped as `%2F`.

    This route is off for a new account. While it is off, the path answers 404
    `route_not_found`, as a path Meadow does not serve.

    Scope: `models`.

    Args:
        model (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AnthropicError | OpenAIError | Model]
    """

    kwargs = _get_kwargs(
        model=model,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    model: str,
    *,
    client: AuthenticatedClient | Client,
) -> AnthropicError | OpenAIError | Model | None:
    """Read one model this key can reach

     Returns one model from `GET /v1/models`: its `id`, `object`, `created`,
    `owned_by` and `providers`, with what Meadow's catalog knows about it:
    `max_output_tokens`, and for a Claude model its `thinking` types and
    `efforts`. A field the catalog does not hold is left out. It never carries the
    list fields `source`, `context_length`, `price_source`, `pricing` and
    `spend_limit_callable`: read them on `GET /v1/models`. The model must be one
    `GET /v1/models` lists for the calling key: a model outside the key's
    `allowed_models`, or with no provider the key and project may use, answers 404
    `model_not_found`, the same as an unknown id. Send an id with a `/` with the
    slash escaped as `%2F`.

    This route is off for a new account. While it is off, the path answers 404
    `route_not_found`, as a path Meadow does not serve.

    Scope: `models`.

    Args:
        model (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AnthropicError | OpenAIError | Model
    """

    return (
        await asyncio_detailed(
            model=model,
            client=client,
        )
    ).parsed
