from openai import OpenAI

from harness.config.settings import Settings


class LLMClient:
    def __init__(self, settings: Settings):
        self.client = OpenAI(
            api_key=settings.api_key,
            base_url=settings.base_url,
        )

        self.model = settings.model

    def generate(self , prompt:str) -> str :
        responce = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "user", "content": prompt}
            ],
        )

        return responce.choices[0].message.content or ""
