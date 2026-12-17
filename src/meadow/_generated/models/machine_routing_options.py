from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.machine_routing_options_additional_property import MachineRoutingOptionsAdditionalProperty


T = TypeVar("T", bound="MachineRoutingOptions")


@_attrs_define
class MachineRoutingOptions:
    """Provider-specific settings, keyed by provider, for example
    `{"daytona": {"spot": true}}`. This is the only place provider-specific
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
      `arrowlake1` or `arrowlake2`), and `persistent` (boolean). Those
      three are refused without `api` `v2`. `wake_on_request` (boolean)
      accepts only `false`, Daytona's default: `true` returns
      `parameter_invalid` without `api` `v2` and `unsupported` with it,
      since Daytona would start a machine Meadow records as paused. With
      `api` `v2`, `public` and `ephemeral` accept only `false` and return
      `unsupported` for `true`. A v2 create is
      held at its whole size at the highest region multiplier unless `target`
      names a region, and a key with a dollar limit or a project with a hard
      budget is refused until a Daytona bill confirms the v2 rates.
    - `modal`: `cloud` (string), `regions` (array of strings), `runtime` (`gvisor`
      or `vm`), `burst` (boolean). With `burst` true, `resources.cpu` and
      `resources.memory_mb` are only reserved and the machine may use more, as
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
      process Meadow starts once the machine runs. Its time limit is what is
      left of `timeout_seconds`, so neither it nor a restart outlives the
      machine. The wait for its ports ends at the create's deadline or after
      one minute, whichever is first, and a wait that runs out fails the create.
    - `vercel` (behind `vercel-git-source`): `source`, a public git repository Vercel
      clones into the new machine: `{"type": "git", "url": "https://...", "depth": 1,
      "revision": "main"}`. `url` is `https` on port 443 to a public host, with no
      user name, password, query or fragment. `depth` is 1 to 10000. `revision` is a
      branch, tag or commit and may not start with `-`. Private repositories, git
      credentials and `type: "tarball"` return 400. Not with `snapshot_id` or a
      fork. A repository Vercel cannot clone fails the attempt with a detail that
      says so; Meadow takes URLs out of Vercel's error before it logs it.
    - `instabox`: `runtime`, `firecracker` (the default), `gpu`, `gpu-metal` or
      `macos`. Each picks one InstaBox configuration. A GPU create reaches
      InstaBox's `gpu` configuration with `runtime` `gpu` or with
      `isolation: "gvisor"`; with neither, it skips InstaBox. `gpu-metal` and `macos` pick
      configurations that are off for a new account: while they are off, InstaBox
      is left out of the route, and the create returns 403 `feature_disabled`
      when no other provider is left.
    - `primeintellect` takes no options.
    - `munito`: `template` (string: built-in `base`, `ubuntu`, `agent`, `desktop`,
      or a custom workspace template name/id), `persistent` (boolean: enables
      memory-preserving pause, resume, and fork; incompatible with GPU and private
      networks), `secrets` (array of workspace secret names or object mapping env
      var names to secret names; requires `provider-named-secrets` and
      `allowed_provider_secrets` on the `munito` key), and `hostname` (DNS label
      for `<hostname>.<network>.internal` inside private networks).
    - `blacksmith` takes `workload` (lowercase workload label for usage reporting, default `meadow`), `tenant` (optional
    customer or team identifier), `idle_timeout_seconds` (60 to 90000 seconds before automatic pause; Blacksmith pauses
    a machine after 25 hours of running either way), `idle_delete_timeout_seconds` (3600 to 2592000 seconds to delete
    once paused or failed), and `labels` (string labels attached to the machine).
    - `hyperbrowser`:
      - `runtime`: `"firecracker"` (default Linux microVM) or `"macos"` (Apple silicon macOS beta, behind `sandbox-
    macos-hyperbrowser`).
      - `region`: `"us"`, `"us-central"`, `"us-west"`, `"us-east"`, `"asia-south"` or `"europe-west"` (macOS uses `"us"`
    only).
      - `enable_recording`: boolean (default `false`; refused under zero data retention).
      - `disk_id`: persistent macOS disk UUID (`runtime: "macos"` only).
      - `image_id`: optional image UUID pinning a specific version of the requested image.
    - `boxesdev` takes no options.
    - `sail`: `app` (Sail app name override), `visibility` (`org` or `private`), `base_image` (`debian` or `devbox`),
    `systemd` (boolean), `auto_sleep` (`{automatic, min_seconds_before_sleep}`), and `terminate_after_idle_seconds` (at
    least 60).
    - `openrelay`: `template` (built-in or organization template id, default `python`), `placement` (`shared` or
    `pinned`), `auto_pause` (boolean), `ephemeral` (boolean; forced true under ZDR), `cpu_request` (number, at least
    0.25), `memory_request_mib` (integer, at least 128), and `wait_seconds` (integer, 0 to 120).
    - `agent37` takes `type` (`default`, `vm` or `performance`), `region` (`us`, `eu` or `ap-south`), `template` (built-
    in or workspace template reference such as `name`, `workspace/name`, or `name@tag`), `auto_sleep` (boolean),
    `idle_timeout_seconds` (300 to 259200), and `budget` (`monthly_cap_micros` and/or `credit_micros`). Default
    container instances run in `us` only; `vm` and `performance` run in `us`, `eu` and `ap-south`.
    - `kernel`: cloud Chromium browser options. `headless` (boolean) starts
      without a desktop display (1, 2 or 4 GiB RAM instead of 8 or 16 GiB).
      `stealth` (boolean) enables anti-detection patches and auto-CAPTCHA
      solving; `captcha_solver` (`{enabled}`) toggles the solver separately.
      `gpu` (boolean) with optional `video_memory` (`3GiB` or `6GiB`) requests
      a GPU-backed headful browser in `us-east` (refused under a dollar limit
      because GPU browser pricing is not fixed by memory tier). `kiosk_mode`
      (boolean) hides Chrome toolbars. `viewport` (`{width, height,
      refresh_rate}`) sets the display size. `start_url` opens an initial
      `http` or `https` page. `profile` (`{id, name, save_changes}`) loads a
      saved Kernel browser profile. `proxy_id` or `proxy` (`{mode, id, name}`,
      where `mode` is `direct` or `default`) selects a Kernel proxy.
      `extensions` (array of `{id, name}`) loads Chrome extensions. `vaults`
      (array of `{id, name}`) attaches Kernel credential vaults. `fingerprint`
      (`{os}`, `linux` or `macos`) and `location` (`{locale, timezone}`)
      customize browser identity. `standby_idle_timeout_seconds` (10 to 300)
      pauses the browser into zero-cost standby after idle seconds.
      `start_replay` (boolean) starts recording at creation (refused under zero
      data retention with 400 `zdr_feature_refused`). `pool` (with optional
      `acquire_timeout_seconds`, 1 to 300) acquires a pre-warmed browser from a
      Kernel browser pool and releases it on delete. `region` pins `us-east`,
      `us-west`, `eu-west` or `ap-southeast`. `chrome_policy` passes Chrome
      enterprise policy keys.
    - `offstage`: `session`, `headless` (the default, fast warm macOS slot) or
      `gui` (logged-in macOS desktop session). `idle_timeout_seconds`, 60 to 82800,
      stops the machine after that many idle seconds. `record` (boolean, `gui`
      sessions only, defaults to false): when true, lets Offstage record desktop
      screenshots for session review. `true` under zero data retention returns 400
      `zdr_feature_refused`.
    - `starsling` takes no machine create options.
    - `digitalocean`: `vpc_uuid` (UUID of the dedicated isolated VPC; required unless pinned on the stored credential),
    `firewall_id` (optional UUID of a prebound deny-inbound firewall verified at preflight), `region` (DigitalOcean
    region slug such as `nyc3`, `sfo3`, `tor1`, `ams3`, `sgp1`, `lon1`, `fra1`, `blr1`, `syd1`, `atl1`), `size`
    (optional explicit Droplet size slug such as `s-2vcpu-4gb`, `s-4vcpu-8gb`, `s-8vcpu-16gb`, `gpu-h100x1-80gb`,
    `gpu-l40sx1-48gb`), and `image_id` (optional approved immutable DigitalOcean image ID or slug). Droplets always
    launch with `public_networking: false` and never fall back to public networking.
    - `boxd`: `region`, `fra` (Frankfurt, the default) or `nyc` (New York).
      `auto_suspend_timeout_seconds` (integer >= 0, default 0 for off) sets
      standby timeout in seconds. `auto_hibernate_timeout_seconds` (integer >= 0)
      sets idle hibernation timeout in seconds (0 disables auto-hibernate).
      `idle_ignore_outbound` (boolean) counts only inbound connections as activity
      for idle timers.
    - `byoc`: `node_id` (pin one enrolled node owned by the caller), `tags`
      (array of owner-pinned node tags required), `min_gpu_vram_gb` (integer
      minimum usable GiB per GPU, requires a GPU request), and `mode` (`owned_only`, the default, or
      `owned_first` for explicit pre-start overflow to later providers in
      `provider.order`).
    - `aws`: `instance_type` (optional explicit EC2 Linux CPU or GPU instance type
      such as `t3.small`, `t3.medium`, `c7i.large`, `c7i.xlarge`, `c7i.2xlarge`,
      `m7i.2xlarge`, `c7i.4xlarge`, `c7i.8xlarge`, `g6.xlarge`, `g6.12xlarge`,
      `g5.xlarge`, `g5.12xlarge`, `g6e.xlarge`, `p5.48xlarge`), `ami_id` (optional
      approved AMI ID `ami-...`; overrides credential default when credential does
      not pin one), `region` (must match the region pinned on the stored credential),
      `subnet_id` (must match the private subnet pinned on the stored credential),
      `security_group_id` (must match the deny-inbound security group pinned on the
      stored credential), and `key_name` (optional EC2 key pair name). Instances
      always launch private-only with IMDSv2 enforced (hop limit 1), encrypted gp3
      root EBS volumes deleted on termination, and shutdown behavior terminate.
    - `gcp`: `machine_type` (optional explicit GCE Linux CPU or GPU machine type
      such as `e2-small`, `e2-medium`, `n2-standard-2`, `c3-standard-4`,
      `n2-standard-8`, `c3-standard-8`, `n2-standard-16`, `n2-standard-32`,
      `g2-standard-4`, `g2-standard-48`, `a2-highgpu-1g`, `a2-highgpu-4g`,
      `a3-highgpu-1g`, `a3-highgpu-8g`), `source_image` (optional approved GCE
      Linux image path `projects/<project>/global/images/...`), `zone` (must match
      the zone or region pinned on the stored credential), `region` (must match the
      region pinned on the stored credential), `subnetwork` (must match the
      subnetwork pinned on the stored credential), and `network_tag` (optional
      network tag). Instances launch with private NICs by default, encrypted
      auto-delete boot disks, `block-project-ssh-keys: "true"`, zero guest default
      service account, and a `maxRunDuration` delete backstop.
    - `runpod`: `gpu_type_id` (optional explicit RunPod Secure Cloud GPU type ID
      such as `NVIDIA GeForce RTX 4090`, `NVIDIA L4`, `NVIDIA A40`, `NVIDIA L40S`,
      `NVIDIA A100 80GB PCIe`, or `NVIDIA H100 80GB HBM3`), `cpu_flavor_id`
      (optional explicit RunPod Secure Cloud CPU flavor ID such as `cpu3c` or
      `cpu3g`), `min_vram_gb` (optional minimum per-GPU VRAM in GiB), and
      `data_center_id` (optional Secure Cloud datacenter ID such as `us-tx-3` or
      `eu-ro-1`). New Runpod machines are suspended while Meadow qualifies the
      Runpod v2 API, so these options take effect only when placement reopens.
      Pods launch on RunPod Secure Cloud (`cloud: "SECURE"`) with one ephemeral
      container disk, deleted on teardown.
    - `lambda`: optional `region` and `instance_type` strings restrict selection to a Lambda Cloud region and instance
    type. The type must match the requested GPU and count.
    - `beam`: `pool`, the name of a Beam compute pool in the token's workspace
      (1 to 63 letters, digits, dots, hyphens or underscores, starting with a
      letter or digit). Omit it for serverless capacity. To restrict a machine
      to your hardware, use `"provider":{"only":["beam"],"options":{"beam":{"pool":"training"}}}`.
      Meadow does not reserve nodes or manage pool leases.

    These options are off for a new account. While one is off, a create whose
    route holds the provider it is set for returns 403 `feature_disabled`, also
    when the option is a project default. Meadow turns them on on request.

    - `modal.readiness_probe`: keeps the machine `creating` until a check passes,
      so `running` means your service is up. `{"tcp_port": 8000}` waits for the
      port (1 to 65535) to accept connections. `{"exec": ["test", "-f",
      "/tmp/ready"]}` waits for the command to exit 0: 1 to 32 non-empty
      arguments, at most 4096 bytes in all. Send one of the two. `interval_ms`,
      100 to 60000 (default 100), sets how often Modal checks. A probe that has
      not passed when the create timeout ends fails the create.
    - `daytona.outbound_proxy_url`: sends the machine's HTTP and HTTPS traffic
      through your proxy, such as `http://user:pass@proxy.example.com:3128`.
      Daytona sets `HTTP_PROXY` and `HTTPS_PROXY` in the machine to its own
      egress proxy, which forwards to yours, so only clients that read them use
      it. `http` or `https`, a host and an optional port, with no path or query.
      An `https` proxy must be given by IP address. A private, loopback,
      link-local or metadata address returns 400, and so does a host name that
      resolves to one at create. The URL may hold a password, so Meadow never
      logs it or repeats it in an error, and it cannot be a project default
      (400): send it on each create.
    - `e2b.paused_retention_seconds`: how long E2B keeps the machine while it is
      paused, from 3600 to 3153600000 seconds, or `null` for no limit.
    - `boat.monitoring` (boolean): Boat keeps every command's stdout and stderr,
      the process list and CPU and memory samples of the machine for 7 days, in
      your Boat account. Off when left out. `true` under zero data retention
      returns 400 `zdr_feature_refused`.
    - `boat.fail_fast` (boolean): Boat refuses the create at once when no machine
      is ready, instead of waiting for one, so the route moves on sooner.

    Native provider extras, behind the feature flag `sandbox-native-extras-v2` (off
    by default; while it is off a create that sends one returns 403
    `feature_disabled`):

    - `blaxel.proxy_bypass`: up to 32 host names (`api.example.com`) or domains
      (`.example.com`) the machine reaches outside Blaxel's proxy, which Blaxel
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
      commands Blaxel runs in the machine on a five-field cron schedule. Needs
      `capabilities: ["always_on"]`, so every run is inside the machine's renewing
      spend hold, or the create returns 400. Not allowed as a project default.
    - `modal.connect_token_metadata`: an object of up to 16 non-secret string
      values, under 512 bytes as JSON. Modal puts it in every port link Meadow
      makes for the machine and sends it to the server in the machine as the
      `X-Verified-User-Data` header. Anyone with a port link can read it, so a key
      name or value that looks like a credential returns 400.
    - `vercel.firewall_rules`: up to 32 rules `{domain, match, response}` that
      answer matching requests from the machine with a direct response
      (`status_code`, `headers`, `body`, `content_type`; `content_type` is required
      with `body`). `match` takes `path`, `method`, `query_string` and `headers`.
      A path, query string value or header value matches by `exact` or
      `starts_with`, and a query string or header key by its exact name. Vercel has
      no regex matcher, so `regex` returns 400 with code `unsupported`.
      Forwarding a request to a URL is not offered. A machine created with rules
      cannot change its network rules later.
    - `boat.share_code`: a Boat snapshot share code (`bsh_...`) another Boat
      account made. The machine starts from that account's saved snapshot and is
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
    in a project's `routing.machines.options`.

    - `modal.secrets`: an array of Modal Secret names in the key's environment.
      Modal sets each Secret's keys as environment variables, so code in the
      machine can read the values.
    - `daytona.secrets`: an object from environment variable to Daytona
      organization secret name, such as `{"OPENAI_API_KEY": "openai"}`. Daytona
      sets the variable to a placeholder and its proxy puts the value into HTTPS
      request headers sent to the secret's allowed hosts, so the value never
      enters the machine. A variable may not start with `MEADOW_` or also be set
      in `env`.
    - `e2b.secrets` (also behind `sandbox-egress-secrets-extras`): 1 to 10
      objects `{name, header, hosts}`, each naming a secret already stored in the
      key's E2B project, such as `{"name": "openai", "header": "Authorization",
      "hosts": ["api.openai.com"]}`. E2B's proxy sets `header` to the secret's
      value on HTTPS requests to `hosts`, outside the machine, so the secret holds
      the whole header value, such as `Bearer <token>`. A name is 1 to 64 of
      lowercase letters, digits, `.`, `_` and `-`, and may not end in `-es` and a
      number, the form Meadow uses for its own E2B secrets. `header` and `hosts`
      follow the rules of an egress secret. Returns 400 with `network.block_all`,
      with `allow_cidrs` and no `allow_domains`, when `allow_domains` leaves out a
      host, and when two secrets set one header on one host. E2B sends the request
      without the header when the name does not exist.
    - `offstage.secrets`: 1 to 16 Offstage team secret names in the key's team.
      Offstage makes them available to the machine at start: generic file secrets
      are written under `$OFFSTAGE_SECRETS_DIR` (not as environment variables), and
      typed secrets are configured according to their Offstage secret kind.

    `e2b.mcp`, behind the feature flag `e2b-mcp-gateway` (off by default; while
    it is off a create that sends it returns 403 `feature_disabled`): third-party
    MCP servers for E2B's MCP gateway, as an object from server name to its
    configuration, such as `{"exa": {"apiKey": {"secret": "exa-key"}}}`. The
    create asks for the `mcp_gateway` capability, so it runs on E2B only, from
    E2B's `mcp-gateway` template: leave `image`, `image_id` and `snapshot_id`
    out. The create asks for 2 vCPUs and 512 MiB: one that leaves
    `resources.cpu` or `resources.memory_mb` out gets that request, and one that
    sends another size returns 400 with `param` `resources`. E2B runs the
    template at 4 vCPUs and 8192 MiB, and the machine's `resources` show the
    size E2B granted.
    At most 10 servers of 10 fields each. Each field is one of:

    - `{"secret": "<name>"}`: a stored MCP secret (`PUT /v1/mcp-secrets/{name}`)
      bound to this server and field. An API key needs the `egress_secrets`
      scope and the secret's `keys_may_use`. The create runs on the E2B key the
      secret is bound to.
    - A string: an inline key. Only a synchronous create of one machine
      (`?wait=true`, no `count`) takes one, and Meadow keeps it only in that
      request's memory until the one E2B call that uses it. An async create
      with one returns 400. Meadow never stores it, logs it or keeps it in an
      `Idempotency-Key` record. If the wait ends before Meadow calls E2B, or
      the call must be made again, the create fails: create again.

    The gateway runs in the machine, so code in the machine can read the keys.
    `GET /v1/machines/{machine_id}` shows only the server names, in
    `mcp_servers`. `POST /v1/machines/{machine_id}/mcp/token` returns the
    gateway's URL and token. Not allowed in a project's
    `routing.machines.options`.

    Any other key returns 400, whichever provider would have served the request.
    The same check runs when a project is created or patched with
    `routing.machines.options`, and that 400 names the project field. A setting
    that Meadow controls itself, such as the name, image, timeouts, or network
    rules, cannot be set here.

    """

    additional_properties: dict[str, MachineRoutingOptionsAdditionalProperty] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = prop.to_dict()

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.machine_routing_options_additional_property import MachineRoutingOptionsAdditionalProperty  # noqa: PLC0415

        d = dict(src_dict)
        machine_routing_options = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = MachineRoutingOptionsAdditionalProperty.from_dict(prop_dict)

            additional_properties[prop_name] = additional_property

        machine_routing_options.additional_properties = additional_properties
        return machine_routing_options

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> MachineRoutingOptionsAdditionalProperty:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: MachineRoutingOptionsAdditionalProperty) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
