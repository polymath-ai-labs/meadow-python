from ..open_enum import OpenStrEnum


class ProviderTemplateCleanupResultObject(OpenStrEnum):
    PROVIDER_TEMPLATE_CLEANUP = "provider.template_cleanup"

    def __str__(self) -> str:
        return str(self.value)
