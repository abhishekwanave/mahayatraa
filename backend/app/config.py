"""Application configuration and filesystem paths."""

from pathlib import Path
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    APP_NAME: str = "MahaYatra API"
    APP_VERSION: str = "1.0.0"

    BASE_DIR: Path = Path(__file__).resolve().parent.parent
    DATA_DIR: Path = BASE_DIR / "data"
    DB_PATH: Path = BASE_DIR / "mahayatra.db"
    CHROMA_DIR: Path = BASE_DIR / "chroma_db"
    REPORTS_DIR: Path = BASE_DIR / "generated_reports"

    DATABASE_URL: str | None = None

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