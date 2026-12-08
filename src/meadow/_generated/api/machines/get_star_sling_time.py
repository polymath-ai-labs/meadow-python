from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.get_star_sling_time_group_by import GetStarSlingTimeGroupBy
from ...models.get_star_sling_time_level import GetStarSlingTimeLevel
from ...models.star_sling_json_object import StarSlingJSONObject
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    org: str | Unset = UNSET,
    level: GetStarSlingTimeLevel,
    job_id: str | Unset = UNSET,
    run_id: str | Unset = UNSET,
    attempt: int | Unset = UNSET,
    repo: str | Unset = UNSET,
    workflow: str | Unset = UNSET,
    job: list[str] | Unset = UNSET,
    with_step: str | Unset = UNSET,
    step: str | Unset = UNSET,
    conclusion: str | Unset = UNSET,
    group_by: GetStarSlingTimeGroupBy | Unset = UNSET,
    window: str | Unset = UNSET,
    month: str | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["org"] = org

    json_level = level.value
    params["level"] = json_level

    params["job_id"] = job_id

    params["run_id"] = run_id

    params["attempt"] = attempt

    params["repo"] = repo

    params["workflow"] = workflow

    json_job: list[str] | Unset = UNSET
    if not isinstance(job, Unset):
        json_job = job

    params["job"] = json_job

    params["with_step"] = with_step

    params["step"] = step

    params["conclusion"] = conclusion

    json_group_by: str | Unset = UNSET
    if not isinstance(group_by, Unset):
        json_group_by = group_by.value

    params["group_by"] = json_group_by

    params["window"] = window

    params["month"] = month

    params["from"] = from_

    params["to"] = to

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/providers/starsling/time",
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

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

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
    level: GetStarSlingTimeLevel,
    job_id: str | Unset = UNSET,
    run_id: str | Unset = UNSET,
    attempt: int | Unset = UNSET,
    repo: str | Unset = UNSET,
    workflow: str | Unset = UNSET,
    job: list[str] | Unset = UNSET,
    with_step: str | Unset = UNSET,
    step: str | Unset = UNSET,
    conclusion: str | Unset = UNSET,
    group_by: GetStarSlingTimeGroupBy | Unset = UNSET,
    window: str | Unset = UNSET,
    month: str | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
) -> Response[Error | StarSlingJSONObject]:
    """Break down StarSling CI wall-clock time

     Calls StarSling `GET /api/time` using the project's stored StarSling key to
    decompose CI wall-clock time into runner-lifecycle phases, critical paths, and
    Afterburner comparisons.

    Returns 403 `feature_disabled` while `provider-starsling` is off.
    Scope: `machines`. People: `viewer` and above.

    Args:
        org (str | Unset):
        level (GetStarSlingTimeLevel):
        job_id (str | Unset):
        run_id (str | Unset):
        attempt (int | Unset):
        repo (str | Unset):
        workflow (str | Unset):
        job (list[str] | Unset):
        with_step (str | Unset):
        step (str | Unset):
        conclusion (str | Unset):
        group_by (GetStarSlingTimeGroupBy | Unset):
        window (str | Unset):
        month (str | Unset):
        from_ (str | Unset):
        to (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | StarSlingJSONObject]
    """

    kwargs = _get_kwargs(
        org=org,
        level=level,
        job_id=job_id,
        run_id=run_id,
        attempt=attempt,
        repo=repo,
        workflow=workflow,
        job=job,
        with_step=with_step,
        step=step,
        conclusion=conclusion,
        group_by=group_by,
        window=window,
        month=month,
        from_=from_,
        to=to,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    org: str | Unset = UNSET,
    level: GetStarSlingTimeLevel,
    job_id: str | Unset = UNSET,
    run_id: str | Unset = UNSET,
    attempt: int | Unset = UNSET,
    repo: str | Unset = UNSET,
    workflow: str | Unset = UNSET,
    job: list[str] | Unset = UNSET,
    with_step: str | Unset = UNSET,
    step: str | Unset = UNSET,
    conclusion: str | Unset = UNSET,
    group_by: GetStarSlingTimeGroupBy | Unset = UNSET,
    window: str | Unset = UNSET,
    month: str | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
) -> Error | StarSlingJSONObject | None:
    """Break down StarSling CI wall-clock time

     Calls StarSling `GET /api/time` using the project's stored StarSling key to
    decompose CI wall-clock time into runner-lifecycle phases, critical paths, and
    Afterburner comparisons.

    Returns 403 `feature_disabled` while `provider-starsling` is off.
    Scope: `machines`. People: `viewer` and above.

    Args:
        org (str | Unset):
        level (GetStarSlingTimeLevel):
        job_id (str | Unset):
        run_id (str | Unset):
        attempt (int | Unset):
        repo (str | Unset):
        workflow (str | Unset):
        job (list[str] | Unset):
        with_step (str | Unset):
        step (str | Unset):
        conclusion (str | Unset):
        group_by (GetStarSlingTimeGroupBy | Unset):
        window (str | Unset):
        month (str | Unset):
        from_ (str | Unset):
        to (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | StarSlingJSONObject
    """

    return sync_detailed(
        client=client,
        org=org,
        level=level,
        job_id=job_id,
        run_id=run_id,
        attempt=attempt,
        repo=repo,
        workflow=workflow,
        job=job,
        with_step=with_step,
        step=step,
        conclusion=conclusion,
        group_by=group_by,
        window=window,
        month=month,
        from_=from_,
        to=to,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    org: str | Unset = UNSET,
    level: GetStarSlingTimeLevel,
    job_id: str | Unset = UNSET,
    run_id: str | Unset = UNSET,
    attempt: int | Unset = UNSET,
    repo: str | Unset = UNSET,
    workflow: str | Unset = UNSET,
    job: list[str] | Unset = UNSET,
    with_step: str | Unset = UNSET,
    step: str | Unset = UNSET,
    conclusion: str | Unset = UNSET,
    group_by: GetStarSlingTimeGroupBy | Unset = UNSET,
    window: str | Unset = UNSET,
    month: str | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
) -> Response[Error | StarSlingJSONObject]:
    """Break down StarSling CI wall-clock time

     Calls StarSling `GET /api/time` using the project's stored StarSling key to
    decompose CI wall-clock time into runner-lifecycle phases, critical paths, and
    Afterburner comparisons.

    Returns 403 `feature_disabled` while `provider-starsling` is off.
    Scope: `machines`. People: `viewer` and above.

    Args:
        org (str | Unset):
        level (GetStarSlingTimeLevel):
        job_id (str | Unset):
        run_id (str | Unset):
        attempt (int | Unset):
        repo (str | Unset):
        workflow (str | Unset):
        job (list[str] | Unset):
        with_step (str | Unset):
        step (str | Unset):
        conclusion (str | Unset):
        group_by (GetStarSlingTimeGroupBy | Unset):
        window (str | Unset):
        month (str | Unset):
        from_ (str | Unset):
        to (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | StarSlingJSONObject]
    """

    kwargs = _get_kwargs(
        org=org,
        level=level,
        job_id=job_id,
        run_id=run_id,
        attempt=attempt,
        repo=repo,
        workflow=workflow,
        job=job,
        with_step=with_step,
        step=step,
        conclusion=conclusion,
        group_by=group_by,
        window=window,
        month=month,
        from_=from_,
        to=to,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    org: str | Unset = UNSET,
    level: GetStarSlingTimeLevel,
    job_id: str | Unset = UNSET,
    run_id: str | Unset = UNSET,
    attempt: int | Unset = UNSET,
    repo: str | Unset = UNSET,
    workflow: str | Unset = UNSET,
    job: list[str] | Unset = UNSET,
    with_step: str | Unset = UNSET,
    step: str | Unset = UNSET,
    conclusion: str | Unset = UNSET,
    group_by: GetStarSlingTimeGroupBy | Unset = UNSET,
    window: str | Unset = UNSET,
    month: str | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
) -> Error | StarSlingJSONObject | None:
    """Break down StarSling CI wall-clock time

     Calls StarSling `GET /api/time` using the project's stored StarSling key to
    decompose CI wall-clock time into runner-lifecycle phases, critical paths, and
    Afterburner comparisons.

    Returns 403 `feature_disabled` while `provider-starsling` is off.
    Scope: `machines`. People: `viewer` and above.

    Args:
        org (str | Unset):
        level (GetStarSlingTimeLevel):
        job_id (str | Unset):
        run_id (str | Unset):
        attempt (int | Unset):
        repo (str | Unset):
        workflow (str | Unset):
        job (list[str] | Unset):
        with_step (str | Unset):
        step (str | Unset):
        conclusion (str | Unset):
        group_by (GetStarSlingTimeGroupBy | Unset):
        window (str | Unset):
        month (str | Unset):
        from_ (str | Unset):
        to (str | Unset):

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
            level=level,
            job_id=job_id,
            run_id=run_id,
            attempt=attempt,
            repo=repo,
            workflow=workflow,
            job=job,
            with_step=with_step,
            step=step,
            conclusion=conclusion,
            group_by=group_by,
            window=window,
            month=month,
            from_=from_,
            to=to,
        )
    ).parsed
