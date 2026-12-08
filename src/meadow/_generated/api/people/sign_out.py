from http import HTTPStatus
from typing import Any, cast

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/me/sign-out",
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Any | Error:
    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Any | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[Any | Error]:
    """Sign out the session that sends the call

     Ends the session the token belongs to. From then on every token of that
    session, including a copy of this one and a token refreshed from it later,
    gets 401 `session_token_revoked`. The person's other sessions, such as one in
    another browser, keep working until they expire. The dashboard calls this
    when the person signs out, before it clears the cookies. Signing out twice is
    not possible: the second call already gets 401.

    People: any signed-in person, with or without an account, and a member of a
    disabled account too. An API key gets 403 `scope_missing`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/me/sign-out" -H "Authorization: Bearer $SESSION_TOKEN"
    ```

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
) -> Any | Error | None:
    """Sign out the session that sends the call

     Ends the session the token belongs to. From then on every token of that
    session, including a copy of this one and a token refreshed from it later,
    gets 401 `session_token_revoked`. The person's other sessions, such as one in
    another browser, keep working until they expire. The dashboard calls this
    when the person signs out, before it clears the cookies. Signing out twice is
    not possible: the second call already gets 401.

    People: any signed-in person, with or without an account, and a member of a
    disabled account too. An API key gets 403 `scope_missing`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/me/sign-out" -H "Authorization: Bearer $SESSION_TOKEN"
    ```

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[Any | Error]:
    """Sign out the session that sends the call

     Ends the session the token belongs to. From then on every token of that
    session, including a copy of this one and a token refreshed from it later,
    gets 401 `session_token_revoked`. The person's other sessions, such as one in
    another browser, keep working until they expire. The dashboard calls this
    when the person signs out, before it clears the cookies. Signing out twice is
    not possible: the second call already gets 401.

    People: any signed-in person, with or without an account, and a member of a
    disabled account too. An API key gets 403 `scope_missing`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/me/sign-out" -H "Authorization: Bearer $SESSION_TOKEN"
    ```

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
) -> Any | Error | None:
    """Sign out the session that sends the call

     Ends the session the token belongs to. From then on every token of that
    session, including a copy of this one and a token refreshed from it later,
    gets 401 `session_token_revoked`. The person's other sessions, such as one in
    another browser, keep working until they expire. The dashboard calls this
    when the person signs out, before it clears the cookies. Signing out twice is
    not possible: the second call already gets 401.

    People: any signed-in person, with or without an account, and a member of a
    disabled account too. An API key gets 403 `scope_missing`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/me/sign-out" -H "Authorization: Bearer $SESSION_TOKEN"
    ```

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
