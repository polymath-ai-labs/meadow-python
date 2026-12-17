from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.provider_key_write_credentials import ProviderKeyWriteCredentials
    from ..models.provider_key_write_model_pricing import ProviderKeyWriteModelPricing


T = TypeVar("T", bound="ProviderKeyWrite")


@_attrs_define
class ProviderKeyWrite:
    """
    Attributes:
        credentials (ProviderKeyWriteCredentials): The provider credential. Its fields depend on the provider.

            - `google`, `deepseek`, `fal`, `luma`, `runanywhere`, `isoquant`, `openlake`, `meshapi`, `arcee`,
            `experientiallabs`, `dotwave`, `morse`, `tinfoil`, `replicate`, `morph`: `{api_key}`.
            - `openai`: `{api_key}`, and optionally `organization`, `project` and
              `region` (`us` or `eu`).
            - `anthropic`: `{api_key}`, and optionally `workspace_id`.
            - `xai`: `{api_key}`, and optionally `region` (`us`), or
              `client_cert_pem` and `client_key_pem` for xAI's mTLS host.
            - `fireworks`: `{api_key}`, and optionally `region` (`us`) and
              `account_id`.
            - `custom`: `{base_url, models, auth, api_key}` for `auth: api_key` or
              `{base_url, models, auth, kid, signing_key}` with optional `operations` for
              `auth: xai_relay_token`. See `CustomEndpointCredentials`. Relay keys work
              for one project at the approved relay origin only.
            - `modalmodelapis`: `{api_key}` with the Proxy Token in `wk-<id>.ws-<secret>` form, and optionally `region`
            (`us` or `eu`).
            - `wafer`: `{api_key}`, and optionally `region` (`us`).
            - `mistral`: `{api_key}`, and optionally `region` (`us` or `eu`).
            - `openrouter`: `{api_key}`, and optionally `region` (`us` or `eu`).
            - `munito`: `{api_key}`, and optionally `region` (`eu` or `us`), a Munito API key (`munitoai_...`) used for both
            model inference and machines.
              The optional fields are admin settings sent on every call, as
              `PUT /v1/provider-keys/{provider}` describes.
            - `truefoundry`: `{api_key}`, and optionally `base_url` (an `https`
              URL for a self-hosted TrueFoundry AI Gateway; defaults to
              `https://gateway.truefoundry.ai`).
            - `azure`: `{api_key, endpoint, deployments}`, and optionally `api_version`
              and `deployment_types` (deployment name to Azure's deployment type code,
              such as `GlobalStandard`; only a `GlobalStandard` deployment is priced).
              `endpoint` is the bare resource origin, such as
              `https://<resource>.openai.azure.com`. `deployments` maps a Meadow model
              id to your deployment name. It decides which unpinned models route to
              Azure. `azure/<deployment>` sends an unmapped name as written. Without
              `api_version` Meadow calls Azure's v1 API (`/openai/v1/chat/completions`,
              `/openai/v1/responses`) with the deployment name as `model`. With
              `api_version` it calls the dated API
              (`/openai/deployments/<deployment>/chat/completions` and
              `/openai/responses`, both with `?api-version=`). One key holds one
              resource.
            - `bedrock`: `{access_key_id, secret_access_key, region}`, and optionally
              `session_token` and `inference_profile`. An IAM access key, signed with
              SigV4. `region` is a standard AWS region name. `session_token` is for
              temporary credentials. Or `{api_key, region}` with an optional
              `inference_profile`: a Bedrock API key, sent in `x-api-key` to Bedrock's
              Anthropic Messages route. A credential holds one of the two, not both.
              `inference_profile` is one of `global` (the default), `us`, `eu` or
              `none`. It sets the prefix of the Bedrock model id for models Meadow
              picks: `global.anthropic.<model>`, `us.anthropic.<model>`,
              `eu.anthropic.<model>`, or `anthropic.<model>` with no profile. `us` needs
              a `us-` region (not `us-gov-`) and `eu` needs an `eu-` region, or the
              write returns 400. A pinned id such as `bedrock/us.anthropic.<model>` is
              always sent as written.
            - `vertex`: `{service_account_json, project, region}`. `project` is the
              project whose Vertex AI serves the calls. It may differ from the service
              account's own project when the account has
              `aiplatform.endpoints.predict` there. `region` is `global`, the
              multi-regions `us` or `eu`, or a single region such as `us-east5`. The
              `token_uri` inside `service_account_json` is ignored. Or `auth`
              `access_token`, `workload_identity` or `express_api_key` with the
              fields of that mode, and optionally `tuned_endpoints`, as
              `PUT /v1/provider-keys/{provider}` describes. The enterprise
              fields need the `model-enterprise-auth-pt` flag.
            - `daytona`: `{api_key}`, and optionally `organization_id`.
            - `modal`: `{token_id, token_secret}`, and optionally `environment`.
            - `e2b`: `{api_key}`, an E2B project API key.
            - `blaxel`: `{api_key, workspace}`, a Blaxel API key and the workspace name.
            - `vercel`: `{token, team_id, project_id}`, a Vercel access token with access to the team, the team id and the
            id or name of the project that holds the machines.
            - `instabox`: `{api_key}`, an InstaBox API key.
            - `boat`: `{api_key}`, and optionally `org`, a Boat API key (`boat_...`) and the Boat organization wallet that
            pays for its machines (behind `sandbox-native-extras-v2`).
            - `primeintellect`: `{api_key}`, and optionally `team_id`, a Prime Intellect API key and the team its machines
            go to.
            - `blacksmith`: `{api_key}`, a Blacksmith organization API key.
            - `hyperbrowser`: `{api_key}`, a Hyperbrowser API key.
            - `boxesdev`: `{api_key}`, reserved for a future Boxes.dev public REST API key (verification returns 400 and
            machine routes exclude `boxesdev` as unsupported until Boxes.dev publishes a public REST API).
            - `sail`: `{api_key}`, and optionally `app`, a Sail API key for inference and Sailboxes, and the Sail app name
            (default `meadow-sandboxes`).
            - `openrelay`: `{api_key}`, an OpenRelay API key (`or_...`) used for both inference and machines.
            - `agent37`: `{api_key}`, an Agent 37 workspace API key (`sk_live_...`).
            - `kernel`: `{api_key}`, a Kernel API key.
            - `offstage`: `{api_key}`, an Offstage team API key (`sk_offstage_...`).
            - `starsling`: `{api_key}`, and optionally `org`, a StarSling bearer token and an optional GitHub organization
            login that pins org-scoped control-plane calls.
            - `digitalocean`: `{api_key, team_uuid}`, and optionally `vpc_uuid`, `firewall_id`, `region`, `connection_id`, a
            scoped DigitalOcean team personal access token bound to `team_uuid` via `GET /v2/account`.
            - `boxd`: `{api_key}`, a boxd API key (`bxd_...`).
            - `byoc`: not stored via `PUT /v1/provider-keys/byoc` (returns 400 `parameter_invalid`). Enroll customer-owned
            machines via `POST /v1/byoc/pairings` or `meadow node join`.
            - `aws`: `{role_arn, external_id, region, subnet_id, security_group_id}`, and optionally `ami_id`, `key_name`,
            `connection_id`, `broker_access_key_id`, `broker_secret_access_key`, `broker_session_token`, a scoped AWS IAM
            role assumed via STS `AssumeRole` with `ExternalId` and verified via `GetCallerIdentity`.
            - `gcp`: `{project_id, subnetwork}` plus `zone` (or `region`) and one auth mode (`wif_audience` +
            `service_account_email`, or `service_account_json`, or `access_token`), and optionally `sts_token_url`,
            `subject_token`, `project_number`, `source_image`, `network_tag`, `connection_id`, `allow_public_ip`. Kept
            separate from `vertex`.
            - `runpod`: `{api_key}`, a RunPod API key scoped to `pods:read` and `pods:write`, verified via `GET
            https://api.runpod.io/v2/pods?limit=1`.
            - `lambda`: `{api_key, workspace_id, ssh_key_name}` for Lambda Cloud.
            - `beam`: `{token}`, a Beam API token.

            Any other field returns 400. A string field longer than 8192 bytes returns
            400 `parameter_invalid` naming it, before any call to the provider.

            Each credential is checked when it is stored: one read call for the API key
            providers and Azure (its model list), STS `GetCallerIdentity` for `bedrock`,
            and for `vertex` a token exchange plus a check that the account has
            `aiplatform.endpoints.predict` on `project`. A stored `bedrock` or `azure`
            credential can still be refused at call time by an account that may not
            invoke models.
        project_id (str | Unset): The project the key belongs to. Left out, a new key belongs to the calling API
            key's project, or to the project in `x-meadow-project` for a signed-in person.
            When one of those is there, `project_id` must be that project. Left out on a
            replace, the key stays in its project.
        project_ids (list[str] | None | Unset): The older form of `project_id`: a list of one project. Send `project_id`
            instead, and not both. Null, an empty list and a list of more than one
            return 400.
        model_pricing (None | ProviderKeyWriteModelPricing | Unset): Optional declared per-alias token pricing for
            `custom` keys only. Map each
            configured alias (or `"*"` for an endpoint default) to its USD per million
            token rates. Omitting this field or sending `null` leaves pricing unset, so
            calls under a dollar limit or hard budget fail closed with 403
            `key_spend_price_unknown`. On a replace, omitting `model_pricing` clears
            any earlier declared pricing.
    """

    credentials: ProviderKeyWriteCredentials = _attrs_field(repr=False)
    project_id: str | Unset = UNSET
    project_ids: list[str] | None | Unset = UNSET
    model_pricing: None | ProviderKeyWriteModelPricing | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        from ..models.provider_key_write_model_pricing import ProviderKeyWriteModelPricing  # noqa: PLC0415

        credentials = self.credentials.to_dict()

        project_id = self.project_id

        project_ids: list[str] | None | Unset
        if isinstance(self.project_ids, Unset):
            project_ids = UNSET
        elif isinstance(self.project_ids, list):
            project_ids = self.project_ids

        else:
            project_ids = self.project_ids

        model_pricing: dict[str, Any] | None | Unset
        if isinstance(self.model_pricing, Unset):
            model_pricing = UNSET
        elif isinstance(self.model_pricing, ProviderKeyWriteModelPricing):
            model_pricing = self.model_pricing.to_dict()
        else:
            model_pricing = self.model_pricing

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "credentials": credentials,
            }
        )
        if project_id is not UNSET:
            field_dict["project_id"] = project_id
        if project_ids is not UNSET:
            field_dict["project_ids"] = project_ids
        if model_pricing is not UNSET:
            field_dict["model_pricing"] = model_pricing

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.provider_key_write_credentials import ProviderKeyWriteCredentials  # noqa: PLC0415
        from ..models.provider_key_write_model_pricing import ProviderKeyWriteModelPricing  # noqa: PLC0415

        d = dict(src_dict)
        credentials = ProviderKeyWriteCredentials.from_dict(d.pop("credentials"))

        project_id = d.pop("project_id", UNSET)

        def _parse_project_ids(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                project_ids_type_0 = cast(list[str], data)

                return project_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        project_ids = _parse_project_ids(d.pop("project_ids", UNSET))

        def _parse_model_pricing(data: object) -> None | ProviderKeyWriteModelPricing | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                model_pricing_type_0 = ProviderKeyWriteModelPricing.from_dict(data)

                return model_pricing_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ProviderKeyWriteModelPricing | Unset, data)

        model_pricing = _parse_model_pricing(d.pop("model_pricing", UNSET))

        provider_key_write = cls(
            credentials=credentials,
            project_id=project_id,
            project_ids=project_ids,
            model_pricing=model_pricing,
        )

        provider_key_write.additional_properties = d
        return provider_key_write

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
