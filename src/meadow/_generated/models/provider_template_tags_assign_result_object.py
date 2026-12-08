from ..open_enum import OpenStrEnum


class ProviderTemplateTagsAssignResultObject(OpenStrEnum):
    PROVIDER_TEMPLATE_TAGS = "provider.template_tags"

    def __str__(self) -> str:
        return str(self.value)
