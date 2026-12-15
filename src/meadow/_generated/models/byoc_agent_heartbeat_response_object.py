from ..open_enum import OpenStrEnum


class BYOCAgentHeartbeatResponseObject(OpenStrEnum):
    BYOC_AGENT_HEARTBEAT = "byoc_agent_heartbeat"

    def __str__(self) -> str:
        return str(self.value)
