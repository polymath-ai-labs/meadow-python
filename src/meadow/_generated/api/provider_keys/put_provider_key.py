from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.provider_key import ProviderKey
from ...models.provider_key_write import ProviderKeyWrite
from ...models.provider_slug import ProviderSlug
from ...types import Response


def _get_kwargs(
    provider: ProviderSlug,
    *,
    body: ProviderKeyWrite,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/provider-keys/{provider}".format(
            provider=quote(str(provider), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ProviderKey:
    if response.status_code == 200:
        response_200 = ProviderKey.from_dict(response.json())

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


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | ProviderKey]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    provider: ProviderSlug,
    *,
    client: AuthenticatedClient | Client,
    body: ProviderKeyWrite,
) -> Response[Error | ProviderKey]:
    """ Store or replace a vendor credential

     Stores the credential of the provider's first key in the project in context (the
    key at position 1), replacing the credential stored for it before. A provider with
    no key there gets one named `default`. A provider with several keys keeps the others: use
    `PUT /v1/provider-keys/{provider}/keys/{name}` to add or replace one by name. Meadow first makes one
    cheap read call to the vendor to check the
    credential. A credential the vendor rejects is not saved and the call returns
    400. If the vendor cannot be reached the call returns 502, and you can retry.

    `credentials` depends on the provider:

    | Provider | Fields |
    | --- | --- |
    | `anthropic`, `openai`, `google`, `xai`, `openrouter`, `fireworks`, `deepseek` | `api_key` |
    | `azure` | `api_key`, `endpoint`, `deployments`, and optionally `api_version` and
    `deployment_types` |
    | `bedrock` | `access_key_id`, `secret_access_key`, `region`, and optionally `session_token` and
    `inference_profile`; or `api_key`, `region`, and optionally `inference_profile` |
    | `vertex` | `service_account_json`, `project`, `region` |
    | `daytona` | `api_key`, and optionally `organization_id` |
    | `modal` | `token_id`, `token_secret`, and optionally `environment` |
    | `e2b` | `api_key` (an E2B project API key; the key selects the project) |
    | `blaxel` | `api_key`, `workspace` (a Blaxel API key and the name of the workspace it reaches) |
    | `vercel` | `token`, `team_id`, `project_id` (a Vercel access token with access to the team, and
    the project that holds the sandboxes) |
    | `instabox` | `api_key` (an InstaBox API key, `ibk_...`; the key selects the workspace) |
    | `boat` | `api_key` (a Boat API key, `boat_...`; the key acts as its account or organization) |
    | `primeintellect` | `api_key`, and optionally `team_id` (a Prime Intellect API key with the
    `sandbox` scope, and the team that holds and pays for the sandboxes) |

    Rules:

    - A field that is not in the table returns 400.
    - `azure`: `endpoint` is the bare `https` origin of your Azure OpenAI resource.
      `deployments` maps a Meadow model id to your deployment name and must not be
      empty. It decides which unpinned models route to Azure. A model id written
      `azure/<deployment>` is sent to that deployment as written. Leave
      `api_version` out to use Azure's v1 API, which takes no `api-version`. Send
      it to use the dated API. One credential holds one resource and one deployment
      per model. `deployment_types` maps a deployment name to Azure's deployment
      type code (`GlobalStandard`, `DataZoneStandard`, `Standard`,
      `GlobalProvisionedManaged`, `DataZoneProvisionedManaged`, `ProvisionedManaged`,
      `GlobalBatch`, `DataZoneBatch`, `DeveloperTier`). Calls are priced only on a
      `GlobalStandard` deployment; another type, or none, leaves the call with no cost.
    - `bedrock`: an IAM user access key, or a Bedrock API key in `api_key` (not
      both). `region` is a standard AWS region name such as `us-east-1`. Send
      `session_token` with temporary credentials from STS. With `api_key`, Meadow
      calls Bedrock's Anthropic Messages route (`/anthropic/v1/messages`) and does
      not check the key with AWS before storing it. `inference_profile` is
      `global` (the default), `us`, `eu` or `none`, and decides where AWS may
      process a call: see Bedrock under Models. `us` needs a `us-` region and `eu`
      an `eu-` region, or the call returns 400.
    - `vertex`: `service_account_json` is the service account key, as a JSON object
      or as a string holding it. `project` is the project whose Vertex AI serves the
      calls. `region` is `global`, the multi-regions `us` or `eu`, or one region
      such as `us-east5`. The `token_uri` inside the key is ignored. The service
      account needs `aiplatform.endpoints.predict` on `project` (the Vertex AI User
      role has it), or the call returns 400.
    - The check at store time does not prove that a model call will work. Azure's
      check lists models and Bedrock's asks AWS who the key is. Both pass for an
      account that may not invoke models. Make one small call after you store a
      credential.
    - `openrouter`: store an inference key. A management key returns 400.
    - `fireworks`: the check is `GET https://api.fireworks.ai/v1/accounts`.
      `deepseek`: the check is `GET https://api.deepseek.com/models`.
    - `anthropic`: a Claude Code login token is accepted as `api_key`.
    - A key belongs to one project, and a new project starts with no provider key.
      A new key belongs to the calling API key's project, or to the project in
      `x-meadow-project` for a signed-in person. `project_id` may name that same
      project, and must when neither is there; anything else returns 400.
      `project_ids` is the older form of the same field, a list of one: send one
      of the two. A list of more than one returns 400. An id that does not exist,
      or a project hidden from you, returns 404.
    - After a Modal credential is replaced or deleted, the old token can stay in use
      for up to 5 minutes.

    Scope: `admin`.

    ```bash
    curl -sS -X PUT "$MEADOW_BASE_URL/v1/provider-keys/anthropic" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"credentials":{"api_key":"'"$ANTHROPIC_API_KEY"'"}}'
    ```

    Args:
        provider (ProviderSlug): The name of a vendor. Model providers and sandbox providers share
            one list.
            Model providers: `anthropic`, `openai`, `google`, `xai`, `azure`, `bedrock`,
            `vertex`, `openrouter`, `fireworks`, `deepseek`. Sandbox providers: `daytona`, `modal`,
            `e2b`, `blaxel`, `vercel`, `instabox`, `boat`, `primeintellect`.
        body (ProviderKeyWrite):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProviderKey]
     """

    kwargs = _get_kwargs(
        provider=provider,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    provider: ProviderSlug,
    *,
    client: AuthenticatedClient | Client,
    body: ProviderKeyWrite,
) -> Error | ProviderKey | None:
    """ Store or replace a vendor credential

     Stores the credential of the provider's first key in the project in context (the
    key at position 1), replacing the credential stored for it before. A provider with
    no key there gets one named `default`. A provider with several keys keeps the others: use
    `PUT /v1/provider-keys/{provider}/keys/{name}` to add or replace one by name. Meadow first makes one
    cheap read call to the vendor to check the
    credential. A credential the vendor rejects is not saved and the call returns
    400. If the vendor cannot be reached the call returns 502, and you can retry.

    `credentials` depends on the provider:

    | Provider | Fields |
    | --- | --- |
    | `anthropic`, `openai`, `google`, `xai`, `openrouter`, `fireworks`, `deepseek` | `api_key` |
    | `azure` | `api_key`, `endpoint`, `deployments`, and optionally `api_version` and
    `deployment_types` |
    | `bedrock` | `access_key_id`, `secret_access_key`, `region`, and optionally `session_token` and
    `inference_profile`; or `api_key`, `region`, and optionally `inference_profile` |
    | `vertex` | `service_account_json`, `project`, `region` |
    | `daytona` | `api_key`, and optionally `organization_id` |
    | `modal` | `token_id`, `token_secret`, and optionally `environment` |
    | `e2b` | `api_key` (an E2B project API key; the key selects the project) |
    | `blaxel` | `api_key`, `workspace` (a Blaxel API key and the name of the workspace it reaches) |
    | `vercel` | `token`, `team_id`, `project_id` (a Vercel access token with access to the team, and
    the project that holds the sandboxes) |
    | `instabox` | `api_key` (an InstaBox API key, `ibk_...`; the key selects the workspace) |
    | `boat` | `api_key` (a Boat API key, `boat_...`; the key acts as its account or organization) |
    | `primeintellect` | `api_key`, and optionally `team_id` (a Prime Intellect API key with the
    `sandbox` scope, and the team that holds and pays for the sandboxes) |

    Rules:

    - A field that is not in the table returns 400.
    - `azure`: `endpoint` is the bare `https` origin of your Azure OpenAI resource.
      `deployments` maps a Meadow model id to your deployment name and must not be
      empty. It decides which unpinned models route to Azure. A model id written
      `azure/<deployment>` is sent to that deployment as written. Leave
      `api_version` out to use Azure's v1 API, which takes no `api-version`. Send
      it to use the dated API. One credential holds one resource and one deployment
      per model. `deployment_types` maps a deployment name to Azure's deployment
      type code (`GlobalStandard`, `DataZoneStandard`, `Standard`,
      `GlobalProvisionedManaged`, `DataZoneProvisionedManaged`, `ProvisionedManaged`,
      `GlobalBatch`, `DataZoneBatch`, `DeveloperTier`). Calls are priced only on a
      `GlobalStandard` deployment; another type, or none, leaves the call with no cost.
    - `bedrock`: an IAM user access key, or a Bedrock API key in `api_key` (not
      both). `region` is a standard AWS region name such as `us-east-1`. Send
      `session_token` with temporary credentials from STS. With `api_key`, Meadow
      calls Bedrock's Anthropic Messages route (`/anthropic/v1/messages`) and does
      not check the key with AWS before storing it. `inference_profile` is
      `global` (the default), `us`, `eu` or `none`, and decides where AWS may
      process a call: see Bedrock under Models. `us` needs a `us-` region and `eu`
      an `eu-` region, or the call returns 400.
    - `vertex`: `service_account_json` is the service account key, as a JSON object
      or as a string holding it. `project` is the project whose Vertex AI serves the
      calls. `region` is `global`, the multi-regions `us` or `eu`, or one region
      such as `us-east5`. The `token_uri` inside the key is ignored. The service
      account needs `aiplatform.endpoints.predict` on `project` (the Vertex AI User
      role has it), or the call returns 400.
    - The check at store time does not prove that a model call will work. Azure's
      check lists models and Bedrock's asks AWS who the key is. Both pass for an
      account that may not invoke models. Make one small call after you store a
      credential.
    - `openrouter`: store an inference key. A management key returns 400.
    - `fireworks`: the check is `GET https://api.fireworks.ai/v1/accounts`.
      `deepseek`: the check is `GET https://api.deepseek.com/models`.
    - `anthropic`: a Claude Code login token is accepted as `api_key`.
    - A key belongs to one project, and a new project starts with no provider key.
      A new key belongs to the calling API key's project, or to the project in
      `x-meadow-project` for a signed-in person. `project_id` may name that same
      project, and must when neither is there; anything else returns 400.
      `project_ids` is the older form of the same field, a list of one: send one
      of the two. A list of more than one returns 400. An id that does not exist,
      or a project hidden from you, returns 404.
    - After a Modal credential is replaced or deleted, the old token can stay in use
      for up to 5 minutes.

    Scope: `admin`.

    ```bash
    curl -sS -X PUT "$MEADOW_BASE_URL/v1/provider-keys/anthropic" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"credentials":{"api_key":"'"$ANTHROPIC_API_KEY"'"}}'
    ```

    Args:
        provider (ProviderSlug): The name of a vendor. Model providers and sandbox providers share
            one list.
            Model providers: `anthropic`, `openai`, `google`, `xai`, `azure`, `bedrock`,
            `vertex`, `openrouter`, `fireworks`, `deepseek`. Sandbox providers: `daytona`, `modal`,
            `e2b`, `blaxel`, `vercel`, `instabox`, `boat`, `primeintellect`.
        body (ProviderKeyWrite):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProviderKey
     """

    return sync_detailed(
        provider=provider,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    provider: ProviderSlug,
    *,
    client: AuthenticatedClient | Client,
    body: ProviderKeyWrite,
) -> Response[Error | ProviderKey]:
    """ Store or replace a vendor credential

     Stores the credential of the provider's first key in the project in context (the
    key at position 1), replacing the credential stored for it before. A provider with
    no key there gets one named `default`. A provider with several keys keeps the others: use
    `PUT /v1/provider-keys/{provider}/keys/{name}` to add or replace one by name. Meadow first makes one
    cheap read call to the vendor to check the
    credential. A credential the vendor rejects is not saved and the call returns
    400. If the vendor cannot be reached the call returns 502, and you can retry.

    `credentials` depends on the provider:

    | Provider | Fields |
    | --- | --- |
    | `anthropic`, `openai`, `google`, `xai`, `openrouter`, `fireworks`, `deepseek` | `api_key` |
    | `azure` | `api_key`, `endpoint`, `deployments`, and optionally `api_version` and
    `deployment_types` |
    | `bedrock` | `access_key_id`, `secret_access_key`, `region`, and optionally `session_token` and
    `inference_profile`; or `api_key`, `region`, and optionally `inference_profile` |
    | `vertex` | `service_account_json`, `project`, `region` |
    | `daytona` | `api_key`, and optionally `organization_id` |
    | `modal` | `token_id`, `token_secret`, and optionally `environment` |
    | `e2b` | `api_key` (an E2B project API key; the key selects the project) |
    | `blaxel` | `api_key`, `workspace` (a Blaxel API key and the name of the workspace it reaches) |
    | `vercel` | `token`, `team_id`, `project_id` (a Vercel access token with access to the team, and
    the project that holds the sandboxes) |
    | `instabox` | `api_key` (an InstaBox API key, `ibk_...`; the key selects the workspace) |
    | `boat` | `api_key` (a Boat API key, `boat_...`; the key acts as its account or organization) |
    | `primeintellect` | `api_key`, and optionally `team_id` (a Prime Intellect API key with the
    `sandbox` scope, and the team that holds and pays for the sandboxes) |

    Rules:

    - A field that is not in the table returns 400.
    - `azure`: `endpoint` is the bare `https` origin of your Azure OpenAI resource.
      `deployments` maps a Meadow model id to your deployment name and must not be
      empty. It decides which unpinned models route to Azure. A model id written
      `azure/<deployment>` is sent to that deployment as written. Leave
      `api_version` out to use Azure's v1 API, which takes no `api-version`. Send
      it to use the dated API. One credential holds one resource and one deployment
      per model. `deployment_types` maps a deployment name to Azure's deployment
      type code (`GlobalStandard`, `DataZoneStandard`, `Standard`,
      `GlobalProvisionedManaged`, `DataZoneProvisionedManaged`, `ProvisionedManaged`,
      `GlobalBatch`, `DataZoneBatch`, `DeveloperTier`). Calls are priced only on a
      `GlobalStandard` deployment; another type, or none, leaves the call with no cost.
    - `bedrock`: an IAM user access key, or a Bedrock API key in `api_key` (not
      both). `region` is a standard AWS region name such as `us-east-1`. Send
      `session_token` with temporary credentials from STS. With `api_key`, Meadow
      calls Bedrock's Anthropic Messages route (`/anthropic/v1/messages`) and does
      not check the key with AWS before storing it. `inference_profile` is
      `global` (the default), `us`, `eu` or `none`, and decides where AWS may
      process a call: see Bedrock under Models. `us` needs a `us-` region and `eu`
      an `eu-` region, or the call returns 400.
    - `vertex`: `service_account_json` is the service account key, as a JSON object
      or as a string holding it. `project` is the project whose Vertex AI serves the
      calls. `region` is `global`, the multi-regions `us` or `eu`, or one region
      such as `us-east5`. The `token_uri` inside the key is ignored. The service
      account needs `aiplatform.endpoints.predict` on `project` (the Vertex AI User
      role has it), or the call returns 400.
    - The check at store time does not prove that a model call will work. Azure's
      check lists models and Bedrock's asks AWS who the key is. Both pass for an
      account that may not invoke models. Make one small call after you store a
      credential.
    - `openrouter`: store an inference key. A management key returns 400.
    - `fireworks`: the check is `GET https://api.fireworks.ai/v1/accounts`.
      `deepseek`: the check is `GET https://api.deepseek.com/models`.
    - `anthropic`: a Claude Code login token is accepted as `api_key`.
    - A key belongs to one project, and a new project starts with no provider key.
      A new key belongs to the calling API key's project, or to the project in
      `x-meadow-project` for a signed-in person. `project_id` may name that same
      project, and must when neither is there; anything else returns 400.
      `project_ids` is the older form of the same field, a list of one: send one
      of the two. A list of more than one returns 400. An id that does not exist,
      or a project hidden from you, returns 404.
    - After a Modal credential is replaced or deleted, the old token can stay in use
      for up to 5 minutes.

    Scope: `admin`.

    ```bash
    curl -sS -X PUT "$MEADOW_BASE_URL/v1/provider-keys/anthropic" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"credentials":{"api_key":"'"$ANTHROPIC_API_KEY"'"}}'
    ```

    Args:
        provider (ProviderSlug): The name of a vendor. Model providers and sandbox providers share
            one list.
            Model providers: `anthropic`, `openai`, `google`, `xai`, `azure`, `bedrock`,
            `vertex`, `openrouter`, `fireworks`, `deepseek`. Sandbox providers: `daytona`, `modal`,
            `e2b`, `blaxel`, `vercel`, `instabox`, `boat`, `primeintellect`.
        body (ProviderKeyWrite):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProviderKey]
     """

    kwargs = _get_kwargs(
        provider=provider,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    provider: ProviderSlug,
    *,
    client: AuthenticatedClient | Client,
    body: ProviderKeyWrite,
) -> Error | ProviderKey | None:
    """ Store or replace a vendor credential

     Stores the credential of the provider's first key in the project in context (the
    key at position 1), replacing the credential stored for it before. A provider with
    no key there gets one named `default`. A provider with several keys keeps the others: use
    `PUT /v1/provider-keys/{provider}/keys/{name}` to add or replace one by name. Meadow first makes one
    cheap read call to the vendor to check the
    credential. A credential the vendor rejects is not saved and the call returns
    400. If the vendor cannot be reached the call returns 502, and you can retry.

    `credentials` depends on the provider:

    | Provider | Fields |
    | --- | --- |
    | `anthropic`, `openai`, `google`, `xai`, `openrouter`, `fireworks`, `deepseek` | `api_key` |
    | `azure` | `api_key`, `endpoint`, `deployments`, and optionally `api_version` and
    `deployment_types` |
    | `bedrock` | `access_key_id`, `secret_access_key`, `region`, and optionally `session_token` and
    `inference_profile`; or `api_key`, `region`, and optionally `inference_profile` |
    | `vertex` | `service_account_json`, `project`, `region` |
    | `daytona` | `api_key`, and optionally `organization_id` |
    | `modal` | `token_id`, `token_secret`, and optionally `environment` |
    | `e2b` | `api_key` (an E2B project API key; the key selects the project) |
    | `blaxel` | `api_key`, `workspace` (a Blaxel API key and the name of the workspace it reaches) |
    | `vercel` | `token`, `team_id`, `project_id` (a Vercel access token with access to the team, and
    the project that holds the sandboxes) |
    | `instabox` | `api_key` (an InstaBox API key, `ibk_...`; the key selects the workspace) |
    | `boat` | `api_key` (a Boat API key, `boat_...`; the key acts as its account or organization) |
    | `primeintellect` | `api_key`, and optionally `team_id` (a Prime Intellect API key with the
    `sandbox` scope, and the team that holds and pays for the sandboxes) |

    Rules:

    - A field that is not in the table returns 400.
    - `azure`: `endpoint` is the bare `https` origin of your Azure OpenAI resource.
      `deployments` maps a Meadow model id to your deployment name and must not be
      empty. It decides which unpinned models route to Azure. A model id written
      `azure/<deployment>` is sent to that deployment as written. Leave
      `api_version` out to use Azure's v1 API, which takes no `api-version`. Send
      it to use the dated API. One credential holds one resource and one deployment
      per model. `deployment_types` maps a deployment name to Azure's deployment
      type code (`GlobalStandard`, `DataZoneStandard`, `Standard`,
      `GlobalProvisionedManaged`, `DataZoneProvisionedManaged`, `ProvisionedManaged`,
      `GlobalBatch`, `DataZoneBatch`, `DeveloperTier`). Calls are priced only on a
      `GlobalStandard` deployment; another type, or none, leaves the call with no cost.
    - `bedrock`: an IAM user access key, or a Bedrock API key in `api_key` (not
      both). `region` is a standard AWS region name such as `us-east-1`. Send
      `session_token` with temporary credentials from STS. With `api_key`, Meadow
      calls Bedrock's Anthropic Messages route (`/anthropic/v1/messages`) and does
      not check the key with AWS before storing it. `inference_profile` is
      `global` (the default), `us`, `eu` or `none`, and decides where AWS may
      process a call: see Bedrock under Models. `us` needs a `us-` region and `eu`
      an `eu-` region, or the call returns 400.
    - `vertex`: `service_account_json` is the service account key, as a JSON object
      or as a string holding it. `project` is the project whose Vertex AI serves the
      calls. `region` is `global`, the multi-regions `us` or `eu`, or one region
      such as `us-east5`. The `token_uri` inside the key is ignored. The service
      account needs `aiplatform.endpoints.predict` on `project` (the Vertex AI User
      role has it), or the call returns 400.
    - The check at store time does not prove that a model call will work. Azure's
      check lists models and Bedrock's asks AWS who the key is. Both pass for an
      account that may not invoke models. Make one small call after you store a
      credential.
    - `openrouter`: store an inference key. A management key returns 400.
    - `fireworks`: the check is `GET https://api.fireworks.ai/v1/accounts`.
      `deepseek`: the check is `GET https://api.deepseek.com/models`.
    - `anthropic`: a Claude Code login token is accepted as `api_key`.
    - A key belongs to one project, and a new project starts with no provider key.
      A new key belongs to the calling API key's project, or to the project in
      `x-meadow-project` for a signed-in person. `project_id` may name that same
      project, and must when neither is there; anything else returns 400.
      `project_ids` is the older form of the same field, a list of one: send one
      of the two. A list of more than one returns 400. An id that does not exist,
      or a project hidden from you, returns 404.
    - After a Modal credential is replaced or deleted, the old token can stay in use
      for up to 5 minutes.

    Scope: `admin`.

    ```bash
    curl -sS -X PUT "$MEADOW_BASE_URL/v1/provider-keys/anthropic" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"credentials":{"api_key":"'"$ANTHROPIC_API_KEY"'"}}'
    ```

    Args:
        provider (ProviderSlug): The name of a vendor. Model providers and sandbox providers share
            one list.
            Model providers: `anthropic`, `openai`, `google`, `xai`, `azure`, `bedrock`,
            `vertex`, `openrouter`, `fireworks`, `deepseek`. Sandbox providers: `daytona`, `modal`,
            `e2b`, `blaxel`, `vercel`, `instabox`, `boat`, `primeintellect`.
        body (ProviderKeyWrite):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProviderKey
     """

    return (
        await asyncio_detailed(
            provider=provider,
            client=client,
            body=body,
        )
    ).parsed
