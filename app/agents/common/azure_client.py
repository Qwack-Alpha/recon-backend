from openai import OpenAI

from app.core.config import settings


class AzureOpenAIClient:

    _client = None

    @classmethod
    def client(cls):

        if cls._client is None:

            cls._client = OpenAI(

                base_url=f"{settings.AZURE_OPENAI_ENDPOINT}/openai/v1",

                api_key=settings.AZURE_OPENAI_KEY,

                timeout=60,

                max_retries=2

            )

        return cls._client

    @classmethod
    def complete(
        cls,
        prompt: str,
        temperature: float = 0,
        **kwargs
    ):

        # Ignore any metadata for now.
        kwargs.pop("metadata", None)

        response = cls.client().responses.create(

            model=settings.AZURE_OPENAI_DEPLOYMENT,

            input=prompt

        )

        return response.output_text