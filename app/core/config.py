from pydantic_settings import (
    BaseSettings,
    SettingsConfigDict
)

import os

print("ENV CHECK")
print("DATABASE_URL =", os.getenv("DATABASE_URL"))
print("JWT_SECRET =", os.getenv("JWT_SECRET"))
print("AGENT_PROVIDER =", os.getenv("AGENT_PROVIDER"))


class Settings(BaseSettings):

    DATABASE_URL: str

    JWT_SECRET: str
    JWT_ALGORITHM: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int

    AGENT_PROVIDER: str

    AZURE_OPENAI_ENDPOINT: str = ""
    AZURE_OPENAI_KEY: str = ""
    AZURE_OPENAI_DEPLOYMENT: str = ""

    AZURE_STORAGE_CONNECTION_STRING: str = ""

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )


settings = Settings()