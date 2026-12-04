from ..open_enum import OpenStrEnum


class RegistryAuthType(OpenStrEnum):
    AWS_ECR = "aws_ecr"
    BASIC = "basic"
    GCP_ARTIFACT = "gcp_artifact"

    def __str__(self) -> str:
        return str(self.value)
