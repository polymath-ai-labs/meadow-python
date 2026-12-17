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
    """ Store or replace a provider credential

     Stores the credential of the provider's first key in the project in context (the
    key at position 1), replacing the credential stored for it before. A provider with
    no key there gets one named `default`. A provider with several keys keeps the others: use
    `PUT /v1/provider-keys/{provider}/keys/{name}` to add or replace one by name. Meadow first makes one
    cheap read call to the provider to check the
    credential. A credential the provider rejects is not saved and the call returns
    400. If the provider cannot be reached the call returns 502, and you can retry.

    `credentials` depends on the provider:

    | Provider | Fields |
    | --- | --- |
    | `google`, `deepseek`, `fal`, `luma`, `runanywhere`, `isoquant`, `openlake`, `meshapi`, `arcee`,
    `experientiallabs`, `dotwave`, `morse`, `tinfoil`, `replicate`, `morph` | `api_key` |
    | `openai` | `api_key`, and optionally `organization`, `project` and `region` (`us` or `eu`) |
    | `anthropic` | `api_key`, and optionally `workspace_id` |
    | `xai` | `api_key`, and optionally `region` (`us`), or `client_cert_pem` and `client_key_pem` |
    | `fireworks` | `api_key`, and optionally `region` (`us`) and `account_id` |
    | `custom` | `base_url` (public HTTPS origin plus `/v1`), `models` (array of aliases), and either
    `auth: api_key` with `api_key` or `auth: xai_relay_token` with `kid`, `signing_key` (32 bytes,
    base64 encoded) and optional `operations` |
    | `modalmodelapis` | `api_key` (Proxy Token `wk-<id>.ws-<secret>`), and optionally `region` (`us` or
    `eu`) |
    | `wafer` | `api_key`, and optionally `region` (`us`) |
    | `mistral` | `api_key`, and optionally `region` (`us` or `eu`) |
    | `openrouter` | `api_key`, and optionally `region` (`us` or `eu`) |
    | `munito` | `api_key`, and optionally `region` (`eu` or `us`); one Munito API key (`munitoai_...`)
    covers both model inference and machines |
    | `truefoundry` | `api_key`, and optionally `base_url` (for a self-hosted TrueFoundry AI Gateway) |
    | `azure` | `api_key`, `endpoint`, `deployments`, and optionally `api_version` and
    `deployment_types` |
    | `bedrock` | `access_key_id`, `secret_access_key`, `region`, and optionally `session_token` and
    `inference_profile`; or `api_key`, `region`, and optionally `inference_profile` |
    | `vertex` | `service_account_json`, `project`, `region`; or `auth` and the fields its mode takes;
    and optionally `tuned_endpoints` |
    | `daytona` | `api_key`, and optionally `organization_id` |
    | `modal` | `token_id`, `token_secret`, and optionally `environment` |
    | `e2b` | `api_key` (an E2B project API key; the key selects the project) |
    | `blaxel` | `api_key`, `workspace` (a Blaxel API key and the name of the workspace it reaches) |
    | `vercel` | `token`, `team_id`, `project_id` (a Vercel access token with access to the team, and
    the project that holds the machines) |
    | `instabox` | `api_key` (an InstaBox API key, `ibk_...`; the key selects the workspace) |
    | `boat` | `api_key`, and optionally `org` (a Boat API key, `boat_...`; the key acts as its account
    or organization. `org` pins the organization wallet Boat bills for every call with the key, by id
    `team_...`, name or `personal`; a create cannot change it. Setting `org` needs the `sandbox-native-
    extras-v2` feature, or the call returns 403 `feature_disabled`) |
    | `primeintellect` | `api_key`, and optionally `team_id` (a Prime Intellect API key with the
    `machine` scope, and the team that holds and pays for the machines) |
    | `blacksmith` | `api_key` (a Blacksmith organization API key for the Blacksmith Machines API) |
    | `hyperbrowser` | `api_key` (a Hyperbrowser API key sent in `x-api-key`; the key selects the team)
    |
    | `boxesdev` | `api_key` (reserved for a future Boxes.dev public REST API key; verification returns
    400 and machine routes exclude `boxesdev` as unsupported until Boxes.dev publishes a public REST
    API) |
    | `sail` | `api_key`, and optionally `app` (a Sail API key for inference and Sailboxes, and the Sail
    app name for machines, defaulting to `meadow-sandboxes`) |
    | `openrelay` | `api_key` (an OpenRelay API key, `or_...`; one key serves both inference and
    machines) |
    | `agent37` | `api_key` (an Agent 37 workspace API key, `sk_live_...`, used on both the control
    plane and the machine direct plane) |
    | `kernel` | `api_key` (a Kernel API key from https://dashboard.onkernel.com) |
    | `offstage` | `api_key` (an Offstage team API key, `sk_offstage_...`; the key selects the team) |
    | `starsling` | `api_key`, and optionally `org` (a StarSling bearer token or API key, and an
    optional GitHub organization login that pins org-scoped control-plane calls) |
    | `digitalocean` | `api_key`, `team_uuid`, and optionally `vpc_uuid`, `firewall_id`, `region`,
    `connection_id` (a scoped DigitalOcean team personal access token verified against `GET /v2/account`
    and bound to `account.team.uuid`, with optional isolated VPC, deny-inbound firewall, region, and
    connection scope pins) |
    | `boxd` | `api_key` (a boxd API key, `bxd_...`, fenced to one boxd organization) |
    | `byoc` | Not stored via `/v1/provider-keys/byoc` (returns 400 `parameter_invalid`). Enroll
    customer-owned machines with Ed25519 pairing via `POST /v1/byoc/pairings` or `meadow node join`. |
    | `aws` | `role_arn`, `external_id`, `region`, `subnet_id`, `security_group_id`, and optionally
    `ami_id`, `key_name`, `connection_id`, `broker_access_key_id`, `broker_secret_access_key`,
    `broker_session_token` (scoped customer IAM role assumed via STS `AssumeRole` with `ExternalId`,
    verified via `GetCallerIdentity`, and bound to the customer's AWS account, region, private subnet,
    and deny-inbound security group; separate from `bedrock`) |
    | `gcp` | `project_id`, `subnetwork`, `zone` (or `region`), plus one auth mode (`wif_audience` +
    `service_account_email` with optional `sts_token_url` / `subject_token`, or `service_account_json`,
    or short-lived `access_token`), and optionally `project_number`, `source_image`, `network_tag`,
    `connection_id`, `allow_public_ip` (scoped Compute Engine provisioning credentials verified via
    subnetwork read; separate from `vertex`) |
    | `runpod` | `api_key` (a RunPod API key scoped to `pods:read` and `pods:write`, verified via `GET
    https://api.runpod.io/v2/pods?limit=1`; launches Secure Cloud Pods only. New Runpod machines are
    suspended; the key still reads and deletes existing ones) |
    | `lambda` | `api_key`, `workspace_id`, `ssh_key_name` (an existing public key in that Lambda Cloud
    workspace) |
    | `beam` | `token` (a Beam API token from https://platform.beam.cloud/settings/api-keys; the token
    selects the workspace) |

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
    - `custom`: restricted preview. With `api_key`, Meadow checks `GET <base_url>/models`
      using the bearer key. With `xai_relay_token`, Meadow checks the key format locally
      and calls `GET /health` at the approved relay origin without credentials. A successful
      health check proves only that the relay is reachable. It leaves `verified_at` unset.
      Each signing key belongs to one project. Relay operations depend on the alias.
      See `CustomEndpointCredentials` for the two exclusive shapes.
    - `openrouter`: store an inference key. A management key returns 400.
    - `fireworks`: the check is `GET https://api.fireworks.ai/v1/accounts`.
      `deepseek`: the check is `GET https://api.deepseek.com/models`.
      `modalmodelapis`: the check is `GET /v1/models` with Bearer authentication on
      `https://inference.us-west.modal.direct` (default) or `https://inference.eu-west.modal.direct`
    (region `eu`).
      `wafer`: the check is `GET https://pass.wafer.ai/v1/models` (or
    `https://us.pass.wafer.ai/v1/models` when `region` is `us`).
      `fal`: the check is `GET https://api.fal.ai/v1/models/pricing?endpoint_id=fal-ai/flux/schnell`
    with `Authorization: Key <api_key>`.
      `mistral`: the check is `GET https://api.mistral.ai/v1/models` (or the regional host when `region`
    is set).
      `munito`: the check is `GET https://api.munito.ai/inference/v1/models` (or the pinned `eu`/`us`
    regional host).
      `luma`: the check is `GET https://agents.lumalabs.ai/v1/credits` (falling back to `GET
    https://api.lumalabs.ai/dream-machine/v1/credits` for Dream Machine keys).

      `runanywhere`: the check is `GET https://inference.runanywhere.ai/v1/cli/usage/requests`
      with a one-minute window and `limit=1`.

      `isoquant`: the check is `GET https://api.isoquant.ai/v1/models`.

      `openlake`: the check is `GET https://api.theopenlake.com/v1/models`.

      `meshapi`: store a router service key (`rsk_...`); an admin key (`mak_...`) returns 400. The check
    is `GET https://api.meshapi.ai/v1/models`.

      `arcee`: the check is `GET https://api.arcee.ai/api/v1/models`.

      `truefoundry`: the check is `GET https://gateway.truefoundry.ai/models`, or `GET
    <base_url>/models` when `base_url` is set. `base_url` must be an `https` URL on a public host with
    no userinfo, query or fragment.

      `experientiallabs`: the check is `GET https://api.experientiallabs.ai/v1/models`.

      `dotwave`: the check is `GET https://api.dotwave.ai/v1/models`.

      `morse`: the check is `GET https://inference.trymorse.ai/v1/key`. A `sealed_only` key returns 400.

      `tinfoil`: the check reads `GET https://inference.tinfoil.sh/v1/models` and authenticates the key
    with a zero-cost `POST https://inference.tinfoil.sh/v1/chat/completions` probe. Tinfoil admin keys
    (`admin_...`) return 400.

      `replicate`: the check is `GET https://api.replicate.com/v1/account`.

      `morph`: the check is `GET https://api.morphllm.com/v1/models`.
      `sail`: the check is `GET https://api.sailresearch.com/v1/models`.

      `openrelay`: the check is `GET https://inference.openrelay.inc/v1/models`.
    - `anthropic`: a Claude Code login token is accepted as `api_key`.
    - `organization`, `project`, `workspace_id` and `region` pin a model call to
      one place at the provider, and only an admin sets them. Meadow sends
      `organization` as `OpenAI-Organization`, `project` as `OpenAI-Project`, and
      `workspace_id` as `anthropic-workspace-id` on every call the key serves,
      and checks them with the provider when the key is stored. A caller can
      never send or replace those headers, also on a key that sets none: with
      the `model-headers-and-regions` flag on, a call that sends one returns 400.
      `region` sends every call to the provider's regional host (OpenAI
      `us.api.openai.com` or `eu.api.openai.com`, xAI `us.api.x.ai`,
      Fireworks `us.api.fireworks.ai`, OpenRouter `us.openrouter.ai` or
      `eu.openrouter.ai`, Wafer `us.pass.wafer.ai`, Mistral `api.us.mistral.ai`
      or `api.eu.mistral.ai`). Calls to OpenAI, xAI, Fireworks, OpenRouter and
      Mistral regional hosts are held and charged at 1.1 times the global
      price; Wafer's US host uses the same list price with no 1.1x surcharge.
      Modal Model APIs uses the price of the base model, including EU variants,
      with no regional surcharge.
      A value outside the list, or an identifier that is not 1 to
      128 of `A-Z`, `a-z`, `0-9`, `_`, `.` and `-`, returns 400. The four fields
      return 403 `feature_disabled` while the `model-headers-and-regions` flag is
      off. A key stored with them keeps them when the flag is off.
    - The enterprise fields need the `model-enterprise-auth-pt` flag, and
      return 403 `feature_disabled` while it is off. A key stored with them
      keeps them when the flag is off. `vertex` `auth` is `service_account`
      (the default), `access_token` (`access_token`, `project`, `region`: a
      short-lived Google OAuth token, sent as stored and never refreshed),
      `workload_identity` (`workload_identity_provider`, optionally
      `service_account_email`, `project`, `region`: Meadow exchanges its own
      Google identity token, minted with the audience
      `urn:meadow:account:<account_id>:project:<project_id>`, at Google STS
      for your pool provider, then impersonates the service account. The
      pool provider must allow that audience only. The key serves exactly
      one project, and the write returns 400 when the pool refuses that
      audience or also accepts another account or project), or `express_api_key` (`api_key` only: Vertex
    AI
      express mode, Gemini `generateContent` calls only). A mode refuses the
      fields of the others. `tuned_endpoints` maps a numeric Vertex endpoint
      id to the publisher model it was tuned from, such as
      `gemini-2.5-flash`. A call to `vertex/endpoints/<id>` reaches only a
      listed endpoint, in the Gemini format, and is priced as the base model:
      at 1.5 times its global price outside the `global` region, an estimate
      until a live bill confirms it. `xai` `client_cert_pem` and
      `client_key_pem` are a PEM certificate chain and the PEM private key
      of its first certificate, set together and checked as a pair. A key
      with them calls `https://mtls.api.x.ai` and takes no `region`. They are
      encrypted with the rest of the credential, never returned, and gone
      when the credential is replaced without them. `fireworks`
      `account_id` names the Fireworks account the key belongs to, and turns
      on the daily cost comparison with Fireworks' `usageCosts:query`.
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
        provider (ProviderSlug): The name of a provider. Model providers and machine providers
            share one list.
            Model providers: `anthropic`, `openai`, `google`, `xai`, `azure`, `bedrock`,
            `vertex`, `openrouter`, `fireworks`, `deepseek`, `wafer`, `modalmodelapis`, `custom`,
            `fal`, `mistral`, `munito`, `luma`, `runanywhere`, `isoquant`, `openlake`, `meshapi`,
            `arcee`, `truefoundry`, `experientiallabs`, `dotwave`, `morse`, `tinfoil`, `replicate`,
            `morph`, `sail`, `openrelay`. Machine providers: `daytona`, `modal`, `e2b`, `blaxel`,
            `vercel`, `instabox`, `boat`, `primeintellect`, `munito`, `blacksmith`, `hyperbrowser`,
            `boxesdev`, `sail`, `openrelay`, `agent37`, `kernel`, `offstage`, `starsling`,
            `digitalocean`, `boxd`, `byoc`, `aws`, `gcp`, `runpod`, `lambda`, `beam`.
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
    """ Store or replace a provider credential

     Stores the credential of the provider's first key in the project in context (the
    key at position 1), replacing the credential stored for it before. A provider with
    no key there gets one named `default`. A provider with several keys keeps the others: use
    `PUT /v1/provider-keys/{provider}/keys/{name}` to add or replace one by name. Meadow first makes one
    cheap read call to the provider to check the
    credential. A credential the provider rejects is not saved and the call returns
    400. If the provider cannot be reached the call returns 502, and you can retry.

    `credentials` depends on the provider:

    | Provider | Fields |
    | --- | --- |
    | `google`, `deepseek`, `fal`, `luma`, `runanywhere`, `isoquant`, `openlake`, `meshapi`, `arcee`,
    `experientiallabs`, `dotwave`, `morse`, `tinfoil`, `replicate`, `morph` | `api_key` |
    | `openai` | `api_key`, and optionally `organization`, `project` and `region` (`us` or `eu`) |
    | `anthropic` | `api_key`, and optionally `workspace_id` |
    | `xai` | `api_key`, and optionally `region` (`us`), or `client_cert_pem` and `client_key_pem` |
    | `fireworks` | `api_key`, and optionally `region` (`us`) and `account_id` |
    | `custom` | `base_url` (public HTTPS origin plus `/v1`), `models` (array of aliases), and either
    `auth: api_key` with `api_key` or `auth: xai_relay_token` with `kid`, `signing_key` (32 bytes,
    base64 encoded) and optional `operations` |
    | `modalmodelapis` | `api_key` (Proxy Token `wk-<id>.ws-<secret>`), and optionally `region` (`us` or
    `eu`) |
    | `wafer` | `api_key`, and optionally `region` (`us`) |
    | `mistral` | `api_key`, and optionally `region` (`us` or `eu`) |
    | `openrouter` | `api_key`, and optionally `region` (`us` or `eu`) |
    | `munito` | `api_key`, and optionally `region` (`eu` or `us`); one Munito API key (`munitoai_...`)
    covers both model inference and machines |
    | `truefoundry` | `api_key`, and optionally `base_url` (for a self-hosted TrueFoundry AI Gateway) |
    | `azure` | `api_key`, `endpoint`, `deployments`, and optionally `api_version` and
    `deployment_types` |
    | `bedrock` | `access_key_id`, `secret_access_key`, `region`, and optionally `session_token` and
    `inference_profile`; or `api_key`, `region`, and optionally `inference_profile` |
    | `vertex` | `service_account_json`, `project`, `region`; or `auth` and the fields its mode takes;
    and optionally `tuned_endpoints` |
    | `daytona` | `api_key`, and optionally `organization_id` |
    | `modal` | `token_id`, `token_secret`, and optionally `environment` |
    | `e2b` | `api_key` (an E2B project API key; the key selects the project) |
    | `blaxel` | `api_key`, `workspace` (a Blaxel API key and the name of the workspace it reaches) |
    | `vercel` | `token`, `team_id`, `project_id` (a Vercel access token with access to the team, and
    the project that holds the machines) |
    | `instabox` | `api_key` (an InstaBox API key, `ibk_...`; the key selects the workspace) |
    | `boat` | `api_key`, and optionally `org` (a Boat API key, `boat_...`; the key acts as its account
    or organization. `org` pins the organization wallet Boat bills for every call with the key, by id
    `team_...`, name or `personal`; a create cannot change it. Setting `org` needs the `sandbox-native-
    extras-v2` feature, or the call returns 403 `feature_disabled`) |
    | `primeintellect` | `api_key`, and optionally `team_id` (a Prime Intellect API key with the
    `machine` scope, and the team that holds and pays for the machines) |
    | `blacksmith` | `api_key` (a Blacksmith organization API key for the Blacksmith Machines API) |
    | `hyperbrowser` | `api_key` (a Hyperbrowser API key sent in `x-api-key`; the key selects the team)
    |
    | `boxesdev` | `api_key` (reserved for a future Boxes.dev public REST API key; verification returns
    400 and machine routes exclude `boxesdev` as unsupported until Boxes.dev publishes a public REST
    API) |
    | `sail` | `api_key`, and optionally `app` (a Sail API key for inference and Sailboxes, and the Sail
    app name for machines, defaulting to `meadow-sandboxes`) |
    | `openrelay` | `api_key` (an OpenRelay API key, `or_...`; one key serves both inference and
    machines) |
    | `agent37` | `api_key` (an Agent 37 workspace API key, `sk_live_...`, used on both the control
    plane and the machine direct plane) |
    | `kernel` | `api_key` (a Kernel API key from https://dashboard.onkernel.com) |
    | `offstage` | `api_key` (an Offstage team API key, `sk_offstage_...`; the key selects the team) |
    | `starsling` | `api_key`, and optionally `org` (a StarSling bearer token or API key, and an
    optional GitHub organization login that pins org-scoped control-plane calls) |
    | `digitalocean` | `api_key`, `team_uuid`, and optionally `vpc_uuid`, `firewall_id`, `region`,
    `connection_id` (a scoped DigitalOcean team personal access token verified against `GET /v2/account`
    and bound to `account.team.uuid`, with optional isolated VPC, deny-inbound firewall, region, and
    connection scope pins) |
    | `boxd` | `api_key` (a boxd API key, `bxd_...`, fenced to one boxd organization) |
    | `byoc` | Not stored via `/v1/provider-keys/byoc` (returns 400 `parameter_invalid`). Enroll
    customer-owned machines with Ed25519 pairing via `POST /v1/byoc/pairings` or `meadow node join`. |
    | `aws` | `role_arn`, `external_id`, `region`, `subnet_id`, `security_group_id`, and optionally
    `ami_id`, `key_name`, `connection_id`, `broker_access_key_id`, `broker_secret_access_key`,
    `broker_session_token` (scoped customer IAM role assumed via STS `AssumeRole` with `ExternalId`,
    verified via `GetCallerIdentity`, and bound to the customer's AWS account, region, private subnet,
    and deny-inbound security group; separate from `bedrock`) |
    | `gcp` | `project_id`, `subnetwork`, `zone` (or `region`), plus one auth mode (`wif_audience` +
    `service_account_email` with optional `sts_token_url` / `subject_token`, or `service_account_json`,
    or short-lived `access_token`), and optionally `project_number`, `source_image`, `network_tag`,
    `connection_id`, `allow_public_ip` (scoped Compute Engine provisioning credentials verified via
    subnetwork read; separate from `vertex`) |
    | `runpod` | `api_key` (a RunPod API key scoped to `pods:read` and `pods:write`, verified via `GET
    https://api.runpod.io/v2/pods?limit=1`; launches Secure Cloud Pods only. New Runpod machines are
    suspended; the key still reads and deletes existing ones) |
    | `lambda` | `api_key`, `workspace_id`, `ssh_key_name` (an existing public key in that Lambda Cloud
    workspace) |
    | `beam` | `token` (a Beam API token from https://platform.beam.cloud/settings/api-keys; the token
    selects the workspace) |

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
    - `custom`: restricted preview. With `api_key`, Meadow checks `GET <base_url>/models`
      using the bearer key. With `xai_relay_token`, Meadow checks the key format locally
      and calls `GET /health` at the approved relay origin without credentials. A successful
      health check proves only that the relay is reachable. It leaves `verified_at` unset.
      Each signing key belongs to one project. Relay operations depend on the alias.
      See `CustomEndpointCredentials` for the two exclusive shapes.
    - `openrouter`: store an inference key. A management key returns 400.
    - `fireworks`: the check is `GET https://api.fireworks.ai/v1/accounts`.
      `deepseek`: the check is `GET https://api.deepseek.com/models`.
      `modalmodelapis`: the check is `GET /v1/models` with Bearer authentication on
      `https://inference.us-west.modal.direct` (default) or `https://inference.eu-west.modal.direct`
    (region `eu`).
      `wafer`: the check is `GET https://pass.wafer.ai/v1/models` (or
    `https://us.pass.wafer.ai/v1/models` when `region` is `us`).
      `fal`: the check is `GET https://api.fal.ai/v1/models/pricing?endpoint_id=fal-ai/flux/schnell`
    with `Authorization: Key <api_key>`.
      `mistral`: the check is `GET https://api.mistral.ai/v1/models` (or the regional host when `region`
    is set).
      `munito`: the check is `GET https://api.munito.ai/inference/v1/models` (or the pinned `eu`/`us`
    regional host).
      `luma`: the check is `GET https://agents.lumalabs.ai/v1/credits` (falling back to `GET
    https://api.lumalabs.ai/dream-machine/v1/credits` for Dream Machine keys).

      `runanywhere`: the check is `GET https://inference.runanywhere.ai/v1/cli/usage/requests`
      with a one-minute window and `limit=1`.

      `isoquant`: the check is `GET https://api.isoquant.ai/v1/models`.

      `openlake`: the check is `GET https://api.theopenlake.com/v1/models`.

      `meshapi`: store a router service key (`rsk_...`); an admin key (`mak_...`) returns 400. The check
    is `GET https://api.meshapi.ai/v1/models`.

      `arcee`: the check is `GET https://api.arcee.ai/api/v1/models`.

      `truefoundry`: the check is `GET https://gateway.truefoundry.ai/models`, or `GET
    <base_url>/models` when `base_url` is set. `base_url` must be an `https` URL on a public host with
    no userinfo, query or fragment.

      `experientiallabs`: the check is `GET https://api.experientiallabs.ai/v1/models`.

      `dotwave`: the check is `GET https://api.dotwave.ai/v1/models`.

      `morse`: the check is `GET https://inference.trymorse.ai/v1/key`. A `sealed_only` key returns 400.

      `tinfoil`: the check reads `GET https://inference.tinfoil.sh/v1/models` and authenticates the key
    with a zero-cost `POST https://inference.tinfoil.sh/v1/chat/completions` probe. Tinfoil admin keys
    (`admin_...`) return 400.

      `replicate`: the check is `GET https://api.replicate.com/v1/account`.

      `morph`: the check is `GET https://api.morphllm.com/v1/models`.
      `sail`: the check is `GET https://api.sailresearch.com/v1/models`.

      `openrelay`: the check is `GET https://inference.openrelay.inc/v1/models`.
    - `anthropic`: a Claude Code login token is accepted as `api_key`.
    - `organization`, `project`, `workspace_id` and `region` pin a model call to
      one place at the provider, and only an admin sets them. Meadow sends
      `organization` as `OpenAI-Organization`, `project` as `OpenAI-Project`, and
      `workspace_id` as `anthropic-workspace-id` on every call the key serves,
      and checks them with the provider when the key is stored. A caller can
      never send or replace those headers, also on a key that sets none: with
      the `model-headers-and-regions` flag on, a call that sends one returns 400.
      `region` sends every call to the provider's regional host (OpenAI
      `us.api.openai.com` or `eu.api.openai.com`, xAI `us.api.x.ai`,
      Fireworks `us.api.fireworks.ai`, OpenRouter `us.openrouter.ai` or
      `eu.openrouter.ai`, Wafer `us.pass.wafer.ai`, Mistral `api.us.mistral.ai`
      or `api.eu.mistral.ai`). Calls to OpenAI, xAI, Fireworks, OpenRouter and
      Mistral regional hosts are held and charged at 1.1 times the global
      price; Wafer's US host uses the same list price with no 1.1x surcharge.
      Modal Model APIs uses the price of the base model, including EU variants,
      with no regional surcharge.
      A value outside the list, or an identifier that is not 1 to
      128 of `A-Z`, `a-z`, `0-9`, `_`, `.` and `-`, returns 400. The four fields
      return 403 `feature_disabled` while the `model-headers-and-regions` flag is
      off. A key stored with them keeps them when the flag is off.
    - The enterprise fields need the `model-enterprise-auth-pt` flag, and
      return 403 `feature_disabled` while it is off. A key stored with them
      keeps them when the flag is off. `vertex` `auth` is `service_account`
      (the default), `access_token` (`access_token`, `project`, `region`: a
      short-lived Google OAuth token, sent as stored and never refreshed),
      `workload_identity` (`workload_identity_provider`, optionally
      `service_account_email`, `project`, `region`: Meadow exchanges its own
      Google identity token, minted with the audience
      `urn:meadow:account:<account_id>:project:<project_id>`, at Google STS
      for your pool provider, then impersonates the service account. The
      pool provider must allow that audience only. The key serves exactly
      one project, and the write returns 400 when the pool refuses that
      audience or also accepts another account or project), or `express_api_key` (`api_key` only: Vertex
    AI
      express mode, Gemini `generateContent` calls only). A mode refuses the
      fields of the others. `tuned_endpoints` maps a numeric Vertex endpoint
      id to the publisher model it was tuned from, such as
      `gemini-2.5-flash`. A call to `vertex/endpoints/<id>` reaches only a
      listed endpoint, in the Gemini format, and is priced as the base model:
      at 1.5 times its global price outside the `global` region, an estimate
      until a live bill confirms it. `xai` `client_cert_pem` and
      `client_key_pem` are a PEM certificate chain and the PEM private key
      of its first certificate, set together and checked as a pair. A key
      with them calls `https://mtls.api.x.ai` and takes no `region`. They are
      encrypted with the rest of the credential, never returned, and gone
      when the credential is replaced without them. `fireworks`
      `account_id` names the Fireworks account the key belongs to, and turns
      on the daily cost comparison with Fireworks' `usageCosts:query`.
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
        provider (ProviderSlug): The name of a provider. Model providers and machine providers
            share one list.
            Model providers: `anthropic`, `openai`, `google`, `xai`, `azure`, `bedrock`,
            `vertex`, `openrouter`, `fireworks`, `deepseek`, `wafer`, `modalmodelapis`, `custom`,
            `fal`, `mistral`, `munito`, `luma`, `runanywhere`, `isoquant`, `openlake`, `meshapi`,
            `arcee`, `truefoundry`, `experientiallabs`, `dotwave`, `morse`, `tinfoil`, `replicate`,
            `morph`, `sail`, `openrelay`. Machine providers: `daytona`, `modal`, `e2b`, `blaxel`,
            `vercel`, `instabox`, `boat`, `primeintellect`, `munito`, `blacksmith`, `hyperbrowser`,
            `boxesdev`, `sail`, `openrelay`, `agent37`, `kernel`, `offstage`, `starsling`,
            `digitalocean`, `boxd`, `byoc`, `aws`, `gcp`, `runpod`, `lambda`, `beam`.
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
    """ Store or replace a provider credential

     Stores the credential of the provider's first key in the project in context (the
    key at position 1), replacing the credential stored for it before. A provider with
    no key there gets one named `default`. A provider with several keys keeps the others: use
    `PUT /v1/provider-keys/{provider}/keys/{name}` to add or replace one by name. Meadow first makes one
    cheap read call to the provider to check the
    credential. A credential the provider rejects is not saved and the call returns
    400. If the provider cannot be reached the call returns 502, and you can retry.

    `credentials` depends on the provider:

    | Provider | Fields |
    | --- | --- |
    | `google`, `deepseek`, `fal`, `luma`, `runanywhere`, `isoquant`, `openlake`, `meshapi`, `arcee`,
    `experientiallabs`, `dotwave`, `morse`, `tinfoil`, `replicate`, `morph` | `api_key` |
    | `openai` | `api_key`, and optionally `organization`, `project` and `region` (`us` or `eu`) |
    | `anthropic` | `api_key`, and optionally `workspace_id` |
    | `xai` | `api_key`, and optionally `region` (`us`), or `client_cert_pem` and `client_key_pem` |
    | `fireworks` | `api_key`, and optionally `region` (`us`) and `account_id` |
    | `custom` | `base_url` (public HTTPS origin plus `/v1`), `models` (array of aliases), and either
    `auth: api_key` with `api_key` or `auth: xai_relay_token` with `kid`, `signing_key` (32 bytes,
    base64 encoded) and optional `operations` |
    | `modalmodelapis` | `api_key` (Proxy Token `wk-<id>.ws-<secret>`), and optionally `region` (`us` or
    `eu`) |
    | `wafer` | `api_key`, and optionally `region` (`us`) |
    | `mistral` | `api_key`, and optionally `region` (`us` or `eu`) |
    | `openrouter` | `api_key`, and optionally `region` (`us` or `eu`) |
    | `munito` | `api_key`, and optionally `region` (`eu` or `us`); one Munito API key (`munitoai_...`)
    covers both model inference and machines |
    | `truefoundry` | `api_key`, and optionally `base_url` (for a self-hosted TrueFoundry AI Gateway) |
    | `azure` | `api_key`, `endpoint`, `deployments`, and optionally `api_version` and
    `deployment_types` |
    | `bedrock` | `access_key_id`, `secret_access_key`, `region`, and optionally `session_token` and
    `inference_profile`; or `api_key`, `region`, and optionally `inference_profile` |
    | `vertex` | `service_account_json`, `project`, `region`; or `auth` and the fields its mode takes;
    and optionally `tuned_endpoints` |
    | `daytona` | `api_key`, and optionally `organization_id` |
    | `modal` | `token_id`, `token_secret`, and optionally `environment` |
    | `e2b` | `api_key` (an E2B project API key; the key selects the project) |
    | `blaxel` | `api_key`, `workspace` (a Blaxel API key and the name of the workspace it reaches) |
    | `vercel` | `token`, `team_id`, `project_id` (a Vercel access token with access to the team, and
    the project that holds the machines) |
    | `instabox` | `api_key` (an InstaBox API key, `ibk_...`; the key selects the workspace) |
    | `boat` | `api_key`, and optionally `org` (a Boat API key, `boat_...`; the key acts as its account
    or organization. `org` pins the organization wallet Boat bills for every call with the key, by id
    `team_...`, name or `personal`; a create cannot change it. Setting `org` needs the `sandbox-native-
    extras-v2` feature, or the call returns 403 `feature_disabled`) |
    | `primeintellect` | `api_key`, and optionally `team_id` (a Prime Intellect API key with the
    `machine` scope, and the team that holds and pays for the machines) |
    | `blacksmith` | `api_key` (a Blacksmith organization API key for the Blacksmith Machines API) |
    | `hyperbrowser` | `api_key` (a Hyperbrowser API key sent in `x-api-key`; the key selects the team)
    |
    | `boxesdev` | `api_key` (reserved for a future Boxes.dev public REST API key; verification returns
    400 and machine routes exclude `boxesdev` as unsupported until Boxes.dev publishes a public REST
    API) |
    | `sail` | `api_key`, and optionally `app` (a Sail API key for inference and Sailboxes, and the Sail
    app name for machines, defaulting to `meadow-sandboxes`) |
    | `openrelay` | `api_key` (an OpenRelay API key, `or_...`; one key serves both inference and
    machines) |
    | `agent37` | `api_key` (an Agent 37 workspace API key, `sk_live_...`, used on both the control
    plane and the machine direct plane) |
    | `kernel` | `api_key` (a Kernel API key from https://dashboard.onkernel.com) |
    | `offstage` | `api_key` (an Offstage team API key, `sk_offstage_...`; the key selects the team) |
    | `starsling` | `api_key`, and optionally `org` (a StarSling bearer token or API key, and an
    optional GitHub organization login that pins org-scoped control-plane calls) |
    | `digitalocean` | `api_key`, `team_uuid`, and optionally `vpc_uuid`, `firewall_id`, `region`,
    `connection_id` (a scoped DigitalOcean team personal access token verified against `GET /v2/account`
    and bound to `account.team.uuid`, with optional isolated VPC, deny-inbound firewall, region, and
    connection scope pins) |
    | `boxd` | `api_key` (a boxd API key, `bxd_...`, fenced to one boxd organization) |
    | `byoc` | Not stored via `/v1/provider-keys/byoc` (returns 400 `parameter_invalid`). Enroll
    customer-owned machines with Ed25519 pairing via `POST /v1/byoc/pairings` or `meadow node join`. |
    | `aws` | `role_arn`, `external_id`, `region`, `subnet_id`, `security_group_id`, and optionally
    `ami_id`, `key_name`, `connection_id`, `broker_access_key_id`, `broker_secret_access_key`,
    `broker_session_token` (scoped customer IAM role assumed via STS `AssumeRole` with `ExternalId`,
    verified via `GetCallerIdentity`, and bound to the customer's AWS account, region, private subnet,
    and deny-inbound security group; separate from `bedrock`) |
    | `gcp` | `project_id`, `subnetwork`, `zone` (or `region`), plus one auth mode (`wif_audience` +
    `service_account_email` with optional `sts_token_url` / `subject_token`, or `service_account_json`,
    or short-lived `access_token`), and optionally `project_number`, `source_image`, `network_tag`,
    `connection_id`, `allow_public_ip` (scoped Compute Engine provisioning credentials verified via
    subnetwork read; separate from `vertex`) |
    | `runpod` | `api_key` (a RunPod API key scoped to `pods:read` and `pods:write`, verified via `GET
    https://api.runpod.io/v2/pods?limit=1`; launches Secure Cloud Pods only. New Runpod machines are
    suspended; the key still reads and deletes existing ones) |
    | `lambda` | `api_key`, `workspace_id`, `ssh_key_name` (an existing public key in that Lambda Cloud
    workspace) |
    | `beam` | `token` (a Beam API token from https://platform.beam.cloud/settings/api-keys; the token
    selects the workspace) |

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
    - `custom`: restricted preview. With `api_key`, Meadow checks `GET <base_url>/models`
      using the bearer key. With `xai_relay_token`, Meadow checks the key format locally
      and calls `GET /health` at the approved relay origin without credentials. A successful
      health check proves only that the relay is reachable. It leaves `verified_at` unset.
      Each signing key belongs to one project. Relay operations depend on the alias.
      See `CustomEndpointCredentials` for the two exclusive shapes.
    - `openrouter`: store an inference key. A management key returns 400.
    - `fireworks`: the check is `GET https://api.fireworks.ai/v1/accounts`.
      `deepseek`: the check is `GET https://api.deepseek.com/models`.
      `modalmodelapis`: the check is `GET /v1/models` with Bearer authentication on
      `https://inference.us-west.modal.direct` (default) or `https://inference.eu-west.modal.direct`
    (region `eu`).
      `wafer`: the check is `GET https://pass.wafer.ai/v1/models` (or
    `https://us.pass.wafer.ai/v1/models` when `region` is `us`).
      `fal`: the check is `GET https://api.fal.ai/v1/models/pricing?endpoint_id=fal-ai/flux/schnell`
    with `Authorization: Key <api_key>`.
      `mistral`: the check is `GET https://api.mistral.ai/v1/models` (or the regional host when `region`
    is set).
      `munito`: the check is `GET https://api.munito.ai/inference/v1/models` (or the pinned `eu`/`us`
    regional host).
      `luma`: the check is `GET https://agents.lumalabs.ai/v1/credits` (falling back to `GET
    https://api.lumalabs.ai/dream-machine/v1/credits` for Dream Machine keys).

      `runanywhere`: the check is `GET https://inference.runanywhere.ai/v1/cli/usage/requests`
      with a one-minute window and `limit=1`.

      `isoquant`: the check is `GET https://api.isoquant.ai/v1/models`.

      `openlake`: the check is `GET https://api.theopenlake.com/v1/models`.

      `meshapi`: store a router service key (`rsk_...`); an admin key (`mak_...`) returns 400. The check
    is `GET https://api.meshapi.ai/v1/models`.

      `arcee`: the check is `GET https://api.arcee.ai/api/v1/models`.

      `truefoundry`: the check is `GET https://gateway.truefoundry.ai/models`, or `GET
    <base_url>/models` when `base_url` is set. `base_url` must be an `https` URL on a public host with
    no userinfo, query or fragment.

      `experientiallabs`: the check is `GET https://api.experientiallabs.ai/v1/models`.

      `dotwave`: the check is `GET https://api.dotwave.ai/v1/models`.

      `morse`: the check is `GET https://inference.trymorse.ai/v1/key`. A `sealed_only` key returns 400.

      `tinfoil`: the check reads `GET https://inference.tinfoil.sh/v1/models` and authenticates the key
    with a zero-cost `POST https://inference.tinfoil.sh/v1/chat/completions` probe. Tinfoil admin keys
    (`admin_...`) return 400.

      `replicate`: the check is `GET https://api.replicate.com/v1/account`.

      `morph`: the check is `GET https://api.morphllm.com/v1/models`.
      `sail`: the check is `GET https://api.sailresearch.com/v1/models`.

      `openrelay`: the check is `GET https://inference.openrelay.inc/v1/models`.
    - `anthropic`: a Claude Code login token is accepted as `api_key`.
    - `organization`, `project`, `workspace_id` and `region` pin a model call to
      one place at the provider, and only an admin sets them. Meadow sends
      `organization` as `OpenAI-Organization`, `project` as `OpenAI-Project`, and
      `workspace_id` as `anthropic-workspace-id` on every call the key serves,
      and checks them with the provider when the key is stored. A caller can
      never send or replace those headers, also on a key that sets none: with
      the `model-headers-and-regions` flag on, a call that sends one returns 400.
      `region` sends every call to the provider's regional host (OpenAI
      `us.api.openai.com` or `eu.api.openai.com`, xAI `us.api.x.ai`,
      Fireworks `us.api.fireworks.ai`, OpenRouter `us.openrouter.ai` or
      `eu.openrouter.ai`, Wafer `us.pass.wafer.ai`, Mistral `api.us.mistral.ai`
      or `api.eu.mistral.ai`). Calls to OpenAI, xAI, Fireworks, OpenRouter and
      Mistral regional hosts are held and charged at 1.1 times the global
      price; Wafer's US host uses the same list price with no 1.1x surcharge.
      Modal Model APIs uses the price of the base model, including EU variants,
      with no regional surcharge.
      A value outside the list, or an identifier that is not 1 to
      128 of `A-Z`, `a-z`, `0-9`, `_`, `.` and `-`, returns 400. The four fields
      return 403 `feature_disabled` while the `model-headers-and-regions` flag is
      off. A key stored with them keeps them when the flag is off.
    - The enterprise fields need the `model-enterprise-auth-pt` flag, and
      return 403 `feature_disabled` while it is off. A key stored with them
      keeps them when the flag is off. `vertex` `auth` is `service_account`
      (the default), `access_token` (`access_token`, `project`, `region`: a
      short-lived Google OAuth token, sent as stored and never refreshed),
      `workload_identity` (`workload_identity_provider`, optionally
      `service_account_email`, `project`, `region`: Meadow exchanges its own
      Google identity token, minted with the audience
      `urn:meadow:account:<account_id>:project:<project_id>`, at Google STS
      for your pool provider, then impersonates the service account. The
      pool provider must allow that audience only. The key serves exactly
      one project, and the write returns 400 when the pool refuses that
      audience or also accepts another account or project), or `express_api_key` (`api_key` only: Vertex
    AI
      express mode, Gemini `generateContent` calls only). A mode refuses the
      fields of the others. `tuned_endpoints` maps a numeric Vertex endpoint
      id to the publisher model it was tuned from, such as
      `gemini-2.5-flash`. A call to `vertex/endpoints/<id>` reaches only a
      listed endpoint, in the Gemini format, and is priced as the base model:
      at 1.5 times its global price outside the `global` region, an estimate
      until a live bill confirms it. `xai` `client_cert_pem` and
      `client_key_pem` are a PEM certificate chain and the PEM private key
      of its first certificate, set together and checked as a pair. A key
      with them calls `https://mtls.api.x.ai` and takes no `region`. They are
      encrypted with the rest of the credential, never returned, and gone
      when the credential is replaced without them. `fireworks`
      `account_id` names the Fireworks account the key belongs to, and turns
      on the daily cost comparison with Fireworks' `usageCosts:query`.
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
        provider (ProviderSlug): The name of a provider. Model providers and machine providers
            share one list.
            Model providers: `anthropic`, `openai`, `google`, `xai`, `azure`, `bedrock`,
            `vertex`, `openrouter`, `fireworks`, `deepseek`, `wafer`, `modalmodelapis`, `custom`,
            `fal`, `mistral`, `munito`, `luma`, `runanywhere`, `isoquant`, `openlake`, `meshapi`,
            `arcee`, `truefoundry`, `experientiallabs`, `dotwave`, `morse`, `tinfoil`, `replicate`,
            `morph`, `sail`, `openrelay`. Machine providers: `daytona`, `modal`, `e2b`, `blaxel`,
            `vercel`, `instabox`, `boat`, `primeintellect`, `munito`, `blacksmith`, `hyperbrowser`,
            `boxesdev`, `sail`, `openrelay`, `agent37`, `kernel`, `offstage`, `starsling`,
            `digitalocean`, `boxd`, `byoc`, `aws`, `gcp`, `runpod`, `lambda`, `beam`.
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
    """ Store or replace a provider credential

     Stores the credential of the provider's first key in the project in context (the
    key at position 1), replacing the credential stored for it before. A provider with
    no key there gets one named `default`. A provider with several keys keeps the others: use
    `PUT /v1/provider-keys/{provider}/keys/{name}` to add or replace one by name. Meadow first makes one
    cheap read call to the provider to check the
    credential. A credential the provider rejects is not saved and the call returns
    400. If the provider cannot be reached the call returns 502, and you can retry.

    `credentials` depends on the provider:

    | Provider | Fields |
    | --- | --- |
    | `google`, `deepseek`, `fal`, `luma`, `runanywhere`, `isoquant`, `openlake`, `meshapi`, `arcee`,
    `experientiallabs`, `dotwave`, `morse`, `tinfoil`, `replicate`, `morph` | `api_key` |
    | `openai` | `api_key`, and optionally `organization`, `project` and `region` (`us` or `eu`) |
    | `anthropic` | `api_key`, and optionally `workspace_id` |
    | `xai` | `api_key`, and optionally `region` (`us`), or `client_cert_pem` and `client_key_pem` |
    | `fireworks` | `api_key`, and optionally `region` (`us`) and `account_id` |
    | `custom` | `base_url` (public HTTPS origin plus `/v1`), `models` (array of aliases), and either
    `auth: api_key` with `api_key` or `auth: xai_relay_token` with `kid`, `signing_key` (32 bytes,
    base64 encoded) and optional `operations` |
    | `modalmodelapis` | `api_key` (Proxy Token `wk-<id>.ws-<secret>`), and optionally `region` (`us` or
    `eu`) |
    | `wafer` | `api_key`, and optionally `region` (`us`) |
    | `mistral` | `api_key`, and optionally `region` (`us` or `eu`) |
    | `openrouter` | `api_key`, and optionally `region` (`us` or `eu`) |
    | `munito` | `api_key`, and optionally `region` (`eu` or `us`); one Munito API key (`munitoai_...`)
    covers both model inference and machines |
    | `truefoundry` | `api_key`, and optionally `base_url` (for a self-hosted TrueFoundry AI Gateway) |
    | `azure` | `api_key`, `endpoint`, `deployments`, and optionally `api_version` and
    `deployment_types` |
    | `bedrock` | `access_key_id`, `secret_access_key`, `region`, and optionally `session_token` and
    `inference_profile`; or `api_key`, `region`, and optionally `inference_profile` |
    | `vertex` | `service_account_json`, `project`, `region`; or `auth` and the fields its mode takes;
    and optionally `tuned_endpoints` |
    | `daytona` | `api_key`, and optionally `organization_id` |
    | `modal` | `token_id`, `token_secret`, and optionally `environment` |
    | `e2b` | `api_key` (an E2B project API key; the key selects the project) |
    | `blaxel` | `api_key`, `workspace` (a Blaxel API key and the name of the workspace it reaches) |
    | `vercel` | `token`, `team_id`, `project_id` (a Vercel access token with access to the team, and
    the project that holds the machines) |
    | `instabox` | `api_key` (an InstaBox API key, `ibk_...`; the key selects the workspace) |
    | `boat` | `api_key`, and optionally `org` (a Boat API key, `boat_...`; the key acts as its account
    or organization. `org` pins the organization wallet Boat bills for every call with the key, by id
    `team_...`, name or `personal`; a create cannot change it. Setting `org` needs the `sandbox-native-
    extras-v2` feature, or the call returns 403 `feature_disabled`) |
    | `primeintellect` | `api_key`, and optionally `team_id` (a Prime Intellect API key with the
    `machine` scope, and the team that holds and pays for the machines) |
    | `blacksmith` | `api_key` (a Blacksmith organization API key for the Blacksmith Machines API) |
    | `hyperbrowser` | `api_key` (a Hyperbrowser API key sent in `x-api-key`; the key selects the team)
    |
    | `boxesdev` | `api_key` (reserved for a future Boxes.dev public REST API key; verification returns
    400 and machine routes exclude `boxesdev` as unsupported until Boxes.dev publishes a public REST
    API) |
    | `sail` | `api_key`, and optionally `app` (a Sail API key for inference and Sailboxes, and the Sail
    app name for machines, defaulting to `meadow-sandboxes`) |
    | `openrelay` | `api_key` (an OpenRelay API key, `or_...`; one key serves both inference and
    machines) |
    | `agent37` | `api_key` (an Agent 37 workspace API key, `sk_live_...`, used on both the control
    plane and the machine direct plane) |
    | `kernel` | `api_key` (a Kernel API key from https://dashboard.onkernel.com) |
    | `offstage` | `api_key` (an Offstage team API key, `sk_offstage_...`; the key selects the team) |
    | `starsling` | `api_key`, and optionally `org` (a StarSling bearer token or API key, and an
    optional GitHub organization login that pins org-scoped control-plane calls) |
    | `digitalocean` | `api_key`, `team_uuid`, and optionally `vpc_uuid`, `firewall_id`, `region`,
    `connection_id` (a scoped DigitalOcean team personal access token verified against `GET /v2/account`
    and bound to `account.team.uuid`, with optional isolated VPC, deny-inbound firewall, region, and
    connection scope pins) |
    | `boxd` | `api_key` (a boxd API key, `bxd_...`, fenced to one boxd organization) |
    | `byoc` | Not stored via `/v1/provider-keys/byoc` (returns 400 `parameter_invalid`). Enroll
    customer-owned machines with Ed25519 pairing via `POST /v1/byoc/pairings` or `meadow node join`. |
    | `aws` | `role_arn`, `external_id`, `region`, `subnet_id`, `security_group_id`, and optionally
    `ami_id`, `key_name`, `connection_id`, `broker_access_key_id`, `broker_secret_access_key`,
    `broker_session_token` (scoped customer IAM role assumed via STS `AssumeRole` with `ExternalId`,
    verified via `GetCallerIdentity`, and bound to the customer's AWS account, region, private subnet,
    and deny-inbound security group; separate from `bedrock`) |
    | `gcp` | `project_id`, `subnetwork`, `zone` (or `region`), plus one auth mode (`wif_audience` +
    `service_account_email` with optional `sts_token_url` / `subject_token`, or `service_account_json`,
    or short-lived `access_token`), and optionally `project_number`, `source_image`, `network_tag`,
    `connection_id`, `allow_public_ip` (scoped Compute Engine provisioning credentials verified via
    subnetwork read; separate from `vertex`) |
    | `runpod` | `api_key` (a RunPod API key scoped to `pods:read` and `pods:write`, verified via `GET
    https://api.runpod.io/v2/pods?limit=1`; launches Secure Cloud Pods only. New Runpod machines are
    suspended; the key still reads and deletes existing ones) |
    | `lambda` | `api_key`, `workspace_id`, `ssh_key_name` (an existing public key in that Lambda Cloud
    workspace) |
    | `beam` | `token` (a Beam API token from https://platform.beam.cloud/settings/api-keys; the token
    selects the workspace) |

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
    - `custom`: restricted preview. With `api_key`, Meadow checks `GET <base_url>/models`
      using the bearer key. With `xai_relay_token`, Meadow checks the key format locally
      and calls `GET /health` at the approved relay origin without credentials. A successful
      health check proves only that the relay is reachable. It leaves `verified_at` unset.
      Each signing key belongs to one project. Relay operations depend on the alias.
      See `CustomEndpointCredentials` for the two exclusive shapes.
    - `openrouter`: store an inference key. A management key returns 400.
    - `fireworks`: the check is `GET https://api.fireworks.ai/v1/accounts`.
      `deepseek`: the check is `GET https://api.deepseek.com/models`.
      `modalmodelapis`: the check is `GET /v1/models` with Bearer authentication on
      `https://inference.us-west.modal.direct` (default) or `https://inference.eu-west.modal.direct`
    (region `eu`).
      `wafer`: the check is `GET https://pass.wafer.ai/v1/models` (or
    `https://us.pass.wafer.ai/v1/models` when `region` is `us`).
      `fal`: the check is `GET https://api.fal.ai/v1/models/pricing?endpoint_id=fal-ai/flux/schnell`
    with `Authorization: Key <api_key>`.
      `mistral`: the check is `GET https://api.mistral.ai/v1/models` (or the regional host when `region`
    is set).
      `munito`: the check is `GET https://api.munito.ai/inference/v1/models` (or the pinned `eu`/`us`
    regional host).
      `luma`: the check is `GET https://agents.lumalabs.ai/v1/credits` (falling back to `GET
    https://api.lumalabs.ai/dream-machine/v1/credits` for Dream Machine keys).

      `runanywhere`: the check is `GET https://inference.runanywhere.ai/v1/cli/usage/requests`
      with a one-minute window and `limit=1`.

      `isoquant`: the check is `GET https://api.isoquant.ai/v1/models`.

      `openlake`: the check is `GET https://api.theopenlake.com/v1/models`.

      `meshapi`: store a router service key (`rsk_...`); an admin key (`mak_...`) returns 400. The check
    is `GET https://api.meshapi.ai/v1/models`.

      `arcee`: the check is `GET https://api.arcee.ai/api/v1/models`.

      `truefoundry`: the check is `GET https://gateway.truefoundry.ai/models`, or `GET
    <base_url>/models` when `base_url` is set. `base_url` must be an `https` URL on a public host with
    no userinfo, query or fragment.

      `experientiallabs`: the check is `GET https://api.experientiallabs.ai/v1/models`.

      `dotwave`: the check is `GET https://api.dotwave.ai/v1/models`.

      `morse`: the check is `GET https://inference.trymorse.ai/v1/key`. A `sealed_only` key returns 400.

      `tinfoil`: the check reads `GET https://inference.tinfoil.sh/v1/models` and authenticates the key
    with a zero-cost `POST https://inference.tinfoil.sh/v1/chat/completions` probe. Tinfoil admin keys
    (`admin_...`) return 400.

      `replicate`: the check is `GET https://api.replicate.com/v1/account`.

      `morph`: the check is `GET https://api.morphllm.com/v1/models`.
      `sail`: the check is `GET https://api.sailresearch.com/v1/models`.

      `openrelay`: the check is `GET https://inference.openrelay.inc/v1/models`.
    - `anthropic`: a Claude Code login token is accepted as `api_key`.
    - `organization`, `project`, `workspace_id` and `region` pin a model call to
      one place at the provider, and only an admin sets them. Meadow sends
      `organization` as `OpenAI-Organization`, `project` as `OpenAI-Project`, and
      `workspace_id` as `anthropic-workspace-id` on every call the key serves,
      and checks them with the provider when the key is stored. A caller can
      never send or replace those headers, also on a key that sets none: with
      the `model-headers-and-regions` flag on, a call that sends one returns 400.
      `region` sends every call to the provider's regional host (OpenAI
      `us.api.openai.com` or `eu.api.openai.com`, xAI `us.api.x.ai`,
      Fireworks `us.api.fireworks.ai`, OpenRouter `us.openrouter.ai` or
      `eu.openrouter.ai`, Wafer `us.pass.wafer.ai`, Mistral `api.us.mistral.ai`
      or `api.eu.mistral.ai`). Calls to OpenAI, xAI, Fireworks, OpenRouter and
      Mistral regional hosts are held and charged at 1.1 times the global
      price; Wafer's US host uses the same list price with no 1.1x surcharge.
      Modal Model APIs uses the price of the base model, including EU variants,
      with no regional surcharge.
      A value outside the list, or an identifier that is not 1 to
      128 of `A-Z`, `a-z`, `0-9`, `_`, `.` and `-`, returns 400. The four fields
      return 403 `feature_disabled` while the `model-headers-and-regions` flag is
      off. A key stored with them keeps them when the flag is off.
    - The enterprise fields need the `model-enterprise-auth-pt` flag, and
      return 403 `feature_disabled` while it is off. A key stored with them
      keeps them when the flag is off. `vertex` `auth` is `service_account`
      (the default), `access_token` (`access_token`, `project`, `region`: a
      short-lived Google OAuth token, sent as stored and never refreshed),
      `workload_identity` (`workload_identity_provider`, optionally
      `service_account_email`, `project`, `region`: Meadow exchanges its own
      Google identity token, minted with the audience
      `urn:meadow:account:<account_id>:project:<project_id>`, at Google STS
      for your pool provider, then impersonates the service account. The
      pool provider must allow that audience only. The key serves exactly
      one project, and the write returns 400 when the pool refuses that
      audience or also accepts another account or project), or `express_api_key` (`api_key` only: Vertex
    AI
      express mode, Gemini `generateContent` calls only). A mode refuses the
      fields of the others. `tuned_endpoints` maps a numeric Vertex endpoint
      id to the publisher model it was tuned from, such as
      `gemini-2.5-flash`. A call to `vertex/endpoints/<id>` reaches only a
      listed endpoint, in the Gemini format, and is priced as the base model:
      at 1.5 times its global price outside the `global` region, an estimate
      until a live bill confirms it. `xai` `client_cert_pem` and
      `client_key_pem` are a PEM certificate chain and the PEM private key
      of its first certificate, set together and checked as a pair. A key
      with them calls `https://mtls.api.x.ai` and takes no `region`. They are
      encrypted with the rest of the credential, never returned, and gone
      when the credential is replaced without them. `fireworks`
      `account_id` names the Fireworks account the key belongs to, and turns
      on the daily cost comparison with Fireworks' `usageCosts:query`.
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
        provider (ProviderSlug): The name of a provider. Model providers and machine providers
            share one list.
            Model providers: `anthropic`, `openai`, `google`, `xai`, `azure`, `bedrock`,
            `vertex`, `openrouter`, `fireworks`, `deepseek`, `wafer`, `modalmodelapis`, `custom`,
            `fal`, `mistral`, `munito`, `luma`, `runanywhere`, `isoquant`, `openlake`, `meshapi`,
            `arcee`, `truefoundry`, `experientiallabs`, `dotwave`, `morse`, `tinfoil`, `replicate`,
            `morph`, `sail`, `openrelay`. Machine providers: `daytona`, `modal`, `e2b`, `blaxel`,
            `vercel`, `instabox`, `boat`, `primeintellect`, `munito`, `blacksmith`, `hyperbrowser`,
            `boxesdev`, `sail`, `openrelay`, `agent37`, `kernel`, `offstage`, `starsling`,
            `digitalocean`, `boxd`, `byoc`, `aws`, `gcp`, `runpod`, `lambda`, `beam`.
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
