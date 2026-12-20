import os
from dataclasses import dataclass, field

from dotenv import load_dotenv


@dataclass
class Settings:
    provider: str
    model: str
    api_key: str = field(repr=False) #api_key is sensitive information, so it will not be displayed when the object is printed or logged.
    base_url: str | None = None #value can be string or none


    def validate(self) -> None:#vaidates the settings to ensure that all required environment variables are provided. If any required variable is missing, it raises a ValueError with a message indicating which variables are missing.
        missing = []

        if not self.provider.strip():
            missing.append("LLM_PROVIDER")
        if not self.model.strip():
            missing.append("LLM_MODEL")
        if not self.api_key.strip():
            missing.append("LLM_API_KEY")

        if missing:
            raise ValueError(f"Missing required environment variables: {', '.join(missing)}")



def load_settings() -> Settings:
    load_dotenv() #loads environment variables from a .env file into the environment, allowing you to access them using os.getenv() or similar methods.

    return Settings(
        provider=os.getenv("LLM_PROVIDER","openai"),
        model=os.getenv("LLM_MODEL",""),
        api_key=os.getenv("LLM_API_KEY",""),
        base_url=os.getenv("LLM_BASE_URL"),
    )
