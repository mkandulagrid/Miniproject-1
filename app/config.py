from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file="/Users/mkandula/Documents/Python /Miniproject 1/.env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    PROJECT_NAME: str = "Sentinel Uptime Monitor"

    POSTGRES_HOST: str = "localhost"
    POSTGRES_PORT: int = 5432
    POSTGRES_USER: str = "mkandula"
    POSTGRES_PASSWORD: str = "sentinel123"
    POSTGRES_DB: str = "sentinel"

    CHECK_INTERVAL_SECONDS: int = 60
    HTTP_TIMEOUT_SECONDS: float = 5.0
    CONCURRENT_REQUESTS: int = 10
    ALERT_CONSECUTIVE_FAILURES: int = 3

    SMTP_HOST: str = "smtp.gmail.com"
    SMTP_PORT: int = 587
    SMTP_USERNAME: str = ""
    SMTP_PASSWORD: str = ""
    EMAIL_FROM: str = ""


settings = Settings()