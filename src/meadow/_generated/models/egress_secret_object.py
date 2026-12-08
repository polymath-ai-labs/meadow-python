from ..open_enum import OpenStrEnum


class EgressSecretObject(OpenStrEnum):
    EGRESS_SECRET = "egress_secret"

    def __str__(self) -> str:
        return str(self.value)
