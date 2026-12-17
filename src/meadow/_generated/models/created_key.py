from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.key_allowed_machine_provider import KeyAllowedMachineProvider
from ..models.key_allowed_provider import KeyAllowedProvider
from ..models.key_create_tool_hold import KeyCreateToolHold
from ..models.key_limit_action import KeyLimitAction
from ..models.key_limit_reset import KeyLimitReset
from ..models.key_machine_scope import KeyMachineScope
from ..models.key_scope import KeyScope
from ..models.key_source import KeySource
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.key_features import KeyFeatures
    from ..models.zdr_stored_objects import ZDRStoredObjects


T = TypeVar("T", bound="CreatedKey")


@_attrs_define
class CreatedKey:
    """
    Attributes:
        project_id (str): The project the key belongs to. It can be any project of the account. A key read back after
            its project was deleted still names that project, and is revoked.
        id (str): The key id (`key_...`). Use it to read, update or revoke the key. It is not the secret.
        created_at (datetime.datetime): When the key was minted.
        name (str | Unset): A label for people, at most 128 characters after trimming. Absent from responses when not
            given or only spaces.
        scopes (list[KeyScope] | Unset): What the key may do. `models` covers model calls. `machines` covers
            machines, images, and build contexts. `admin` covers projects, keys, and
            provider keys. `egress_secrets` lets the key name the project's egress
            secrets in a machine create. `machine_secrets` lets the key name or attach
            the project's machine secrets. `workload_identity` lets the key ask for a
            workload identity token in a machine create. When left out, the new key gets
            the minting key's scopes among `models` and `machines`. It gets `admin`,
            `egress_secrets`, `machine_secrets` or `workload_identity` only when this
            names it. Must not be empty.
        allowed_models (list[str] | Unset): Model ids the key may call. Left out, the key may call any model. An empty
            list returns 400: leave the field out instead. Absent from responses when
            not set.

            Matching is exact and case-sensitive, after Meadow reads the id the way a
            request's `model` is read. A plain id such as `claude-haiku-5-5` allows that
            model on every provider that serves it. A provider alias counts as the model it
            names (`claude-haiku-4-5` and `claude-haiku-4-5-20251001` are one model), and
            a leading `meadow/` is dropped. A prefixed id such as
            `anthropic/claude-haiku-5-5` allows the model on that provider only. A
            prefix Meadow does not know returns 400.

            The list is checked against the model the request names, before any provider
            is called. When the provider answers with another snapshot or reroutes the
            model, the call is served and the usage record's `served_model` shows what
            answered.

            A key minted by a key with `allowed_models` must name models from that list.
            A key is also held by the `allowed_models` of every key above it, at the
            moment of each call.
        allowed_providers (list[KeyAllowedProvider] | Unset): The model providers the key's calls may be routed to. Left
            out, any. An
            empty list returns 400. Absent from responses when not set. OpenRouter
            guardrails use the same name.

            It applies to every attempt of a call: the default route, `provider.order`,
            `provider.only`, a prefixed model id, the fallback models in `models` and
            each fallback to the next provider. A call whose route keeps no provider on
            the list returns 403 `key_provider_access_denied` before any provider is
            called. `GET /v1/models` lists only these providers. The name is the
            Meadow provider whose stored key pays for the call: with `openrouter` on the
            list, OpenRouter still picks its own upstream.

            A key minted by a key with `allowed_providers` must name providers from the
            minting key's list. A key is also held by the `allowed_providers` of every
            key above it, at the moment of each call.
        allowed_machine_providers (list[KeyAllowedMachineProvider] | Unset): The machine providers the key may create
            machines and build images on.
            Left out, any. An empty list returns 400. Absent from responses when not
            set. It applies to the create, its failover to the next provider, and
            `build_on`. A create whose route keeps no provider on the list returns 403
            `key_provider_access_denied`. The key cannot act on an existing machine at
            a provider off the list either: exec, files, ports, SSH and the other calls
            that reach the provider return 403 `key_provider_access_denied`. Reading,
            listing and deleting the machine stay allowed.

            A key minted by a key with `allowed_machine_providers` must name providers
            from the minting key's list. A key is also held by the list of every key
            above it. A key made for a machine with `model_access` or `machine_access`
            gets the creating key's lists.
        allowed_gpus (list[str] | Unset): The GPU types the key may request on GPU machines, normalized to canonical
            upper case names such as `H100` or `A100-80GB`. Left out, any GPU type is
            allowed. An empty list returns 400. CPU-only machines are unaffected.
            Requesting a GPU type outside the list returns 403 `key_gpu_not_allowed`
            before any provider is called.

            A key minted by a key with `allowed_gpus` must name a subset of the
            minting key's list. A key is also held by the `allowed_gpus` list of every
            key above it.
        max_gpu_hours (float | None | Unset): The most GPU-hours the key and keys minted from it may use in one period
            (`limit_reset` applies when set, or lifetime when null). Null or left out
            means no GPU-hour cap. Stored internally as exact integer GPU-seconds
            (`gpu_count * duration_seconds`).

            Before a GPU machine is created, extended, resumed or renewed for an
            always-on window, Meadow atomically reserves GPU-seconds against this key
            and every ancestor key. Requests that do not fit return 402
            `key_gpu_limit_exceeded` before any provider is called. CPU-only machines
            consume zero GPU-hours. Failed creates release 100% of held GPU-seconds,
            and ended machines settle actual elapsed GPU-seconds through confirmed
            cleanup.

            A minted key does not need its own `max_gpu_hours`: it still counts
            against every ancestor key's cap. When set, it cannot be higher than the
            lowest `max_gpu_hours` of the keys above it (403 `key_grant_exceeds_parent`).
        expires_at (datetime.datetime | None | Unset): When the key stops working. Must be in the future. Null or left
            out means it does not expire.
        max_requests (int | None | Unset): The most model requests the key may make in one period: its whole life, or
            each day, week or month when `limit_reset` is set. Null or left out means no limit.
        max_tokens (int | None | Unset): The most model tokens, input plus output, the key may use in one period. Null
            or left out means no limit. A request on a key with this limit that sends no output cap reserves the model's
            largest output. The check uses an estimate, so one call can pass the limit before later calls are refused.
        limit (float | None | Unset): The most US dollars the key may spend in one period: its whole life, or
            each day, week or month when `limit_reset` is set. The name and the unit
            are OpenRouter's `limit`. Null or left out means no dollar limit.

            Send a plain JSON number, at least 0 and below 10^12, with at most 12
            decimal places. Meadow reads the digits as written and never through a
            binary float, so `0.1` is one tenth exactly. A value with more decimal
            places returns 400.

            It counts the spend of this key and of every key minted from it, at list
            price: model calls and machines. A machine create holds the most the
            machine can cost, its list rate for `timeout_seconds` plus the create
            allowance, and is refused with 402 `key_spend_limit_exceeded` before any
            provider is called when that does not fit. When the machine ends the hold is
            released and the key is charged what it cost: the provider's own figure, or
            the list rate times the seconds it ran until the provider reports one. Once
            it is spent, new
            model calls and new machine creates are refused. Before a model call Meadow reserves the most the call can
            cost (its estimated tokens at the model's highest price) and refuses the
            call with 402 `key_spend_limit_exceeded` when that does not fit. After the
            call it charges what the call cost. One call can end above the limit, and
            every later call is refused until the limit resets or is raised. For
            machines the limit counts as spent from the first model call it refuses
            with 402, also while `usage` is below `limit`: machine creates are then
            refused until the limit resets or is raised above what it was at that
            refusal.

            A model request with no output cap under this limit holds the model's
            largest output. A key with this limit can only call models Meadow holds a price for at
            the provider that serves them: a route that includes any other provider
            returns 403 `key_spend_price_unknown`. A machine provider with no list
            price for the size asked is left out of the route, and a create with no
            priced provider left returns the same 403. A macOS create returns it too
            while no Daytona bill has confirmed what a machine on a reserved Mac
            costs while it runs. See the Spend limits guide.

            A minted key does not need a `limit` of its own. It spends from what the
            keys above it have left. When it has one, it cannot be higher than the
            minting key's.

            `limit` is the combined cap over model calls and machines. `model_limit`
            and `machine_limit` cap each kind of spend on its own, inside `limit`.
        model_limit (float | None | Unset): The most US dollars the key may spend on model calls in one period, on
            top of `limit`. It shares `limit_reset` with `limit`. Written as `limit`
            is. Null or left out means no model cap of its own.

            It counts the model calls of this key and of every key minted from it.
            Machines never count against it. A model call must fit both `limit`
            and `model_limit`: Meadow checks `limit` first, then `model_limit`, and
            refuses with 402 `key_model_spend_limit_exceeded` (`param`
            `model_limit`) when only this cap has no room. Running machines keep
            running when it is spent, and `limit_action` never acts on it. A key
            with only `model_limit` gets 403 `key_spend_price_unknown` for a model
            route with no price, but never for a machine shape.

            When `limit` is set too, `model_limit` cannot be higher than `limit`
            (400). A minted key's `model_limit` cannot be higher than the minting
            key's `limit` or `model_limit`, whichever is lower.
        machine_limit (float | None | Unset): The most US dollars the key may spend on machines in one period, on top
            of `limit`. It shares `limit_reset` with `limit`. Written as `limit` is.
            Null or left out means no machine cap of its own.

            It counts the machines of this key and of every key minted from it.
            Model calls never count against it. A machine create, resume, extend or
            resize holds against both `limit` and `machine_limit`: Meadow checks
            `limit` first, then `machine_limit`, and refuses with 402
            `key_machine_spend_limit_exceeded` (`param` `machine_limit`) when only
            this cap has no room. Model calls keep working when it is spent.
            `limit_action` acts when it is spent, as for `limit`. A key with only
            `machine_limit` gets 403 `key_spend_price_unknown` for a machine shape
            with no price, but never for a model call.

            When `limit` is set too, `machine_limit` cannot be higher than `limit`
            (400). A minted key's `machine_limit` cannot be higher than the minting
            key's `limit` or `machine_limit`, whichever is lower.
        limit_action (KeyLimitAction | None | Unset): What happens to running machines when this key's `limit` is spent.
            The
            `limit` counts model calls and ended machines, so both can spend it. Null
            or left out, the default, leaves them running: only new machines and
            model calls are refused. `stop_machines` deletes every live machine
            made with this key or with a key minted from it, within about a minute
            of the `limit` being spent or of the first model call this key's `limit`
            refuses with 402, also while `usage` is below `limit`. `pause_machines`
            pauses running machines whose provider supports native pause and has a
            known paused storage rate in the price table, sets a 72 hour auto-delete
            deadline (`paused_delete_at`) so paused disk spend stays bounded, and
            falls back to deleting machines that cannot be paused (emitting
            `machine.stopped_at_limit`). Resuming a paused machine on a spent key is
            refused with 402 `key_spend_limit_exceeded` until the limit is raised or
            the period resets, and places a fresh running spend hold first.

            One 402 refusal is enough, also one for a single request with a large
            output cap. Stopped machines are not restarted when the limit resets or
            is raised. `stop_machines` uses the normal delete (`DELETE
            /v1/machines/{machine_id}`): the machine ends as `terminated`, its
            `machine.terminated` webhook event is sent, and work in it is lost.

            It acts only on the `limit` and `machine_limit` of the key it is set on,
            never on `model_limit`: a spent `model_limit` leaves machines running. A
            spent `machine_limit` acts as a spent `limit` does. No reference product
            stops or pauses running compute at a budget, so the name is Meadow's, in
            the `limit_` family.
        max_machines (int | None | Unset): The most machines that may be alive at once among those made by this key
            and by every key minted from it. Null or left out means no cap. A machine
            counts while it is `creating`, `running` or `terminating`, and while it is
            `failed` with a provider machine Meadow has not yet confirmed deleted. The
            count and the create are one database transaction, so two creates sent
            together cannot both take the last place. A create past the cap returns
            403 `key_machine_limit_exceeded`. It counts machines, not dollars.
        default_output_cap (int | None | Unset): The output token cap Meadow sends on a model call made with this key
            when
            the call sets none: `max_output_tokens` on Responses, and
            `max_completion_tokens` on Chat Completions (`max_tokens` to `deepseek`,
            `mistral` and `arcee`, which document only that field). A Chat Completions call converted to
            Messages gets it as `max_tokens`. A call that sets its own cap is sent
            unchanged, also when its cap is larger. Messages calls already require
            `max_tokens`, and Gemini route calls get no default cap. A model stops
            writing at the cap, so a cap set too low cuts long answers short.

            On a key with a `limit` or `max_tokens`, a call that gets this cap holds
            the price of the cap instead of the model's largest output when every
            provider in its route documents that the cap counts every output token it
            bills: `openai`, `azure` (not a deployment pinned by name), and Anthropic Messages after a conversion
            (`anthropic`, `bedrock`, `vertex`). Any other provider in the route, such
            as `xai`, whose cap leaves out reasoning tokens, or `openrouter`, keeps
            the largest-output hold, and the cap is still sent. A call that is
            cancelled after it is sent is charged its hold, so the cap also bounds
            that charge.

            It wins over the project's `default_output_cap`. It is not passed down: a
            key minted from this one gets the value sent when it is minted, or none.
            Null or left out, the default, sends the call unchanged, or with the
            project's cap.
        max_egress_gb (float | None | Unset): The most data, in GB (10^9 bytes), one machine made with this key may send
            out. Meadow checks it at each reading of the machine's network counters,
            about once a minute. When a machine reaches it, Meadow blocks the
            machine's outbound network, or ends the machine where the provider cannot
            block it, and sends the `machine.egress_cap_reached` event.
            `network_usage.egress_cap` on the machine says which. A machine sends what it
            sends between two readings, so it can end above the cap.

            It wins over the project's `max_egress_gb`, higher or lower. A key minted
            from this one is held to it too: the lowest `max_egress_gb` on the key and
            the keys above it applies, so a minted key's own value can only lower it.
            A key held to a `max_egress_gb` gets 403 `key_grant_exceeds_parent` when
            it mints a key with a higher one; leaving it out is allowed. Such a key
            cannot remove or raise its own `max_egress_gb`, and a key with its own
            cannot change, rotate or revoke keys outside the keys below it.
            Once a machine reaches it, a change to the machine's `network` returns 409.
            It acts only on a machine whose provider configuration
            measures network use (`network_usage` in `GET /v1/providers`), and only
            while the feature `sandbox-egress-cap` is on for the account (`features`
            on `GET /v1/key`); until then it is stored and does nothing. Null or left out, the default, sets no cap, or
            uses the project's.
        tool_hold (KeyCreateToolHold | Unset): How a dollar limit holds for server tools (web search, web fetch, code
            execution, grounding) on this key's model calls. It matters only while a
            `limit` applies to the key, on it or on a key above it.

            `strict`, the default: each tool use holds one context window of the model
            that serves, and a tool Meadow cannot bound is refused with 403
            `key_spend_tool_unbounded`. The limit is hard for model tokens and for
            server tools.

            `estimated`: each tool use holds an estimate, and those tools are admitted.
            The limit is hard for model tokens and advisory for server tools. A call can
            cost more than it held, and it is charged in full. Calls in flight together
            can pass what is left of the limit. There is no promised maximum overage.
            Once the limit is spent, the next call is refused.

            Only an owner or admin, or a key with the `admin` scope other than this key,
            may set `estimated`, on the key that carries the `limit`. It returns 409
            `tool_hold_strict_above` when a key above this one has a `limit` and
            `strict`, or a budget with `hard_limit` covers the key (its project's budget
            or the account's budget). A key minted from this one takes its value and
            can set `strict`; it can set `estimated` only under the same rules. A request
            cannot change it. Left out, the new key takes the minting key's value, or
            `strict`. A key minted with `estimated`, sent or taken from the minting key,
            writes the audit entry `api_key.tool_hold_changed`. See the Spend limits
            guide, Server tools.
        machine_scope (KeyMachineScope | None | Unset): `own` limits the key to the machines it creates and the machines
            the
            keys minted from it create, with their snapshots, and to the volumes those
            keys create. Every other machine, snapshot and volume of the project
            answers 404 to the key, as if it did not exist, and lists leave it out.
            A fork or a restore from a snapshot belongs to the key that makes it.

            A key minted from an `own` key is `own` too, whatever the request says,
            and sees only its own machines, not those of the key above it. A key
            Meadow puts in a machine for `machine_access` is `own` while the feature
            `sandbox-scoped-keys` is on for the account. Null or left out, the
            default, keeps today's access: every machine of the project. It cannot
            be changed after the key is minted.

            Off by default behind the feature `sandbox-scoped-keys` (`features` on
            `GET /v1/key`): sending `own` while it is off answers 403
            `feature_disabled`.
        zdr (bool | Unset): Zero data retention (ZDR) for every model call made with this key and with
            every key minted from it, including a key Meadow puts in a machine for
            `model_access`. Meadow keeps no request or response content; it keeps the
            metadata listed in the data retention guide. Your provider's retention is set
            by your account with that provider. A ZDR call goes only to a provider key
            that is eligible under ZDR, and answers 422 `no_provider_meets_zdr` when none
            is.

            A key minted from a ZDR key is ZDR whatever the request says, and a key under a
            key that turns ZDR on later becomes ZDR too (`zdr_inherited`). Only an owner, or
            a key with the `admin` scope, may set it (403 `role_not_allowed`). ZDR narrows
            downward only (403 `zdr_change_refused`): a key under ZDR cannot set `zdr` false
            anywhere, a key changes `zdr` only on keys below it, and a key under a ZDR key or
            in a ZDR project cannot be given `zdr` false. Off by
            default behind the feature `zero-data-retention` (`features` on `GET /v1/key`):
            sending it while the feature is off answers 403 `feature_disabled`. Turning it
            on deletes nothing: the answer to `PATCH /v1/keys/{key_id}` with `zdr: true`
            holds `zdr_stored_objects`, the objects stored at providers that Meadow records
            for the key's project.
             Default: False.
        spend_headers (bool | Unset): When true, served model responses made with this key (including specialized
            and token-count routes) include its own spend-visibility headers whenever
            spend tracking is active (this key or an ancestor key has a `limit`, or a
            hard budget covers the project or account): `x-meadow-key-usage-usd`, and
            when this key itself has a `limit`, `x-meadow-key-limit-usd` and
            `x-meadow-key-limit-remaining-usd` (room left after subtracting open holds),
            listed in `Access-Control-Expose-Headers`. Omitted on unlimited keys with no
            hard budget rather than reporting `0`. A child key never receives a parent
            key's limit or usage or a project or account budget. Off by default and not
            inherited by minted keys.
             Default: False.
        limit_reset (KeyLimitReset | None | Unset): When the key's `max_requests`, `max_tokens` and `limit` counters go
            back to zero. The
            name, the values and the clock are OpenRouter's `limit_reset`: `daily` resets
            at midnight UTC, `weekly` on Monday at midnight UTC (weeks run Monday to
            Sunday), `monthly` on the first of the month at midnight UTC. Null or left
            out means no reset: the limits cover the key's whole life. One value covers
            every limit of the key.

            A minted key does not inherit `limit_reset`. It gets the value sent when it
            is minted, or none. Its `max_requests` and `max_tokens` still cannot be
            larger numbers than the minting key's, whatever the two reset periods are.
            Its usage counts against the minting key and every key above it, each in
            that key's own period, so a child's reset never lifts a limit above it.

            A call reserved before a boundary and finished after it is charged to the
            new period.
        account_id (str | Unset): Only on `GET /v1/key`: the id of the key's account (`acc_...`). Feature flags
            target it as `account_id`, and the key's `project_id` as `project_id`.
        project_allow_public_ports (bool | Unset): Only on `GET /v1/key` for the machines scope. Whether the current
            project permits public ports. The public ports feature must also be on.
        project_routing_locked (bool | Unset): Only on `GET /v1/key` for the machines scope. When true, inherit project
            routing and omit provider overrides.
        features (KeyFeatures | Unset): Only on `GET /v1/key`: every feature flag and whether it is on for this
            key's account and project, keyed by flag key, such as `sandboxes-create`
            or `provider-e2b`. A route whose flag is off answers 403
            `feature_disabled`. The same map a signed-in person gets from
            `GET /v1/me`.
        last4 (str | Unset): The last four characters of the secret.
        zdr_inherited (bool | Unset): True when a key above this one has `zdr` on, so this key's model calls are ZDR
            whatever its own `zdr` says.
        zdr_stored_objects (ZDRStoredObjects | Unset): How many objects stored at providers Meadow records for a
            project, by type.
            Turning zero data retention on deletes none of them, and they stay at the
            provider until you delete them. Under ZDR you can still list them (files,
            batches, message batches, cached contents), read their records, cancel them and
            delete them, each with the provider key that made it. Each type counts only the
            objects a route can still reach. Objects Meadow never recorded are not counted;
            remove them in the provider's console.
             Example: {'files': 2, 'batches': 1, 'message_batches': 0, 'cached_contents': 1, 'responses': 4, 'interactions':
            0, 'unreachable': 0}.
        tool_hold_effect (str | Unset): One plain sentence that says how a dollar limit holds for server tools on
            this key's calls now. With `estimated` in effect it says that the limit is
            hard for model tokens and advisory for server tools, that calls in flight
            together can pass what is left, and that there is no promised maximum
            overage. With `estimated` set but a key above with a `limit` and `strict`,
            or a budget with `hard_limit`, it says that tools are held strictly.
        disabled (bool | Unset): True when the key was switched off with `PATCH /v1/keys/{key_id}`. A
            disabled key and the keys minted from it are refused with 401.
        requests_used (int | Unset): Model requests counted against this key in its current period (its whole
            life when `limit_reset` is null). It includes the requests of every key
            minted from this one, at any depth.

            A key with a `max_requests` or `max_tokens`, on itself or on a key above
            it, is counted as each call is admitted. A key with no limit anywhere in
            its chain is counted from the usage records instead (`GET /v1/usage`):
            calls that were served. Today and yesterday (UTC) are read from the
            single records, a few seconds behind. Earlier days are read from the
            daily totals Meadow keeps.
        tokens_used (int | Unset): Tokens charged to this key in its current period, counted like
            `requests_used`. For a key with no limit in its chain it is the input
            plus output tokens of the usage records, estimates included.
        usage (float | None | Unset): US dollars charged to this key in its current period, the keys minted
            from it included. The name is OpenRouter's `usage`. Null when neither
            this key nor a key above it has a `limit`, `model_limit` or
            `machine_limit`: Meadow counts dollars against a key only while one of
            them applies to it, and `GET /v1/usage` has the spend of any key.

            It is the number the limit is checked against. A call whose cost could
            not be computed is charged its reserved estimate here and has no cost in
            `GET /v1/usage`, so this can be higher than the sum of the usage records.
        limit_remaining (float | None | Unset): What the key can still spend: the least of `limit` minus `usage` over
            this key and every key above it, never below 0. The name is OpenRouter's
            `limit_remaining`. Null when none of them has a `limit`. Dollars held by
            calls in flight are not subtracted, so a call can be refused while this
            is above 0.
        limit_reserved (float | None | Unset): US dollars currently held by open model reservations and open machine
            holds against this key's own `limit` (including open holds from keys
            minted under it). Null when this key itself has no `limit`.
        limit_available (float | None | Unset): Room available for a new hold on this key's own `limit`, in US dollars:
            `limit` minus this key's own settled `usage` minus `limit_reserved`,
            clamped at 0. Null when this key itself has no `limit`. Never reflects
            an ancestor key's limit or open holds.
        model_usage (float | None | Unset): US dollars of model calls charged to this key in its current period,
            the keys minted from it included. Null when `usage` is null.
            `usage` is always `model_usage` plus `machine_usage`.
        model_limit_remaining (float | None | Unset): The least of `model_limit` minus `model_usage` over this key and
            every
            key above it, never below 0. Null when none of them has a
            `model_limit`. It does not look at `limit`, which can stop a call
            first.
        model_limit_reserved (float | None | Unset): US dollars held by open model reservations against this key's own
            `model_limit`, the keys minted from it included. Machine holds never
            count here. Null when this key itself has no `model_limit`.
        model_limit_available (float | None | Unset): Room for a new model hold on this key's own `model_limit`, in US
            dollars: `model_limit` minus `model_usage` minus
            `model_limit_reserved`, never below 0. Null when this key itself has
            no `model_limit`.
        machine_usage (float | None | Unset): US dollars of machines charged to this key in its current period, the
            keys minted from it included. Null when `usage` is null.
        machine_limit_remaining (float | None | Unset): The least of `machine_limit` minus `machine_usage` over this key
            and
            every key above it, never below 0. Null when none of them has a
            `machine_limit`. It does not look at `limit`, which can stop a create
            first.
        machine_limit_reserved (float | None | Unset): US dollars held by open machine holds against this key's own
            `machine_limit`, the keys minted from it included. Model reservations
            never count here. Null when this key itself has no `machine_limit`.
        machine_limit_available (float | None | Unset): Room for a new machine hold on this key's own `machine_limit`,
            in US
            dollars: `machine_limit` minus `machine_usage` minus
            `machine_limit_reserved`, never below 0. Null when this key itself has
            no `machine_limit`.
        gpu_hours_used (float | None | Unset): Settled GPU-hours charged to this key in its current period, including
            keys minted from it. Null when neither this key nor an ancestor key has
            `max_gpu_hours`.
        gpu_hours_held (float | None | Unset): GPU-hours currently held by open GPU machine holds against this key,
            including keys minted from it. Null when neither this key nor an
            ancestor key has `max_gpu_hours`.
        requests_remaining (int | None | Unset): `max_requests` minus `requests_used`, never below 0. Null when the key
            has
            no `max_requests`. It does not look at the keys above this one, whose own
            limits can stop a call first.
        tokens_remaining (int | None | Unset): `max_tokens` minus `tokens_used`, never below 0. Null when the key has no
            `max_tokens`. Tokens held by calls in flight are not subtracted, so a call
            can be refused while this is above 0.
        last_used_at (datetime.datetime | None | Unset): When this key last authenticated a call of any kind (a model
            call, a
            machine call, a key or project call), or when a model call was last
            counted against it or a key below it, whichever is later. It is written
            at most once a minute for each key, so it can be up to a minute behind.
            The write runs beside the call and lands up to 2 seconds after it.
            Null for a key that was never used. Reading a key with itself
            (`GET /v1/key`) is a use of that key, and that same call can still
            show the earlier value.
        limit_reset_at (datetime.datetime | None | Unset): The next time the counters reset, in UTC. Null when
            `limit_reset` is null.
            OpenRouter returns no such field. It is here so that you need not compute
            the boundary.
        parent_key_id (None | str | Unset): The key that minted this one. Null for a key no other key minted, such as
            the first admin key. Follow it upward to see the tree: revoking a key
            revokes every key below it.
        revoked_at (datetime.datetime | None | Unset): When the key was revoked, by a revoke or by the delete of its
            project. Null while it is live.
        previous_secret_expires_at (datetime.datetime | None | Unset): When the secret replaced by `POST
            /v1/keys/{key_id}/rotate` stops working. Null when the key has one secret: it was never rotated, it was rotated
            with no grace period, or the grace period is over. The answer to `POST /v1/keys` leaves the field out: a new key
            has one secret.
        created_by_user_id (None | str | Unset): The signed-in person who minted this key in the dashboard. Null for a
            key
            another key minted. A person with the `member` role changes, rotates and
            revokes only the keys they minted, and reads every key.
        source (KeySource | Unset): How the key was minted: `api` for keys created through `POST /v1/keys` or
            bootstrap, and `playground` for ephemeral one-call keys minted by
            `POST /v1/playground/keys`. Set by the server and never changed by callers.
        secret (str | Unset): The key itself, starting with `mdw_`. Shown once.
    """

    project_id: str
    id: str
    created_at: datetime.datetime
    name: str | Unset = UNSET
    scopes: list[KeyScope] | Unset = UNSET
    allowed_models: list[str] | Unset = UNSET
    allowed_providers: list[KeyAllowedProvider] | Unset = UNSET
    allowed_machine_providers: list[KeyAllowedMachineProvider] | Unset = UNSET
    allowed_gpus: list[str] | Unset = UNSET
    max_gpu_hours: float | None | Unset = UNSET
    expires_at: datetime.datetime | None | Unset = UNSET
    max_requests: int | None | Unset = UNSET
    max_tokens: int | None | Unset = UNSET
    limit: float | None | Unset = UNSET
    model_limit: float | None | Unset = UNSET
    machine_limit: float | None | Unset = UNSET
    limit_action: KeyLimitAction | None | Unset = UNSET
    max_machines: int | None | Unset = UNSET
    default_output_cap: int | None | Unset = UNSET
    max_egress_gb: float | None | Unset = UNSET
    tool_hold: KeyCreateToolHold | Unset = UNSET
    machine_scope: KeyMachineScope | None | Unset = UNSET
    zdr: bool | Unset = False
    spend_headers: bool | Unset = False
    limit_reset: KeyLimitReset | None | Unset = UNSET
    account_id: str | Unset = UNSET
    project_allow_public_ports: bool | Unset = UNSET
    project_routing_locked: bool | Unset = UNSET
    features: KeyFeatures | Unset = UNSET
    last4: str | Unset = UNSET
    zdr_inherited: bool | Unset = UNSET
    zdr_stored_objects: ZDRStoredObjects | Unset = UNSET
    tool_hold_effect: str | Unset = UNSET
    disabled: bool | Unset = UNSET
    requests_used: int | Unset = UNSET
    tokens_used: int | Unset = UNSET
    usage: float | None | Unset = UNSET
    limit_remaining: float | None | Unset = UNSET
    limit_reserved: float | None | Unset = UNSET
    limit_available: float | None | Unset = UNSET
    model_usage: float | None | Unset = UNSET
    model_limit_remaining: float | None | Unset = UNSET
    model_limit_reserved: float | None | Unset = UNSET
    model_limit_available: float | None | Unset = UNSET
    machine_usage: float | None | Unset = UNSET
    machine_limit_remaining: float | None | Unset = UNSET
    machine_limit_reserved: float | None | Unset = UNSET
    machine_limit_available: float | None | Unset = UNSET
    gpu_hours_used: float | None | Unset = UNSET
    gpu_hours_held: float | None | Unset = UNSET
    requests_remaining: int | None | Unset = UNSET
    tokens_remaining: int | None | Unset = UNSET
    last_used_at: datetime.datetime | None | Unset = UNSET
    limit_reset_at: datetime.datetime | None | Unset = UNSET
    parent_key_id: None | str | Unset = UNSET
    revoked_at: datetime.datetime | None | Unset = UNSET
    previous_secret_expires_at: datetime.datetime | None | Unset = UNSET
    created_by_user_id: None | str | Unset = UNSET
    source: KeySource | Unset = UNSET
    secret: str | Unset = _attrs_field(default=UNSET, repr=False)
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        project_id = self.project_id

        id = self.id

        created_at = self.created_at.isoformat()

        name = self.name

        scopes: list[str] | Unset = UNSET
        if not isinstance(self.scopes, Unset):
            scopes = []
            for scopes_item_data in self.scopes:
                scopes_item = scopes_item_data.value
                scopes.append(scopes_item)

        allowed_models: list[str] | Unset = UNSET
        if not isinstance(self.allowed_models, Unset):
            allowed_models = self.allowed_models

        allowed_providers: list[str] | Unset = UNSET
        if not isinstance(self.allowed_providers, Unset):
            allowed_providers = []
            for allowed_providers_item_data in self.allowed_providers:
                allowed_providers_item = allowed_providers_item_data.value
                allowed_providers.append(allowed_providers_item)

        allowed_machine_providers: list[str] | Unset = UNSET
        if not isinstance(self.allowed_machine_providers, Unset):
            allowed_machine_providers = []
            for allowed_machine_providers_item_data in self.allowed_machine_providers:
                allowed_machine_providers_item = allowed_machine_providers_item_data.value
                allowed_machine_providers.append(allowed_machine_providers_item)

        allowed_gpus: list[str] | Unset = UNSET
        if not isinstance(self.allowed_gpus, Unset):
            allowed_gpus = self.allowed_gpus

        max_gpu_hours: float | None | Unset
        if isinstance(self.max_gpu_hours, Unset):
            max_gpu_hours = UNSET
        else:
            max_gpu_hours = self.max_gpu_hours

        expires_at: None | str | Unset
        if isinstance(self.expires_at, Unset):
            expires_at = UNSET
        elif isinstance(self.expires_at, datetime.datetime):
            expires_at = self.expires_at.isoformat()
        else:
            expires_at = self.expires_at

        max_requests: int | None | Unset
        if isinstance(self.max_requests, Unset):
            max_requests = UNSET
        else:
            max_requests = self.max_requests

        max_tokens: int | None | Unset
        if isinstance(self.max_tokens, Unset):
            max_tokens = UNSET
        else:
            max_tokens = self.max_tokens

        limit: float | None | Unset
        if isinstance(self.limit, Unset):
            limit = UNSET
        else:
            limit = self.limit

        model_limit: float | None | Unset
        if isinstance(self.model_limit, Unset):
            model_limit = UNSET
        else:
            model_limit = self.model_limit

        machine_limit: float | None | Unset
        if isinstance(self.machine_limit, Unset):
            machine_limit = UNSET
        else:
            machine_limit = self.machine_limit

        limit_action: None | str | Unset
        if isinstance(self.limit_action, Unset):
            limit_action = UNSET
        elif isinstance(self.limit_action, KeyLimitAction):
            limit_action = self.limit_action.value
        else:
            limit_action = self.limit_action

        max_machines: int | None | Unset
        if isinstance(self.max_machines, Unset):
            max_machines = UNSET
        else:
            max_machines = self.max_machines

        default_output_cap: int | None | Unset
        if isinstance(self.default_output_cap, Unset):
            default_output_cap = UNSET
        else:
            default_output_cap = self.default_output_cap

        max_egress_gb: float | None | Unset
        if isinstance(self.max_egress_gb, Unset):
            max_egress_gb = UNSET
        else:
            max_egress_gb = self.max_egress_gb

        tool_hold: str | Unset = UNSET
        if not isinstance(self.tool_hold, Unset):
            tool_hold = self.tool_hold.value

        machine_scope: None | str | Unset
        if isinstance(self.machine_scope, Unset):
            machine_scope = UNSET
        elif isinstance(self.machine_scope, KeyMachineScope):
            machine_scope = self.machine_scope.value
        else:
            machine_scope = self.machine_scope

        zdr = self.zdr

        spend_headers = self.spend_headers

        limit_reset: None | str | Unset
        if isinstance(self.limit_reset, Unset):
            limit_reset = UNSET
        elif isinstance(self.limit_reset, KeyLimitReset):
            limit_reset = self.limit_reset.value
        else:
            limit_reset = self.limit_reset

        account_id = self.account_id

        project_allow_public_ports = self.project_allow_public_ports

        project_routing_locked = self.project_routing_locked

        features: dict[str, Any] | Unset = UNSET
        if not isinstance(self.features, Unset):
            features = self.features.to_dict()

        last4 = self.last4

        zdr_inherited = self.zdr_inherited

        zdr_stored_objects: dict[str, Any] | Unset = UNSET
        if not isinstance(self.zdr_stored_objects, Unset):
            zdr_stored_objects = self.zdr_stored_objects.to_dict()

        tool_hold_effect = self.tool_hold_effect

        disabled = self.disabled

        requests_used = self.requests_used

        tokens_used = self.tokens_used

        usage: float | None | Unset
        if isinstance(self.usage, Unset):
            usage = UNSET
        else:
            usage = self.usage

        limit_remaining: float | None | Unset
        if isinstance(self.limit_remaining, Unset):
            limit_remaining = UNSET
        else:
            limit_remaining = self.limit_remaining

        limit_reserved: float | None | Unset
        if isinstance(self.limit_reserved, Unset):
            limit_reserved = UNSET
        else:
            limit_reserved = self.limit_reserved

        limit_available: float | None | Unset
        if isinstance(self.limit_available, Unset):
            limit_available = UNSET
        else:
            limit_available = self.limit_available

        model_usage: float | None | Unset
        if isinstance(self.model_usage, Unset):
            model_usage = UNSET
        else:
            model_usage = self.model_usage

        model_limit_remaining: float | None | Unset
        if isinstance(self.model_limit_remaining, Unset):
            model_limit_remaining = UNSET
        else:
            model_limit_remaining = self.model_limit_remaining

        model_limit_reserved: float | None | Unset
        if isinstance(self.model_limit_reserved, Unset):
            model_limit_reserved = UNSET
        else:
            model_limit_reserved = self.model_limit_reserved

        model_limit_available: float | None | Unset
        if isinstance(self.model_limit_available, Unset):
            model_limit_available = UNSET
        else:
            model_limit_available = self.model_limit_available

        machine_usage: float | None | Unset
        if isinstance(self.machine_usage, Unset):
            machine_usage = UNSET
        else:
            machine_usage = self.machine_usage

        machine_limit_remaining: float | None | Unset
        if isinstance(self.machine_limit_remaining, Unset):
            machine_limit_remaining = UNSET
        else:
            machine_limit_remaining = self.machine_limit_remaining

        machine_limit_reserved: float | None | Unset
        if isinstance(self.machine_limit_reserved, Unset):
            machine_limit_reserved = UNSET
        else:
            machine_limit_reserved = self.machine_limit_reserved

        machine_limit_available: float | None | Unset
        if isinstance(self.machine_limit_available, Unset):
            machine_limit_available = UNSET
        else:
            machine_limit_available = self.machine_limit_available

        gpu_hours_used: float | None | Unset
        if isinstance(self.gpu_hours_used, Unset):
            gpu_hours_used = UNSET
        else:
            gpu_hours_used = self.gpu_hours_used

        gpu_hours_held: float | None | Unset
        if isinstance(self.gpu_hours_held, Unset):
            gpu_hours_held = UNSET
        else:
            gpu_hours_held = self.gpu_hours_held

        requests_remaining: int | None | Unset
        if isinstance(self.requests_remaining, Unset):
            requests_remaining = UNSET
        else:
            requests_remaining = self.requests_remaining

        tokens_remaining: int | None | Unset
        if isinstance(self.tokens_remaining, Unset):
            tokens_remaining = UNSET
        else:
            tokens_remaining = self.tokens_remaining

        last_used_at: None | str | Unset
        if isinstance(self.last_used_at, Unset):
            last_used_at = UNSET
        elif isinstance(self.last_used_at, datetime.datetime):
            last_used_at = self.last_used_at.isoformat()
        else:
            last_used_at = self.last_used_at

        limit_reset_at: None | str | Unset
        if isinstance(self.limit_reset_at, Unset):
            limit_reset_at = UNSET
        elif isinstance(self.limit_reset_at, datetime.datetime):
            limit_reset_at = self.limit_reset_at.isoformat()
        else:
            limit_reset_at = self.limit_reset_at

        parent_key_id: None | str | Unset
        if isinstance(self.parent_key_id, Unset):
            parent_key_id = UNSET
        else:
            parent_key_id = self.parent_key_id

        revoked_at: None | str | Unset
        if isinstance(self.revoked_at, Unset):
            revoked_at = UNSET
        elif isinstance(self.revoked_at, datetime.datetime):
            revoked_at = self.revoked_at.isoformat()
        else:
            revoked_at = self.revoked_at

        previous_secret_expires_at: None | str | Unset
        if isinstance(self.previous_secret_expires_at, Unset):
            previous_secret_expires_at = UNSET
        elif isinstance(self.previous_secret_expires_at, datetime.datetime):
            previous_secret_expires_at = self.previous_secret_expires_at.isoformat()
        else:
            previous_secret_expires_at = self.previous_secret_expires_at

        created_by_user_id: None | str | Unset
        if isinstance(self.created_by_user_id, Unset):
            created_by_user_id = UNSET
        else:
            created_by_user_id = self.created_by_user_id

        source: str | Unset = UNSET
        if not isinstance(self.source, Unset):
            source = self.source.value

        secret = self.secret

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "project_id": project_id,
                "id": id,
                "created_at": created_at,
            }
        )
        if name is not UNSET:
            field_dict["name"] = name
        if scopes is not UNSET:
            field_dict["scopes"] = scopes
        if allowed_models is not UNSET:
            field_dict["allowed_models"] = allowed_models
        if allowed_providers is not UNSET:
            field_dict["allowed_providers"] = allowed_providers
        if allowed_machine_providers is not UNSET:
            field_dict["allowed_machine_providers"] = allowed_machine_providers
        if allowed_gpus is not UNSET:
            field_dict["allowed_gpus"] = allowed_gpus
        if max_gpu_hours is not UNSET:
            field_dict["max_gpu_hours"] = max_gpu_hours
        if expires_at is not UNSET:
            field_dict["expires_at"] = expires_at
        if max_requests is not UNSET:
            field_dict["max_requests"] = max_requests
        if max_tokens is not UNSET:
            field_dict["max_tokens"] = max_tokens
        if limit is not UNSET:
            field_dict["limit"] = limit
        if model_limit is not UNSET:
            field_dict["model_limit"] = model_limit
        if machine_limit is not UNSET:
            field_dict["machine_limit"] = machine_limit
        if limit_action is not UNSET:
            field_dict["limit_action"] = limit_action
        if max_machines is not UNSET:
            field_dict["max_machines"] = max_machines
        if default_output_cap is not UNSET:
            field_dict["default_output_cap"] = default_output_cap
        if max_egress_gb is not UNSET:
            field_dict["max_egress_gb"] = max_egress_gb
        if tool_hold is not UNSET:
            field_dict["tool_hold"] = tool_hold
        if machine_scope is not UNSET:
            field_dict["machine_scope"] = machine_scope
        if zdr is not UNSET:
            field_dict["zdr"] = zdr
        if spend_headers is not UNSET:
            field_dict["spend_headers"] = spend_headers
        if limit_reset is not UNSET:
            field_dict["limit_reset"] = limit_reset
        if account_id is not UNSET:
            field_dict["account_id"] = account_id
        if project_allow_public_ports is not UNSET:
            field_dict["project_allow_public_ports"] = project_allow_public_ports
        if project_routing_locked is not UNSET:
            field_dict["project_routing_locked"] = project_routing_locked
        if features is not UNSET:
            field_dict["features"] = features
        if last4 is not UNSET:
            field_dict["last4"] = last4
        if zdr_inherited is not UNSET:
            field_dict["zdr_inherited"] = zdr_inherited
        if zdr_stored_objects is not UNSET:
            field_dict["zdr_stored_objects"] = zdr_stored_objects
        if tool_hold_effect is not UNSET:
            field_dict["tool_hold_effect"] = tool_hold_effect
        if disabled is not UNSET:
            field_dict["disabled"] = disabled
        if requests_used is not UNSET:
            field_dict["requests_used"] = requests_used
        if tokens_used is not UNSET:
            field_dict["tokens_used"] = tokens_used
        if usage is not UNSET:
            field_dict["usage"] = usage
        if limit_remaining is not UNSET:
            field_dict["limit_remaining"] = limit_remaining
        if limit_reserved is not UNSET:
            field_dict["limit_reserved"] = limit_reserved
        if limit_available is not UNSET:
            field_dict["limit_available"] = limit_available
        if model_usage is not UNSET:
            field_dict["model_usage"] = model_usage
        if model_limit_remaining is not UNSET:
            field_dict["model_limit_remaining"] = model_limit_remaining
        if model_limit_reserved is not UNSET:
            field_dict["model_limit_reserved"] = model_limit_reserved
        if model_limit_available is not UNSET:
            field_dict["model_limit_available"] = model_limit_available
        if machine_usage is not UNSET:
            field_dict["machine_usage"] = machine_usage
        if machine_limit_remaining is not UNSET:
            field_dict["machine_limit_remaining"] = machine_limit_remaining
        if machine_limit_reserved is not UNSET:
            field_dict["machine_limit_reserved"] = machine_limit_reserved
        if machine_limit_available is not UNSET:
            field_dict["machine_limit_available"] = machine_limit_available
        if gpu_hours_used is not UNSET:
            field_dict["gpu_hours_used"] = gpu_hours_used
        if gpu_hours_held is not UNSET:
            field_dict["gpu_hours_held"] = gpu_hours_held
        if requests_remaining is not UNSET:
            field_dict["requests_remaining"] = requests_remaining
        if tokens_remaining is not UNSET:
            field_dict["tokens_remaining"] = tokens_remaining
        if last_used_at is not UNSET:
            field_dict["last_used_at"] = last_used_at
        if limit_reset_at is not UNSET:
            field_dict["limit_reset_at"] = limit_reset_at
        if parent_key_id is not UNSET:
            field_dict["parent_key_id"] = parent_key_id
        if revoked_at is not UNSET:
            field_dict["revoked_at"] = revoked_at
        if previous_secret_expires_at is not UNSET:
            field_dict["previous_secret_expires_at"] = previous_secret_expires_at
        if created_by_user_id is not UNSET:
            field_dict["created_by_user_id"] = created_by_user_id
        if source is not UNSET:
            field_dict["source"] = source
        if secret is not UNSET:
            field_dict["secret"] = secret

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.key_features import KeyFeatures  # noqa: PLC0415
        from ..models.zdr_stored_objects import ZDRStoredObjects  # noqa: PLC0415

        d = dict(src_dict)
        project_id = d.pop("project_id")

        id = d.pop("id")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        name = d.pop("name", UNSET)

        _scopes = d.pop("scopes", UNSET)
        scopes: list[KeyScope] | Unset = UNSET
        if _scopes is not UNSET:
            scopes = []
            for scopes_item_data in _scopes:
                scopes_item = KeyScope(scopes_item_data)

                scopes.append(scopes_item)

        allowed_models = cast(list[str], d.pop("allowed_models", UNSET))

        _allowed_providers = d.pop("allowed_providers", UNSET)
        allowed_providers: list[KeyAllowedProvider] | Unset = UNSET
        if _allowed_providers is not UNSET:
            allowed_providers = []
            for allowed_providers_item_data in _allowed_providers:
                allowed_providers_item = KeyAllowedProvider(allowed_providers_item_data)

                allowed_providers.append(allowed_providers_item)

        _allowed_machine_providers = d.pop("allowed_machine_providers", UNSET)
        allowed_machine_providers: list[KeyAllowedMachineProvider] | Unset = UNSET
        if _allowed_machine_providers is not UNSET:
            allowed_machine_providers = []
            for allowed_machine_providers_item_data in _allowed_machine_providers:
                allowed_machine_providers_item = KeyAllowedMachineProvider(allowed_machine_providers_item_data)

                allowed_machine_providers.append(allowed_machine_providers_item)

        allowed_gpus = cast(list[str], d.pop("allowed_gpus", UNSET))

        def _parse_max_gpu_hours(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        max_gpu_hours = _parse_max_gpu_hours(d.pop("max_gpu_hours", UNSET))

        def _parse_expires_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expires_at_type_0 = datetime.datetime.fromisoformat(data)

                return expires_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        expires_at = _parse_expires_at(d.pop("expires_at", UNSET))

        def _parse_max_requests(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_requests = _parse_max_requests(d.pop("max_requests", UNSET))

        def _parse_max_tokens(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_tokens = _parse_max_tokens(d.pop("max_tokens", UNSET))

        def _parse_limit(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        limit = _parse_limit(d.pop("limit", UNSET))

        def _parse_model_limit(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        model_limit = _parse_model_limit(d.pop("model_limit", UNSET))

        def _parse_machine_limit(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        machine_limit = _parse_machine_limit(d.pop("machine_limit", UNSET))

        def _parse_limit_action(data: object) -> KeyLimitAction | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                limit_action_type_1 = KeyLimitAction(data)

                return limit_action_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(KeyLimitAction | None | Unset, data)

        limit_action = _parse_limit_action(d.pop("limit_action", UNSET))

        def _parse_max_machines(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_machines = _parse_max_machines(d.pop("max_machines", UNSET))

        def _parse_default_output_cap(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        default_output_cap = _parse_default_output_cap(d.pop("default_output_cap", UNSET))

        def _parse_max_egress_gb(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        max_egress_gb = _parse_max_egress_gb(d.pop("max_egress_gb", UNSET))

        _tool_hold = d.pop("tool_hold", UNSET)
        tool_hold: KeyCreateToolHold | Unset
        if isinstance(_tool_hold, Unset):
            tool_hold = UNSET
        else:
            tool_hold = KeyCreateToolHold(_tool_hold)

        def _parse_machine_scope(data: object) -> KeyMachineScope | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                machine_scope_type_1 = KeyMachineScope(data)

                return machine_scope_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(KeyMachineScope | None | Unset, data)

        machine_scope = _parse_machine_scope(d.pop("machine_scope", UNSET))

        zdr = d.pop("zdr", UNSET)

        spend_headers = d.pop("spend_headers", UNSET)

        def _parse_limit_reset(data: object) -> KeyLimitReset | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                limit_reset_type_1 = KeyLimitReset(data)

                return limit_reset_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(KeyLimitReset | None | Unset, data)

        limit_reset = _parse_limit_reset(d.pop("limit_reset", UNSET))

        account_id = d.pop("account_id", UNSET)

        project_allow_public_ports = d.pop("project_allow_public_ports", UNSET)

        project_routing_locked = d.pop("project_routing_locked", UNSET)

        _features = d.pop("features", UNSET)
        features: KeyFeatures | Unset
        if isinstance(_features, Unset):
            features = UNSET
        else:
            features = KeyFeatures.from_dict(_features)

        last4 = d.pop("last4", UNSET)

        zdr_inherited = d.pop("zdr_inherited", UNSET)

        _zdr_stored_objects = d.pop("zdr_stored_objects", UNSET)
        zdr_stored_objects: ZDRStoredObjects | Unset
        if isinstance(_zdr_stored_objects, Unset):
            zdr_stored_objects = UNSET
        else:
            zdr_stored_objects = ZDRStoredObjects.from_dict(_zdr_stored_objects)

        tool_hold_effect = d.pop("tool_hold_effect", UNSET)

        disabled = d.pop("disabled", UNSET)

        requests_used = d.pop("requests_used", UNSET)

        tokens_used = d.pop("tokens_used", UNSET)

        def _parse_usage(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        usage = _parse_usage(d.pop("usage", UNSET))

        def _parse_limit_remaining(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        limit_remaining = _parse_limit_remaining(d.pop("limit_remaining", UNSET))

        def _parse_limit_reserved(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        limit_reserved = _parse_limit_reserved(d.pop("limit_reserved", UNSET))

        def _parse_limit_available(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        limit_available = _parse_limit_available(d.pop("limit_available", UNSET))

        def _parse_model_usage(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        model_usage = _parse_model_usage(d.pop("model_usage", UNSET))

        def _parse_model_limit_remaining(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        model_limit_remaining = _parse_model_limit_remaining(d.pop("model_limit_remaining", UNSET))

        def _parse_model_limit_reserved(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        model_limit_reserved = _parse_model_limit_reserved(d.pop("model_limit_reserved", UNSET))

        def _parse_model_limit_available(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        model_limit_available = _parse_model_limit_available(d.pop("model_limit_available", UNSET))

        def _parse_machine_usage(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        machine_usage = _parse_machine_usage(d.pop("machine_usage", UNSET))

        def _parse_machine_limit_remaining(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        machine_limit_remaining = _parse_machine_limit_remaining(d.pop("machine_limit_remaining", UNSET))

        def _parse_machine_limit_reserved(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        machine_limit_reserved = _parse_machine_limit_reserved(d.pop("machine_limit_reserved", UNSET))

        def _parse_machine_limit_available(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        machine_limit_available = _parse_machine_limit_available(d.pop("machine_limit_available", UNSET))

        def _parse_gpu_hours_used(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        gpu_hours_used = _parse_gpu_hours_used(d.pop("gpu_hours_used", UNSET))

        def _parse_gpu_hours_held(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        gpu_hours_held = _parse_gpu_hours_held(d.pop("gpu_hours_held", UNSET))

        def _parse_requests_remaining(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        requests_remaining = _parse_requests_remaining(d.pop("requests_remaining", UNSET))

        def _parse_tokens_remaining(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        tokens_remaining = _parse_tokens_remaining(d.pop("tokens_remaining", UNSET))

        def _parse_last_used_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_used_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_used_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_used_at = _parse_last_used_at(d.pop("last_used_at", UNSET))

        def _parse_limit_reset_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                limit_reset_at_type_0 = datetime.datetime.fromisoformat(data)

                return limit_reset_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        limit_reset_at = _parse_limit_reset_at(d.pop("limit_reset_at", UNSET))

        def _parse_parent_key_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        parent_key_id = _parse_parent_key_id(d.pop("parent_key_id", UNSET))

        def _parse_revoked_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                revoked_at_type_0 = datetime.datetime.fromisoformat(data)

                return revoked_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        revoked_at = _parse_revoked_at(d.pop("revoked_at", UNSET))

        def _parse_previous_secret_expires_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                previous_secret_expires_at_type_0 = datetime.datetime.fromisoformat(data)

                return previous_secret_expires_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        previous_secret_expires_at = _parse_previous_secret_expires_at(d.pop("previous_secret_expires_at", UNSET))

        def _parse_created_by_user_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        created_by_user_id = _parse_created_by_user_id(d.pop("created_by_user_id", UNSET))

        _source = d.pop("source", UNSET)
        source: KeySource | Unset
        if isinstance(_source, Unset):
            source = UNSET
        else:
            source = KeySource(_source)

        secret = d.pop("secret", UNSET)

        created_key = cls(
            project_id=project_id,
            id=id,
            created_at=created_at,
            name=name,
            scopes=scopes,
            allowed_models=allowed_models,
            allowed_providers=allowed_providers,
            allowed_machine_providers=allowed_machine_providers,
            allowed_gpus=allowed_gpus,
            max_gpu_hours=max_gpu_hours,
            expires_at=expires_at,
            max_requests=max_requests,
            max_tokens=max_tokens,
            limit=limit,
            model_limit=model_limit,
            machine_limit=machine_limit,
            limit_action=limit_action,
            max_machines=max_machines,
            default_output_cap=default_output_cap,
            max_egress_gb=max_egress_gb,
            tool_hold=tool_hold,
            machine_scope=machine_scope,
            zdr=zdr,
            spend_headers=spend_headers,
            limit_reset=limit_reset,
            account_id=account_id,
            project_allow_public_ports=project_allow_public_ports,
            project_routing_locked=project_routing_locked,
            features=features,
            last4=last4,
            zdr_inherited=zdr_inherited,
            zdr_stored_objects=zdr_stored_objects,
            tool_hold_effect=tool_hold_effect,
            disabled=disabled,
            requests_used=requests_used,
            tokens_used=tokens_used,
            usage=usage,
            limit_remaining=limit_remaining,
            limit_reserved=limit_reserved,
            limit_available=limit_available,
            model_usage=model_usage,
            model_limit_remaining=model_limit_remaining,
            model_limit_reserved=model_limit_reserved,
            model_limit_available=model_limit_available,
            machine_usage=machine_usage,
            machine_limit_remaining=machine_limit_remaining,
            machine_limit_reserved=machine_limit_reserved,
            machine_limit_available=machine_limit_available,
            gpu_hours_used=gpu_hours_used,
            gpu_hours_held=gpu_hours_held,
            requests_remaining=requests_remaining,
            tokens_remaining=tokens_remaining,
            last_used_at=last_used_at,
            limit_reset_at=limit_reset_at,
            parent_key_id=parent_key_id,
            revoked_at=revoked_at,
            previous_secret_expires_at=previous_secret_expires_at,
            created_by_user_id=created_by_user_id,
            source=source,
            secret=secret,
        )

        created_key.additional_properties = d
        return created_key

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
