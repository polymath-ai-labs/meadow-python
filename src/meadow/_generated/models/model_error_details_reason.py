from ..open_enum import OpenStrEnum


class ModelErrorDetailsReason(OpenStrEnum):
    BETA_NOT_HELD = "beta_not_held"
    CONTEXT_WINDOW_UNKNOWN = "context_window_unknown"
    DYNAMIC_FILTERING = "dynamic_filtering"
    TOOLS_NOT_VISIBLE = "tools_not_visible"
    TOOLS_UNREADABLE = "tools_unreadable"
    TOOL_CALLS_PER_TURN_UNBOUNDED = "tool_calls_per_turn_unbounded"
    TOOL_CAP_NOT_VERIFIED = "tool_cap_not_verified"
    TOOL_NOT_HELD = "tool_not_held"
    TOOL_PRICE_NOT_HELD = "tool_price_not_held"
    TOOL_USES_UNBOUNDED = "tool_uses_unbounded"

    def __str__(self) -> str:
        return str(self.value)
