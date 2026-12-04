from ..open_enum import OpenStrEnum


class KeyScope(OpenStrEnum):
    ADMIN = "admin"
    EGRESS_SECRETS = "egress_secrets"
    MODELS = "models"
    SANDBOXES = "sandboxes"
    WORKLOAD_IDENTITY = "workload_identity"

    def __str__(self) -> str:
        return str(self.value)
