from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.upload_file_archive import UploadFileArchive
from ...types import UNSET, File, Response, Unset


def _get_kwargs(
    sandbox_id: str,
    *,
    body: File,
    path: str,
    archive: UploadFileArchive | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["path"] = path

    json_archive: str | Unset = UNSET
    if not isinstance(archive, Unset):
        json_archive = archive.value

    params["archive"] = json_archive

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/sandboxes/{sandbox_id}/files".format(
            sandbox_id=quote(str(sandbox_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["content"] = body.payload
    headers["Content-Type"] = "application/octet-stream"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Any | Error:
    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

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

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())

        return response_409

    if response.status_code == 413:
        response_413 = Error.from_dict(response.json())

        return response_413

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Any | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: File,
    path: str,
    archive: UploadFileArchive | Unset = UNSET,
) -> Response[Any | Error]:
    """ Write a file, or unpack a tar into a directory

     Without `archive`, writes the request body to the file at `path`, creating
    parent directories and replacing an existing file.

    With `archive=tar`, unpacks the body, an uncompressed tar, into the directory at
    `path`, creating it if needed. Entry paths must be relative and stay inside
    `path`. A link that points outside it returns 400.

    Files are written as the image's default user, which is `root` for most images.
    A single file gets mode 0644. Entries of a tar keep the mode and the numeric
    owner recorded in the archive. There is no parameter for the owner or the mode,
    and an unknown query parameter is ignored. To let another user write to the
    files, run `chown` or `chmod` with `exec` afterwards.

    The upload is all or nothing for an archive Meadow refuses. Meadow checks the
    whole body before the sandbox unpacks any of it, so a 400 `invalid tar archive`
    (a gzipped tar, a body that is not a tar, a tar that is cut short or whose
    length is not a multiple of 512 bytes) or a 400 for an entry that leaves `path`
    writes no file. On Modal the empty directory at `path` may have been created.

    One case can still write some entries: the archive passes Meadow's check and
    the `tar` program inside the sandbox then fails part of the way through, for
    example on a full disk or a directory it may not write to. That returns 400
    `the sandbox could not unpack the tar archive; some entries may have been
    written`. Remove the directory with `exec` before you send it again.

    The body is at most 100 MiB. A larger one returns 413. The upload must finish
    within 10 minutes. The call counts as sandbox activity while it is open.

    Scope: `sandboxes`.

    ```bash
    curl -sS -X PUT "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/files?path=/tmp/data/notes.txt" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/octet-stream" \\
      --data-binary @notes.txt

    tar -cf - -C ./project . | curl -sS -X PUT \\
      "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/files?path=/tmp/project&archive=tar" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/octet-stream" \\
      --data-binary @-
    ```

    Args:
        sandbox_id (str):
        path (str):
        archive (UploadFileArchive | Unset):
        body (File):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
     """

    kwargs = _get_kwargs(
        sandbox_id=sandbox_id,
        body=body,
        path=path,
        archive=archive,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: File,
    path: str,
    archive: UploadFileArchive | Unset = UNSET,
) -> Any | Error | None:
    """ Write a file, or unpack a tar into a directory

     Without `archive`, writes the request body to the file at `path`, creating
    parent directories and replacing an existing file.

    With `archive=tar`, unpacks the body, an uncompressed tar, into the directory at
    `path`, creating it if needed. Entry paths must be relative and stay inside
    `path`. A link that points outside it returns 400.

    Files are written as the image's default user, which is `root` for most images.
    A single file gets mode 0644. Entries of a tar keep the mode and the numeric
    owner recorded in the archive. There is no parameter for the owner or the mode,
    and an unknown query parameter is ignored. To let another user write to the
    files, run `chown` or `chmod` with `exec` afterwards.

    The upload is all or nothing for an archive Meadow refuses. Meadow checks the
    whole body before the sandbox unpacks any of it, so a 400 `invalid tar archive`
    (a gzipped tar, a body that is not a tar, a tar that is cut short or whose
    length is not a multiple of 512 bytes) or a 400 for an entry that leaves `path`
    writes no file. On Modal the empty directory at `path` may have been created.

    One case can still write some entries: the archive passes Meadow's check and
    the `tar` program inside the sandbox then fails part of the way through, for
    example on a full disk or a directory it may not write to. That returns 400
    `the sandbox could not unpack the tar archive; some entries may have been
    written`. Remove the directory with `exec` before you send it again.

    The body is at most 100 MiB. A larger one returns 413. The upload must finish
    within 10 minutes. The call counts as sandbox activity while it is open.

    Scope: `sandboxes`.

    ```bash
    curl -sS -X PUT "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/files?path=/tmp/data/notes.txt" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/octet-stream" \\
      --data-binary @notes.txt

    tar -cf - -C ./project . | curl -sS -X PUT \\
      "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/files?path=/tmp/project&archive=tar" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/octet-stream" \\
      --data-binary @-
    ```

    Args:
        sandbox_id (str):
        path (str):
        archive (UploadFileArchive | Unset):
        body (File):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """

    return sync_detailed(
        sandbox_id=sandbox_id,
        client=client,
        body=body,
        path=path,
        archive=archive,
    ).parsed


async def asyncio_detailed(
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: File,
    path: str,
    archive: UploadFileArchive | Unset = UNSET,
) -> Response[Any | Error]:
    """ Write a file, or unpack a tar into a directory

     Without `archive`, writes the request body to the file at `path`, creating
    parent directories and replacing an existing file.

    With `archive=tar`, unpacks the body, an uncompressed tar, into the directory at
    `path`, creating it if needed. Entry paths must be relative and stay inside
    `path`. A link that points outside it returns 400.

    Files are written as the image's default user, which is `root` for most images.
    A single file gets mode 0644. Entries of a tar keep the mode and the numeric
    owner recorded in the archive. There is no parameter for the owner or the mode,
    and an unknown query parameter is ignored. To let another user write to the
    files, run `chown` or `chmod` with `exec` afterwards.

    The upload is all or nothing for an archive Meadow refuses. Meadow checks the
    whole body before the sandbox unpacks any of it, so a 400 `invalid tar archive`
    (a gzipped tar, a body that is not a tar, a tar that is cut short or whose
    length is not a multiple of 512 bytes) or a 400 for an entry that leaves `path`
    writes no file. On Modal the empty directory at `path` may have been created.

    One case can still write some entries: the archive passes Meadow's check and
    the `tar` program inside the sandbox then fails part of the way through, for
    example on a full disk or a directory it may not write to. That returns 400
    `the sandbox could not unpack the tar archive; some entries may have been
    written`. Remove the directory with `exec` before you send it again.

    The body is at most 100 MiB. A larger one returns 413. The upload must finish
    within 10 minutes. The call counts as sandbox activity while it is open.

    Scope: `sandboxes`.

    ```bash
    curl -sS -X PUT "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/files?path=/tmp/data/notes.txt" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/octet-stream" \\
      --data-binary @notes.txt

    tar -cf - -C ./project . | curl -sS -X PUT \\
      "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/files?path=/tmp/project&archive=tar" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/octet-stream" \\
      --data-binary @-
    ```

    Args:
        sandbox_id (str):
        path (str):
        archive (UploadFileArchive | Unset):
        body (File):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
     """

    kwargs = _get_kwargs(
        sandbox_id=sandbox_id,
        body=body,
        path=path,
        archive=archive,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: File,
    path: str,
    archive: UploadFileArchive | Unset = UNSET,
) -> Any | Error | None:
    """ Write a file, or unpack a tar into a directory

     Without `archive`, writes the request body to the file at `path`, creating
    parent directories and replacing an existing file.

    With `archive=tar`, unpacks the body, an uncompressed tar, into the directory at
    `path`, creating it if needed. Entry paths must be relative and stay inside
    `path`. A link that points outside it returns 400.

    Files are written as the image's default user, which is `root` for most images.
    A single file gets mode 0644. Entries of a tar keep the mode and the numeric
    owner recorded in the archive. There is no parameter for the owner or the mode,
    and an unknown query parameter is ignored. To let another user write to the
    files, run `chown` or `chmod` with `exec` afterwards.

    The upload is all or nothing for an archive Meadow refuses. Meadow checks the
    whole body before the sandbox unpacks any of it, so a 400 `invalid tar archive`
    (a gzipped tar, a body that is not a tar, a tar that is cut short or whose
    length is not a multiple of 512 bytes) or a 400 for an entry that leaves `path`
    writes no file. On Modal the empty directory at `path` may have been created.

    One case can still write some entries: the archive passes Meadow's check and
    the `tar` program inside the sandbox then fails part of the way through, for
    example on a full disk or a directory it may not write to. That returns 400
    `the sandbox could not unpack the tar archive; some entries may have been
    written`. Remove the directory with `exec` before you send it again.

    The body is at most 100 MiB. A larger one returns 413. The upload must finish
    within 10 minutes. The call counts as sandbox activity while it is open.

    Scope: `sandboxes`.

    ```bash
    curl -sS -X PUT "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/files?path=/tmp/data/notes.txt" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/octet-stream" \\
      --data-binary @notes.txt

    tar -cf - -C ./project . | curl -sS -X PUT \\
      "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/files?path=/tmp/project&archive=tar" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/octet-stream" \\
      --data-binary @-
    ```

    Args:
        sandbox_id (str):
        path (str):
        archive (UploadFileArchive | Unset):
        body (File):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """

    return (
        await asyncio_detailed(
            sandbox_id=sandbox_id,
            client=client,
            body=body,
            path=path,
            archive=archive,
        )
    ).parsed
