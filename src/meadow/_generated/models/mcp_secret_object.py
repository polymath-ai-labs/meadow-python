from ..open_enum import OpenStrEnum


class MCPSecretObject(OpenStrEnum):
    MCP_SECRET = "mcp_secret"

    def __str__(self) -> str:
        return str(self.value)
