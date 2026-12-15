from ..open_enum import OpenStrEnum


class MachinePromptResponseObject(OpenStrEnum):
    MACHINE_PROMPT = "machine_prompt"

    def __str__(self) -> str:
        return str(self.value)
