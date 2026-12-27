from pydantic_settings import BaseSettings, SettingsConfigDict
from functools import cache



class Settings(BaseSettings):
    database_url: str

    model_config = SettingsConfigDict(env_file=".env", extra='ignore')


@cache
def get_settings() -> Settings:
    return Settings()
