from ..open_enum import OpenStrEnum


class BYOCAgentPollResponseObject(OpenStrEnum):
    BYOC_AGENT_POLL = "byoc_agent_poll"

    def __str__(self) -> str:
        return str(self.value)
