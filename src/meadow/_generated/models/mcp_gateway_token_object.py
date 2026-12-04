from ..open_enum import OpenStrEnum


class MCPGatewayTokenObject(OpenStrEnum):
    MCP_GATEWAY_TOKEN = "mcp_gateway_token"

    def __str__(self) -> str:
        return str(self.value)
