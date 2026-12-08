from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.list_star_sling_jobs_afterburner import ListStarSlingJobsAfterburner
from ...models.star_sling_json_object import StarSlingJSONObject
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    org: str | Unset = UNSET,
    run_id: str | Unset = UNSET,
    repo: str | Unset = UNSET,
    conclusion: list[str] | Unset = UNSET,
    afterburner: ListStarSlingJobsAfterburner | Unset = UNSET,
    window: str | Unset = UNSET,
    month: str | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["org"] = org

    params["run_id"] = run_id

    params["repo"] = repo

    json_conclusion: list[str] | Unset = UNSET
    if not isinstance(conclusion, Unset):
        json_conclusion = conclusion

    params["conclusion"] = json_conclusion

    json_afterburner: str | Unset = UNSET
    if not isinstance(afterburner, Unset):
        json_afterburner = afterburner.value

    params["afterburner"] = json_afterburner

    params["window"] = window

    params["month"] = month

    params["from"] = from_

    params["to"] = to

    params["limit"] = limit

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/providers/starsling/jobs",
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | StarSlingJSONObject:
    if response.status_code == 200:
        response_200 = StarSlingJSONObject.from_dict(response.json())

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

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())

        return response_422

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
) -> Response[Error | StarSlingJSONObject]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    org: str | Unset = UNSET,
    run_id: str | Unset = UNSET,
    repo: str | Unset = UNSET,
    conclusion: list[str] | Unset = UNSET,
    afterburner: ListStarSlingJobsAfterburner | Unset = UNSET,
    window: str | Unset = UNSET,
    month: str | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
) -> Response[Error | StarSlingJSONObject]:
    """List StarSling workflow jobs

     Calls StarSling `GET /api/jobs` using the project's stored StarSling key.
    Supports filtering by `run_id`, `repo`, `conclusion`, `afterburner` engagement,
    and time window.

    Returns 403 `feature_disabled` while `provider-starsling` is off.
    Scope: `machines`. People: `viewer` and above.

    Args:
        org (str | Unset):
        run_id (str | Unset):
        repo (str | Unset):
        conclusion (list[str] | Unset):
        afterburner (ListStarSlingJobsAfterburner | Unset):
        window (str | Unset):
        month (str | Unset):
        from_ (str | Unset):
        to (str | Unset):
        limit (int | Unset):
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | StarSlingJSONObject]
    """

    kwargs = _get_kwargs(
        org=org,
        run_id=run_id,
        repo=repo,
        conclusion=conclusion,
        afterburner=afterburner,
        window=window,
        month=month,
        from_=from_,
        to=to,
        limit=limit,
        cursor=cursor,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    org: str | Unset = UNSET,
    run_id: str | Unset = UNSET,
    repo: str | Unset = UNSET,
    conclusion: list[str] | Unset = UNSET,
    afterburner: ListStarSlingJobsAfterburner | Unset = UNSET,
    window: str | Unset = UNSET,
    month: str | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
) -> Error | StarSlingJSONObject | None:
    """List StarSling workflow jobs

     Calls StarSling `GET /api/jobs` using the project's stored StarSling key.
    Supports filtering by `run_id`, `repo`, `conclusion`, `afterburner` engagement,
    and time window.

    Returns 403 `feature_disabled` while `provider-starsling` is off.
    Scope: `machines`. People: `viewer` and above.

    Args:
        org (str | Unset):
        run_id (str | Unset):
        repo (str | Unset):
        conclusion (list[str] | Unset):
        afterburner (ListStarSlingJobsAfterburner | Unset):
        window (str | Unset):
        month (str | Unset):
        from_ (str | Unset):
        to (str | Unset):
        limit (int | Unset):
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | StarSlingJSONObject
    """

    return sync_detailed(
        client=client,
        org=org,
        run_id=run_id,
        repo=repo,
        conclusion=conclusion,
        afterburner=afterburner,
        window=window,
        month=month,
        from_=from_,
        to=to,
        limit=limit,
        cursor=cursor,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    org: str | Unset = UNSET,
    run_id: str | Unset = UNSET,
    repo: str | Unset = UNSET,
    conclusion: list[str] | Unset = UNSET,
    afterburner: ListStarSlingJobsAfterburner | Unset = UNSET,
    window: str | Unset = UNSET,
    month: str | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
) -> Response[Error | StarSlingJSONObject]:
    """List StarSling workflow jobs

     Calls StarSling `GET /api/jobs` using the project's stored StarSling key.
    Supports filtering by `run_id`, `repo`, `conclusion`, `afterburner` engagement,
    and time window.

    Returns 403 `feature_disabled` while `provider-starsling` is off.
    Scope: `machines`. People: `viewer` and above.

    Args:
        org (str | Unset):
        run_id (str | Unset):
        repo (str | Unset):
        conclusion (list[str] | Unset):
        afterburner (ListStarSlingJobsAfterburner | Unset):
        window (str | Unset):
        month (str | Unset):
        from_ (str | Unset):
        to (str | Unset):
        limit (int | Unset):
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | StarSlingJSONObject]
    """

    kwargs = _get_kwargs(
        org=org,
        run_id=run_id,
        repo=repo,
        conclusion=conclusion,
        afterburner=afterburner,
        window=window,
        month=month,
        from_=from_,
        to=to,
        limit=limit,
        cursor=cursor,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    org: str | Unset = UNSET,
    run_id: str | Unset = UNSET,
    repo: str | Unset = UNSET,
    conclusion: list[str] | Unset = UNSET,
    afterburner: ListStarSlingJobsAfterburner | Unset = UNSET,
    window: str | Unset = UNSET,
    month: str | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
) -> Error | StarSlingJSONObject | None:
    """List StarSling workflow jobs

     Calls StarSling `GET /api/jobs` using the project's stored StarSling key.
    Supports filtering by `run_id`, `repo`, `conclusion`, `afterburner` engagement,
    and time window.

    Returns 403 `feature_disabled` while `provider-starsling` is off.
    Scope: `machines`. People: `viewer` and above.

    Args:
        org (str | Unset):
        run_id (str | Unset):
        repo (str | Unset):
        conclusion (list[str] | Unset):
        afterburner (ListStarSlingJobsAfterburner | Unset):
        window (str | Unset):
        month (str | Unset):
        from_ (str | Unset):
        to (str | Unset):
        limit (int | Unset):
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | StarSlingJSONObject
    """

    return (
        await asyncio_detailed(
            client=client,
            org=org,
            run_id=run_id,
            repo=repo,
            conclusion=conclusion,
            afterburner=afterburner,
            window=window,
            month=month,
            from_=from_,
            to=to,
            limit=limit,
            cursor=cursor,
        )
    ).parsed
