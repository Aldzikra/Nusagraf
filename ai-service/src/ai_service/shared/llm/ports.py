from typing import Protocol


class LLMClient(Protocol):
    def complete(self, prompt: str, system_prompt: str | None = None) -> str: ...