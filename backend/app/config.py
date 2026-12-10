"""Application configuration and filesystem paths."""

from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=(".env", "../.env"),
        env_file_encoding="utf-8",
        extra="ignore",
    )

    APP_NAME: str = "MahaYatra API"
    APP_VERSION: str = "2.0.0"
    ENVIRONMENT: str = "development"

    BASE_DIR: Path = Path(__file__).resolve().parent.parent
    DATA_DIR: Path = BASE_DIR / "data"
    DB_PATH: Path = BASE_DIR / "mahayatra.db"
    CHROMA_DIR: Path = BASE_DIR / "chroma_db"
    REPORTS_DIR: Path = BASE_DIR / "generated_reports"

    DATABASE_URL: str | None = None

    # Authentication & JWT
    JWT_SECRET_KEY: str = "dev-mahayatra-local-secret-change-in-production-32chars"
    JWT_ALGORITHM: str = "HS256"
    JWT_ACCESS_TOKEN_EXPIRE_MINUTES: int = 1440  # 24 hours

    # Local LLM (Ollama)
    OLLAMA_BASE_URL: str = "http://127.0.0.1:11434"
    OLLAMA_MODEL: str = "llama3.2"
    OLLAMA_TIMEOUT_SECONDS: float = 30.0

    # Safety & Rate Limiting
    RATE_LIMIT_PER_MINUTE: int = 120
    MAX_REQUEST_BODY_BYTES: int = 2 * 1024 * 1024  # 2 MB

    CORS_ORIGINS: list[str] = [
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ]

    @property
    def database_url(self) -> str:
        if self.DATABASE_URL:
            url = self.DATABASE_URL

            if url.startswith("mysql://"):
                url = url.replace(
                    "mysql://",
                    "mysql+pymysql://",
                    1,
                )

            if url.startswith("postgres://"):
                url = url.replace(
                    "postgres://",
                    "postgresql://",
                    1,
                )

            if url.startswith("postgresql://"):
                url = url.replace(
                    "postgresql://",
                    "postgresql+psycopg://",
                    1,
                )

            return url

        return f"sqlite:///{self.DB_PATH.as_posix()}"


settings = Settings()
settings.REPORTS_DIR.mkdir(parents=True, exist_ok=True)