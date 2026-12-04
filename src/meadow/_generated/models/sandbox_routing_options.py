from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.sandbox_routing_options_additional_property import SandboxRoutingOptionsAdditionalProperty


T = TypeVar("T", bound="SandboxRoutingOptions")


@_attrs_define
class SandboxRoutingOptions:
    """Vendor-specific settings, keyed by provider, for example
    `{"daytona": {"spot": true}}`. This is the only place vendor-specific
    settings appear. A provider's entry is ignored when another provider serves
    the request. On a request, the options for a provider replace the project's
    options for that provider.

    Meadow accepts a fixed set of keys for each provider and checks their types:

    - `daytona`: `spot`, `public`, `ephemeral`, `kvm` (booleans), `target`, `user`
      (strings), `language` (`python`, `javascript`, or `typescript`),
      `queue_timeout_minutes` (positive integer, behind `daytona-queue-timeout`:
      minutes to wait for runner assignment while creating on Daytona Linux),
      and `api` (`v0` or `v2`, behind `daytona-linux-v2`: `v2` runs a Linux
      create on Daytona's v2 API, a Firecracker VM billed by active CPU). With
      `api` `v2` it also takes `cpu_arch` (`amd64` or `arm64`), `cpu_type`
      (`zen3`, `zen4`, `zen5`, `zen5c`, `graviton`, `graviton3`, `graviton4`,
      `arrowlake1` or `arrowlake2`), `persistent` and `wake_on_request`
      (booleans). Those four are refused without `api` `v2`. A v2 create is
      held at its whole size at the highest region multiplier unless `target`
      names a region, and a key with a dollar limit or a project with a hard
      budget is refused until a Daytona bill confirms the v2 rates.
    - `modal`: `cloud` (string), `regions` (array of strings), `runtime` (`gvisor`
      or `vm`), `burst` (boolean). With `burst` true, `resources.cpu` and
      `resources.memory_mb` are only reserved and the sandbox may use more, as
      Modal's own default does. Left out or false, they are hard limits.
    - `blaxel` (behind `blaxel-runtime-options`): `extra_args` (object mapping
      `iptables` or `tun` to `enabled` or `disabled`),
      `termination_grace_period_seconds` (integer 0 to 300, seconds after
      SIGTERM before deletion), `standby_grace_period_seconds` (integer 0 to
      300, seconds after SIGUSR2 before standby). Also `process_logging`
      (`enabled` or `disabled`, behind `sandbox-telemetry-controls`): whether
      Blaxel keeps each process's output for its process logs. Under zero data
      retention with that flag on, Blaxel's process logging is always off. Under
      zero data retention, `enabled` leaves Blaxel out of the route.
      `start_process` (behind
      `blaxel-process-options`): `{"command": string, "restart_on_failure":
      boolean, "max_restarts": 1 to 10, "wait_for_ports": [up to 8 ports]}`, a
      process Meadow starts once the sandbox runs. Its time limit is what is
      left of `timeout_seconds`, so neither it nor a restart outlives the
      sandbox. The wait for its ports ends at the create's deadline or after
      one minute, whichever is first, and a wait that runs out fails the create.
    - `vercel` (behind `vercel-git-source`): `source`, a public git repository Vercel
      clones into the new sandbox: `{"type": "git", "url": "https://...", "depth": 1,
      "revision": "main"}`. `url` is `https` on port 443 to a public host, with no
      user name, password, query or fragment. `depth` is 1 to 10000. `revision` is a
      branch, tag or commit and may not start with `-`. Private repositories, git
      credentials and `type: "tarball"` return 400. Not with `snapshot_id` or a
      fork. A repository Vercel cannot clone fails the attempt with a detail that
      says so; Meadow takes URLs out of Vercel's error before it logs it.

    Native provider extras, behind the feature flag `sandbox-native-extras-v2` (off
    by default; while it is off a create that sends one returns 403
    `feature_disabled`):

    - `blaxel.proxy_bypass`: up to 32 host names (`api.example.com`) or domains
      (`.example.com`) the sandbox reaches outside Blaxel's proxy, which Blaxel
      also puts in `NO_PROXY`. No `*`, IP address, CIDR range or port. Refused with
      network rules, and when an entry covers an egress secret's host or a
      `proxy_headers` destination.
    - `blaxel.proxy_headers`: up to 16 rules `{destinations, headers}` that add
      headers to HTTPS requests to exact host names. Each value holds at least one
      of Blaxel's dynamic values, written `{{FUNC:name()}}` with name `uuid`,
      `uuidv4`, `uuidv7`, `timestamp`, `timestamp_ms`, `timestamp_ns`, `datetime`,
      `iso8601`, `date`, `time` or `nonce`; at most 10 per rule. No secret: other
      braces, `*` destinations and credential headers such as `authorization` are
      refused. Send a secret as an egress secret.
    - `blaxel.schedules`: up to 10 `{cron, command, workdir, timeout_seconds}`
      commands Blaxel runs in the sandbox on a five-field cron schedule. Needs
      `capabilities: ["always_on"]`, so every run is inside the sandbox's renewing
      spend hold, or the create returns 400. Not allowed as a project default.
    - `modal.connect_token_metadata`: an object of up to 16 non-secret string
      values, under 512 bytes as JSON. Modal puts it in every port link Meadow
      makes for the sandbox and sends it to the server in the sandbox as the
      `X-Verified-User-Data` header. Anyone with a port link can read it, so a key
      name or value that looks like a credential returns 400.
    - `vercel.firewall_rules`: up to 32 rules `{domain, match, response}` that
      answer matching requests from the sandbox with a direct response
      (`status_code`, `headers`, `body`, `content_type`). `match` takes `path`
      (`exact`, `starts_with` or `regex`), `method`, `query_string` and `headers`.
      Forwarding a request to a URL is not offered. A sandbox created with rules
      cannot change its network rules later.
    - `boat.share_code`: a Boat snapshot share code (`bsh_...`) another Boat
      account made. The sandbox starts from that account's saved snapshot and is
      billed to your key's account. Needs the project's
      `allow_external_snapshot_shares`, or the create returns 403
      `external_snapshot_share_not_allowed`. Not with an image or `snapshot_id`,
      and not allowed as a project default.

    Named provider secrets, behind the feature flag `provider-named-secrets` (off by
    default; while it is off a create that sends one returns 403
    `feature_disabled`). Each names a secret that already exists in the provider
    account of the key the create uses. Meadow never creates, edits, lists or reads
    secrets. Every name must be in that key's `allowed_provider_secrets`, which an
    admin sets, or the create returns 403 `provider_secret_not_allowed`. A name the
    provider does not have fails the create with the provider's error. Not allowed
    in a project's `routing.sandboxes.options`.

    - `modal.secrets`: an array of Modal Secret names in the key's environment.
      Modal sets each Secret's keys as environment variables, so code in the
      sandbox can read the values.
    - `daytona.secrets`: an object from environment variable to Daytona
      organization secret name, such as `{"OPENAI_API_KEY": "openai"}`. Daytona
      sets the variable to a placeholder and its proxy puts the value into HTTPS
      request headers sent to the secret's allowed hosts, so the value never
      enters the sandbox. A variable may not start with `MEADOW_` or also be set
      in `env`.
    - `e2b.secrets` (also behind `sandbox-egress-secrets-extras`): 1 to 10
      objects `{name, header, hosts}`, each naming a secret already stored in the
      key's E2B project, such as `{"name": "openai", "header": "Authorization",
      "hosts": ["api.openai.com"]}`. E2B's proxy sets `header` to the secret's
      value on HTTPS requests to `hosts`, outside the sandbox, so the secret holds
      the whole header value, such as `Bearer <token>`. A name is 1 to 64 of
      lowercase letters, digits, `.`, `_` and `-`, and may not end in `-es` and a
      number, the form Meadow uses for its own E2B secrets. `header` and `hosts`
      follow the rules of an egress secret. Returns 400 with `network.block_all`,
      with `allow_cidrs` and no `allow_domains`, when `allow_domains` leaves out a
      host, and when two secrets set one header on one host. E2B sends the request
      without the header when the name does not exist.

    `e2b.mcp`, behind the feature flag `e2b-mcp-gateway` (off by default; while
    it is off a create that sends it returns 403 `feature_disabled`): third-party
    MCP servers for E2B's MCP gateway, as an object from server name to its
    configuration, such as `{"exa": {"apiKey": {"secret": "exa-key"}}}`. The
    create asks for the `mcp_gateway` capability, so it runs on E2B only, from
    E2B's `mcp-gateway` template: leave `image`, `image_id` and `snapshot_id`
    out. At most 10 servers of 10 fields each. Each field is one of:

    - `{"secret": "<name>"}`: a stored MCP secret (`PUT /v1/mcp-secrets/{name}`)
      bound to this server and field. An API key needs the `egress_secrets`
      scope and the secret's `keys_may_use`. The create runs on the E2B key the
      secret is bound to.
    - A string: an inline key. Only a synchronous create of one sandbox
      (`?wait=true`, no `count`) takes one, and Meadow keeps it only in that
      request's memory until the one E2B call that uses it. An async create
      with one returns 400. Meadow never stores it, logs it or keeps it in an
      `Idempotency-Key` record. If the wait ends before Meadow calls E2B, or
      the call must be made again, the create fails: create again.

    The gateway runs in the sandbox, so code in the sandbox can read the keys.
    `GET /v1/sandboxes/{sandbox_id}` shows only the server names, in
    `mcp_servers`. `POST /v1/sandboxes/{sandbox_id}/mcp/token` returns the
    gateway's URL and token. Not allowed in a project's
    `routing.sandboxes.options`.

    Any other key returns 400, whichever provider would have served the request.
    The same check runs when a project is created or patched with
    `routing.sandboxes.options`, and that 400 names the project field. A setting
    that Meadow controls itself, such as the name, image, timeouts, or network
    rules, cannot be set here.

    """

    additional_properties: dict[str, SandboxRoutingOptionsAdditionalProperty] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = prop.to_dict()

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.sandbox_routing_options_additional_property import SandboxRoutingOptionsAdditionalProperty  # noqa: PLC0415

        d = dict(src_dict)
        sandbox_routing_options = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = SandboxRoutingOptionsAdditionalProperty.from_dict(prop_dict)

            additional_properties[prop_name] = additional_property

        sandbox_routing_options.additional_properties = additional_properties
        return sandbox_routing_options

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> SandboxRoutingOptionsAdditionalProperty:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: SandboxRoutingOptionsAdditionalProperty) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
