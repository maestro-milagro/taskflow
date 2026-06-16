from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "taskflow"

    model_config = SettingsConfigDict(
        env_file=".venv.env.example"
    )


settings = Settings()
