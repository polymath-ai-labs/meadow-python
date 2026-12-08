from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.egress_secret import EgressSecret
from ...models.egress_secret_put import EgressSecretPut
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    name: str,
    *,
    body: EgressSecretPut,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/egress-secrets/{name}".format(
            name=quote(str(name), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> EgressSecret | Error:
    if response.status_code == 200:
        response_200 = EgressSecret.from_dict(response.json())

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
) -> Response[EgressSecret | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    name: str,
    *,
    client: AuthenticatedClient | Client,
    body: EgressSecretPut,
) -> Response[EgressSecret | Error]:
    """Store or replace an egress secret

     Stores the value, encrypted, with the header it goes in and the hosts it may be
    sent to, in place of any earlier secret with this name. Meadow never returns the
    value. A machine that already started keeps the copy its provider holds; a new
    machine gets the new value.

    `value` is the whole header value, so store a bearer token as `Bearer <token>`.
    It is 8 to 4096 bytes with no line break or other control character. `header`
    is an HTTP header name; `Host`, `Content-Length`, `Transfer-Encoding`,
    `Connection`, `Upgrade`, `Keep-Alive`, `TE`, `Trailer` and every `Proxy-` header
    are refused. `hosts` holds 1 to 10 exact host names such as `api.github.com`: no
    wildcard, port, path or IP address. The provider sends the header on HTTPS to
    port 443 of those hosts only. `keys_may_use` lets an API key with the
    `egress_secrets` scope name the secret in a create; left out, it is false and only
    owners and admins signed in to the dashboard can. A project stores up to 50.

    `json_field` in place of `header` stores a secret that goes in the request body:
    Blaxel's proxy merges `{"<json_field>": "<value>"}` into the top-level JSON
    object of each POST, PUT and PATCH request with a JSON body to `hosts`, over
    HTTPS. A field of the same name that the machine sent is replaced. It is 1 to 64
    of letters, digits, `_` and `-`, not starting with a digit or `-`. The same
    `hosts` rules apply: exact names, no wildcard. Meadow cannot see the bodies the
    machine sends, so it does not check their size or whether they stream; Blaxel's
    proxy decides what it rewrites, and a body it does not rewrite goes out without
    the field. A create that names such a secret runs on Blaxel only: every other
    provider is skipped as unsupported, with the detail `only Blaxel puts an egress secret in a JSON
    body`. Off by default, behind the
    `blaxel-egress-json` feature flag: while it is off, a body with `json_field`
    returns 403 `feature_disabled`, and so does a create that names such a secret.

    Scope: `admin`.

    Args:
        name (str):
        body (EgressSecretPut): Unknown fields return 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EgressSecret | Error]
    """

    kwargs = _get_kwargs(
        name=name,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    name: str,
    *,
    client: AuthenticatedClient | Client,
    body: EgressSecretPut,
) -> EgressSecret | Error | None:
    """Store or replace an egress secret

     Stores the value, encrypted, with the header it goes in and the hosts it may be
    sent to, in place of any earlier secret with this name. Meadow never returns the
    value. A machine that already started keeps the copy its provider holds; a new
    machine gets the new value.

    `value` is the whole header value, so store a bearer token as `Bearer <token>`.
    It is 8 to 4096 bytes with no line break or other control character. `header`
    is an HTTP header name; `Host`, `Content-Length`, `Transfer-Encoding`,
    `Connection`, `Upgrade`, `Keep-Alive`, `TE`, `Trailer` and every `Proxy-` header
    are refused. `hosts` holds 1 to 10 exact host names such as `api.github.com`: no
    wildcard, port, path or IP address. The provider sends the header on HTTPS to
    port 443 of those hosts only. `keys_may_use` lets an API key with the
    `egress_secrets` scope name the secret in a create; left out, it is false and only
    owners and admins signed in to the dashboard can. A project stores up to 50.

    `json_field` in place of `header` stores a secret that goes in the request body:
    Blaxel's proxy merges `{"<json_field>": "<value>"}` into the top-level JSON
    object of each POST, PUT and PATCH request with a JSON body to `hosts`, over
    HTTPS. A field of the same name that the machine sent is replaced. It is 1 to 64
    of letters, digits, `_` and `-`, not starting with a digit or `-`. The same
    `hosts` rules apply: exact names, no wildcard. Meadow cannot see the bodies the
    machine sends, so it does not check their size or whether they stream; Blaxel's
    proxy decides what it rewrites, and a body it does not rewrite goes out without
    the field. A create that names such a secret runs on Blaxel only: every other
    provider is skipped as unsupported, with the detail `only Blaxel puts an egress secret in a JSON
    body`. Off by default, behind the
    `blaxel-egress-json` feature flag: while it is off, a body with `json_field`
    returns 403 `feature_disabled`, and so does a create that names such a secret.

    Scope: `admin`.

    Args:
        name (str):
        body (EgressSecretPut): Unknown fields return 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EgressSecret | Error
    """

    return sync_detailed(
        name=name,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    name: str,
    *,
    client: AuthenticatedClient | Client,
    body: EgressSecretPut,
) -> Response[EgressSecret | Error]:
    """Store or replace an egress secret

     Stores the value, encrypted, with the header it goes in and the hosts it may be
    sent to, in place of any earlier secret with this name. Meadow never returns the
    value. A machine that already started keeps the copy its provider holds; a new
    machine gets the new value.

    `value` is the whole header value, so store a bearer token as `Bearer <token>`.
    It is 8 to 4096 bytes with no line break or other control character. `header`
    is an HTTP header name; `Host`, `Content-Length`, `Transfer-Encoding`,
    `Connection`, `Upgrade`, `Keep-Alive`, `TE`, `Trailer` and every `Proxy-` header
    are refused. `hosts` holds 1 to 10 exact host names such as `api.github.com`: no
    wildcard, port, path or IP address. The provider sends the header on HTTPS to
    port 443 of those hosts only. `keys_may_use` lets an API key with the
    `egress_secrets` scope name the secret in a create; left out, it is false and only
    owners and admins signed in to the dashboard can. A project stores up to 50.

    `json_field` in place of `header` stores a secret that goes in the request body:
    Blaxel's proxy merges `{"<json_field>": "<value>"}` into the top-level JSON
    object of each POST, PUT and PATCH request with a JSON body to `hosts`, over
    HTTPS. A field of the same name that the machine sent is replaced. It is 1 to 64
    of letters, digits, `_` and `-`, not starting with a digit or `-`. The same
    `hosts` rules apply: exact names, no wildcard. Meadow cannot see the bodies the
    machine sends, so it does not check their size or whether they stream; Blaxel's
    proxy decides what it rewrites, and a body it does not rewrite goes out without
    the field. A create that names such a secret runs on Blaxel only: every other
    provider is skipped as unsupported, with the detail `only Blaxel puts an egress secret in a JSON
    body`. Off by default, behind the
    `blaxel-egress-json` feature flag: while it is off, a body with `json_field`
    returns 403 `feature_disabled`, and so does a create that names such a secret.

    Scope: `admin`.

    Args:
        name (str):
        body (EgressSecretPut): Unknown fields return 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EgressSecret | Error]
    """

    kwargs = _get_kwargs(
        name=name,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    name: str,
    *,
    client: AuthenticatedClient | Client,
    body: EgressSecretPut,
) -> EgressSecret | Error | None:
    """Store or replace an egress secret

     Stores the value, encrypted, with the header it goes in and the hosts it may be
    sent to, in place of any earlier secret with this name. Meadow never returns the
    value. A machine that already started keeps the copy its provider holds; a new
    machine gets the new value.

    `value` is the whole header value, so store a bearer token as `Bearer <token>`.
    It is 8 to 4096 bytes with no line break or other control character. `header`
    is an HTTP header name; `Host`, `Content-Length`, `Transfer-Encoding`,
    `Connection`, `Upgrade`, `Keep-Alive`, `TE`, `Trailer` and every `Proxy-` header
    are refused. `hosts` holds 1 to 10 exact host names such as `api.github.com`: no
    wildcard, port, path or IP address. The provider sends the header on HTTPS to
    port 443 of those hosts only. `keys_may_use` lets an API key with the
    `egress_secrets` scope name the secret in a create; left out, it is false and only
    owners and admins signed in to the dashboard can. A project stores up to 50.

    `json_field` in place of `header` stores a secret that goes in the request body:
    Blaxel's proxy merges `{"<json_field>": "<value>"}` into the top-level JSON
    object of each POST, PUT and PATCH request with a JSON body to `hosts`, over
    HTTPS. A field of the same name that the machine sent is replaced. It is 1 to 64
    of letters, digits, `_` and `-`, not starting with a digit or `-`. The same
    `hosts` rules apply: exact names, no wildcard. Meadow cannot see the bodies the
    machine sends, so it does not check their size or whether they stream; Blaxel's
    proxy decides what it rewrites, and a body it does not rewrite goes out without
    the field. A create that names such a secret runs on Blaxel only: every other
    provider is skipped as unsupported, with the detail `only Blaxel puts an egress secret in a JSON
    body`. Off by default, behind the
    `blaxel-egress-json` feature flag: while it is off, a body with `json_field`
    returns 403 `feature_disabled`, and so does a create that names such a secret.

    Scope: `admin`.

    Args:
        name (str):
        body (EgressSecretPut): Unknown fields return 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EgressSecret | Error
    """

    return (
        await asyncio_detailed(
            name=name,
            client=client,
            body=body,
        )
    ).parsed
