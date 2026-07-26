import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "Arogyam Admin Service"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"
    PORT: int = 8011

    POSTGRES_SERVER: str = os.getenv("POSTGRES_SERVER", "localhost")
    POSTGRES_USER: str = os.getenv("POSTGRES_USER", "arogyam_admin")
    POSTGRES_PASSWORD: str = os.getenv("POSTGRES_PASSWORD", "arogyam_secure_pass_2026")
    POSTGRES_DB: str = os.getenv("POSTGRES_DB", "arogyam_admin")
    POSTGRES_PORT: str = os.getenv("POSTGRES_PORT", "5433")

    KAFKA_BROKERS: str = os.getenv("KAFKA_BROKERS", "localhost:29092")
    AUTH_GRPC_TARGET: str = os.getenv("AUTH_GRPC_TARGET", "localhost:50051")
    JWT_SECRET_KEY: str = os.getenv("JWT_SECRET_KEY", "09d25e094faa6ca2556c818166b7a9563b93f7099f6f0f4caa6cf63b88e8d3e7")
    KYC_MODE: str = os.getenv("KYC_MODE", "MOCK")

    @property
    def SQLALCHEMY_DATABASE_URI(self) -> str:
        return f"postgresql://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}@{self.POSTGRES_SERVER}:{self.POSTGRES_PORT}/{self.POSTGRES_DB}"

settings = Settings()
