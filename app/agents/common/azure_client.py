from langfuse import get_client
from langfuse.openai import AzureOpenAI

from app.core.config import settings


langfuse = get_client()


class AzureOpenAIClient:

    _client = None

    @classmethod
    def client(cls):

        if cls._client is None:

            cls._client = AzureOpenAI(

                api_key=settings.AZURE_OPENAI_KEY,

                api_version=settings.AZURE_OPENAI_API_VERSION,

                azure_endpoint=settings.AZURE_OPENAI_ENDPOINT,

                timeout=60,

                max_retries=2

            )

        return cls._client

    @classmethod
    def complete(
        cls,
        prompt: str,
        temperature: float = 0
    ):

        response = cls.client().chat.completions.create(

            model=settings.AZURE_OPENAI_DEPLOYMENT,

            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],

            temperature=temperature

        )

        return response.choices[0].message.content