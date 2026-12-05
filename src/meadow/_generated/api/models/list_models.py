from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.anthropic_error import AnthropicError
from ...models.model_list import ModelList
from ...models.open_ai_error import OpenAIError
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/models",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AnthropicError | OpenAIError | ModelList:
    if response.status_code == 200:
        response_200 = ModelList.from_dict(response.json())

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

    if response.status_code == 429:

        def _parse_response_429(data: object) -> AnthropicError | OpenAIError:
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

        response_429 = _parse_response_429(response.json())

        return response_429

    if response.status_code == 500:

        def _parse_response_500(data: object) -> AnthropicError | OpenAIError:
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

        response_500 = _parse_response_500(response.json())

        return response_500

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
) -> Response[AnthropicError | OpenAIError | ModelList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[AnthropicError | OpenAIError | ModelList]:
    """List the models this key can reach

     Returns every model the calling key can use right now, and for each one the
    providers that can serve it and the formats each provider accepts. Call it after you
    store a provider key to check that routing sees it, and to pick a model id.

    A model is listed only when the account has a stored key for at least one of its
    providers, that key is enabled for the calling key's project, and the
    `allowed_models` of the calling key and of every key above it permit it. A provider
    the project's routing excludes, or one outside the `allowed_providers` of the
    calling key or a key above it, is left out.
    `azure` is listed for a model only when the stored `deployments` map names it.
    While `model-specialized-ga` is on, the default model of each specialized
    route, such as `deepseek-ocr` for `POST /v1/tools/ocr`, is listed with that
    `route` and no formats.
    With no usable provider key the list is empty.

    The list is not paginated. It is Meadow's own catalog. A model that is missing
    from it can still be called with a prefixed id such as `openrouter/<provider id>`.

    A plain id that is not in the catalog resolves in this order:

    1. A provider's documented alias for a listed model routes like that model.
       `claude-haiku-4-5` is Anthropic's alias for `claude-haiku-4-5-20251001`.
    2. An id of the `claude-`, `gpt-` (also `chatgpt-`, `o1`, `o3`, `o4`), `gemini-`
       or `grok-` family goes to that family's own provider (`anthropic`, `openai`,
       `google`, `xai`) as written, when the project has a provider key for it. No
       other provider is tried for such an id, and the provider's own 404 comes back
       if the provider does not know it. Project routing still applies.
    3. While the `provider-model-lists` feature is on: an id that the model list of
       exactly one provider's stored keys in the project names goes to that provider,
       on a key whose list names it. An id that more than one provider's keys list
       returns 400 `model_ambiguous`, whose message names each pinned form, such as
       `deepseek/<id>`.
    4. Anything else returns 404 with `error.code` `model_not_found`, in the
       format's own envelope, as OpenAI and Anthropic answer a model they do not
       serve. The message names the id and shows how to pin it.

    `allowed_models` stays exact: an unlisted id is served only when the list names
    that plain id or pins it to that same provider. An alias and the id it names
    count as the same model.

    The envelope and each item also carry OpenAI's list fields (`object`, `created`,
    `owned_by`), so an OpenAI SDK's `models.list()` reads the response. Meadow keeps
    no release dates, so `created` is always 0.

    Each provider of a catalog model carries `param_rules`: the fields the model
    takes in each format on that provider, the output cap field and its minimum,
    whether it always reasons, and each field it refuses, bounds or renames. Meadow
    applies them on every attempt before it calls the provider: it renames a field
    that means the same under the name the model takes (listed in
    `x-meadow-translated-params`), and it refuses a field the model cannot honour
    with 400 `parameter_unsupported_for_model`, or skips that attempt when another
    provider or fallback model in the route can serve the call. A provider without
    `param_rules`, such as `openrouter`, and a model that is not in the catalog get
    every field passed through. Read them to build a request instead of matching on
    model ids. See Parameter rules in the Models guide.

    While the `provider-model-lists` feature is on (off by default until live tests
    pass), the list for a project is built from its stored provider keys. Meadow
    reads each key's own model list (OpenAI, Anthropic, Google, xAI, OpenRouter,
    DeepSeek and Fireworks), keeps it for up to 10 minutes per key, and adds the
    models the catalog does not hold. Each item then carries `source`,
    `price_source`, `pricing`, `spend_limit_callable` and, when known,
    `context_length` and `max_output_tokens`. A key whose list cannot be read within
    10 seconds, or whose list is larger than 8 MiB, adds an entry to `warnings`, and
    the rest of the list is returned. The account-wide list of a signed-in person
    with no project chosen reads no key's model list: it carries the price fields
    only. `allowed_models`, `allowed_providers`, each provider key's own
    `allowed_models` and locked project routing filter the added models as they
    filter the catalog's.

    Scope: `models`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AnthropicError | OpenAIError | ModelList]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> AnthropicError | OpenAIError | ModelList | None:
    """List the models this key can reach

     Returns every model the calling key can use right now, and for each one the
    providers that can serve it and the formats each provider accepts. Call it after you
    store a provider key to check that routing sees it, and to pick a model id.

    A model is listed only when the account has a stored key for at least one of its
    providers, that key is enabled for the calling key's project, and the
    `allowed_models` of the calling key and of every key above it permit it. A provider
    the project's routing excludes, or one outside the `allowed_providers` of the
    calling key or a key above it, is left out.
    `azure` is listed for a model only when the stored `deployments` map names it.
    While `model-specialized-ga` is on, the default model of each specialized
    route, such as `deepseek-ocr` for `POST /v1/tools/ocr`, is listed with that
    `route` and no formats.
    With no usable provider key the list is empty.

    The list is not paginated. It is Meadow's own catalog. A model that is missing
    from it can still be called with a prefixed id such as `openrouter/<provider id>`.

    A plain id that is not in the catalog resolves in this order:

    1. A provider's documented alias for a listed model routes like that model.
       `claude-haiku-4-5` is Anthropic's alias for `claude-haiku-4-5-20251001`.
    2. An id of the `claude-`, `gpt-` (also `chatgpt-`, `o1`, `o3`, `o4`), `gemini-`
       or `grok-` family goes to that family's own provider (`anthropic`, `openai`,
       `google`, `xai`) as written, when the project has a provider key for it. No
       other provider is tried for such an id, and the provider's own 404 comes back
       if the provider does not know it. Project routing still applies.
    3. While the `provider-model-lists` feature is on: an id that the model list of
       exactly one provider's stored keys in the project names goes to that provider,
       on a key whose list names it. An id that more than one provider's keys list
       returns 400 `model_ambiguous`, whose message names each pinned form, such as
       `deepseek/<id>`.
    4. Anything else returns 404 with `error.code` `model_not_found`, in the
       format's own envelope, as OpenAI and Anthropic answer a model they do not
       serve. The message names the id and shows how to pin it.

    `allowed_models` stays exact: an unlisted id is served only when the list names
    that plain id or pins it to that same provider. An alias and the id it names
    count as the same model.

    The envelope and each item also carry OpenAI's list fields (`object`, `created`,
    `owned_by`), so an OpenAI SDK's `models.list()` reads the response. Meadow keeps
    no release dates, so `created` is always 0.

    Each provider of a catalog model carries `param_rules`: the fields the model
    takes in each format on that provider, the output cap field and its minimum,
    whether it always reasons, and each field it refuses, bounds or renames. Meadow
    applies them on every attempt before it calls the provider: it renames a field
    that means the same under the name the model takes (listed in
    `x-meadow-translated-params`), and it refuses a field the model cannot honour
    with 400 `parameter_unsupported_for_model`, or skips that attempt when another
    provider or fallback model in the route can serve the call. A provider without
    `param_rules`, such as `openrouter`, and a model that is not in the catalog get
    every field passed through. Read them to build a request instead of matching on
    model ids. See Parameter rules in the Models guide.

    While the `provider-model-lists` feature is on (off by default until live tests
    pass), the list for a project is built from its stored provider keys. Meadow
    reads each key's own model list (OpenAI, Anthropic, Google, xAI, OpenRouter,
    DeepSeek and Fireworks), keeps it for up to 10 minutes per key, and adds the
    models the catalog does not hold. Each item then carries `source`,
    `price_source`, `pricing`, `spend_limit_callable` and, when known,
    `context_length` and `max_output_tokens`. A key whose list cannot be read within
    10 seconds, or whose list is larger than 8 MiB, adds an entry to `warnings`, and
    the rest of the list is returned. The account-wide list of a signed-in person
    with no project chosen reads no key's model list: it carries the price fields
    only. `allowed_models`, `allowed_providers`, each provider key's own
    `allowed_models` and locked project routing filter the added models as they
    filter the catalog's.

    Scope: `models`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AnthropicError | OpenAIError | ModelList
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[AnthropicError | OpenAIError | ModelList]:
    """List the models this key can reach

     Returns every model the calling key can use right now, and for each one the
    providers that can serve it and the formats each provider accepts. Call it after you
    store a provider key to check that routing sees it, and to pick a model id.

    A model is listed only when the account has a stored key for at least one of its
    providers, that key is enabled for the calling key's project, and the
    `allowed_models` of the calling key and of every key above it permit it. A provider
    the project's routing excludes, or one outside the `allowed_providers` of the
    calling key or a key above it, is left out.
    `azure` is listed for a model only when the stored `deployments` map names it.
    While `model-specialized-ga` is on, the default model of each specialized
    route, such as `deepseek-ocr` for `POST /v1/tools/ocr`, is listed with that
    `route` and no formats.
    With no usable provider key the list is empty.

    The list is not paginated. It is Meadow's own catalog. A model that is missing
    from it can still be called with a prefixed id such as `openrouter/<provider id>`.

    A plain id that is not in the catalog resolves in this order:

    1. A provider's documented alias for a listed model routes like that model.
       `claude-haiku-4-5` is Anthropic's alias for `claude-haiku-4-5-20251001`.
    2. An id of the `claude-`, `gpt-` (also `chatgpt-`, `o1`, `o3`, `o4`), `gemini-`
       or `grok-` family goes to that family's own provider (`anthropic`, `openai`,
       `google`, `xai`) as written, when the project has a provider key for it. No
       other provider is tried for such an id, and the provider's own 404 comes back
       if the provider does not know it. Project routing still applies.
    3. While the `provider-model-lists` feature is on: an id that the model list of
       exactly one provider's stored keys in the project names goes to that provider,
       on a key whose list names it. An id that more than one provider's keys list
       returns 400 `model_ambiguous`, whose message names each pinned form, such as
       `deepseek/<id>`.
    4. Anything else returns 404 with `error.code` `model_not_found`, in the
       format's own envelope, as OpenAI and Anthropic answer a model they do not
       serve. The message names the id and shows how to pin it.

    `allowed_models` stays exact: an unlisted id is served only when the list names
    that plain id or pins it to that same provider. An alias and the id it names
    count as the same model.

    The envelope and each item also carry OpenAI's list fields (`object`, `created`,
    `owned_by`), so an OpenAI SDK's `models.list()` reads the response. Meadow keeps
    no release dates, so `created` is always 0.

    Each provider of a catalog model carries `param_rules`: the fields the model
    takes in each format on that provider, the output cap field and its minimum,
    whether it always reasons, and each field it refuses, bounds or renames. Meadow
    applies them on every attempt before it calls the provider: it renames a field
    that means the same under the name the model takes (listed in
    `x-meadow-translated-params`), and it refuses a field the model cannot honour
    with 400 `parameter_unsupported_for_model`, or skips that attempt when another
    provider or fallback model in the route can serve the call. A provider without
    `param_rules`, such as `openrouter`, and a model that is not in the catalog get
    every field passed through. Read them to build a request instead of matching on
    model ids. See Parameter rules in the Models guide.

    While the `provider-model-lists` feature is on (off by default until live tests
    pass), the list for a project is built from its stored provider keys. Meadow
    reads each key's own model list (OpenAI, Anthropic, Google, xAI, OpenRouter,
    DeepSeek and Fireworks), keeps it for up to 10 minutes per key, and adds the
    models the catalog does not hold. Each item then carries `source`,
    `price_source`, `pricing`, `spend_limit_callable` and, when known,
    `context_length` and `max_output_tokens`. A key whose list cannot be read within
    10 seconds, or whose list is larger than 8 MiB, adds an entry to `warnings`, and
    the rest of the list is returned. The account-wide list of a signed-in person
    with no project chosen reads no key's model list: it carries the price fields
    only. `allowed_models`, `allowed_providers`, each provider key's own
    `allowed_models` and locked project routing filter the added models as they
    filter the catalog's.

    Scope: `models`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AnthropicError | OpenAIError | ModelList]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> AnthropicError | OpenAIError | ModelList | None:
    """List the models this key can reach

     Returns every model the calling key can use right now, and for each one the
    providers that can serve it and the formats each provider accepts. Call it after you
    store a provider key to check that routing sees it, and to pick a model id.

    A model is listed only when the account has a stored key for at least one of its
    providers, that key is enabled for the calling key's project, and the
    `allowed_models` of the calling key and of every key above it permit it. A provider
    the project's routing excludes, or one outside the `allowed_providers` of the
    calling key or a key above it, is left out.
    `azure` is listed for a model only when the stored `deployments` map names it.
    While `model-specialized-ga` is on, the default model of each specialized
    route, such as `deepseek-ocr` for `POST /v1/tools/ocr`, is listed with that
    `route` and no formats.
    With no usable provider key the list is empty.

    The list is not paginated. It is Meadow's own catalog. A model that is missing
    from it can still be called with a prefixed id such as `openrouter/<provider id>`.

    A plain id that is not in the catalog resolves in this order:

    1. A provider's documented alias for a listed model routes like that model.
       `claude-haiku-4-5` is Anthropic's alias for `claude-haiku-4-5-20251001`.
    2. An id of the `claude-`, `gpt-` (also `chatgpt-`, `o1`, `o3`, `o4`), `gemini-`
       or `grok-` family goes to that family's own provider (`anthropic`, `openai`,
       `google`, `xai`) as written, when the project has a provider key for it. No
       other provider is tried for such an id, and the provider's own 404 comes back
       if the provider does not know it. Project routing still applies.
    3. While the `provider-model-lists` feature is on: an id that the model list of
       exactly one provider's stored keys in the project names goes to that provider,
       on a key whose list names it. An id that more than one provider's keys list
       returns 400 `model_ambiguous`, whose message names each pinned form, such as
       `deepseek/<id>`.
    4. Anything else returns 404 with `error.code` `model_not_found`, in the
       format's own envelope, as OpenAI and Anthropic answer a model they do not
       serve. The message names the id and shows how to pin it.

    `allowed_models` stays exact: an unlisted id is served only when the list names
    that plain id or pins it to that same provider. An alias and the id it names
    count as the same model.

    The envelope and each item also carry OpenAI's list fields (`object`, `created`,
    `owned_by`), so an OpenAI SDK's `models.list()` reads the response. Meadow keeps
    no release dates, so `created` is always 0.

    Each provider of a catalog model carries `param_rules`: the fields the model
    takes in each format on that provider, the output cap field and its minimum,
    whether it always reasons, and each field it refuses, bounds or renames. Meadow
    applies them on every attempt before it calls the provider: it renames a field
    that means the same under the name the model takes (listed in
    `x-meadow-translated-params`), and it refuses a field the model cannot honour
    with 400 `parameter_unsupported_for_model`, or skips that attempt when another
    provider or fallback model in the route can serve the call. A provider without
    `param_rules`, such as `openrouter`, and a model that is not in the catalog get
    every field passed through. Read them to build a request instead of matching on
    model ids. See Parameter rules in the Models guide.

    While the `provider-model-lists` feature is on (off by default until live tests
    pass), the list for a project is built from its stored provider keys. Meadow
    reads each key's own model list (OpenAI, Anthropic, Google, xAI, OpenRouter,
    DeepSeek and Fireworks), keeps it for up to 10 minutes per key, and adds the
    models the catalog does not hold. Each item then carries `source`,
    `price_source`, `pricing`, `spend_limit_callable` and, when known,
    `context_length` and `max_output_tokens`. A key whose list cannot be read within
    10 seconds, or whose list is larger than 8 MiB, adds an entry to `warnings`, and
    the rest of the list is returned. The account-wide list of a signed-in person
    with no project chosen reads no key's model list: it carries the price fields
    only. `allowed_models`, `allowed_providers`, each provider key's own
    `allowed_models` and locked project routing filter the added models as they
    filter the catalog's.

    Scope: `models`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AnthropicError | OpenAIError | ModelList
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
