"""
Disease Predictor — Application Configuration
Simple hardcoded settings for local development.
"""

from pathlib import Path

# Base directory: backend/
BASE_DIR = Path(__file__).resolve().parent.parent


class Settings:
    """Application settings — all hardcoded for local use."""

    SECRET_KEY = "diagnosis-ai-local-secret-key-2024"
    ALGORITHM = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES = 60

    DATABASE_URL = f"sqlite:///{BASE_DIR / 'diagnosisai.db'}"

    CORS_ORIGINS = ["http://localhost:5173", "http://localhost:3000"]

    @property
    def cors_origins_list(self) -> list[str]:
        return self.CORS_ORIGINS

    @property
    def artifacts_path(self) -> Path:
        return BASE_DIR / "saved_artifacts"

    @property
    def reports_path(self) -> Path:
        path = BASE_DIR / "generated_reports"
        path.mkdir(parents=True, exist_ok=True)
        return path

    @property
    def database_url(self) -> str:
        return self.DATABASE_URL


settings = Settings()
