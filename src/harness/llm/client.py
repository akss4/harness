from openai import OpenAI

from harness.config.settings import Settings


class LLMClient:
    def __init__(self, settings: Settings):
        self.client = OpenAI(
            api_key=settings.api_key,
            base_url=settings.base_url,
        )

        self.model = settings.model
