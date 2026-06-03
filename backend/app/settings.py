from __future__ import annotations

from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    Application configuration.

    Local dev: values come from backend/.env
    Production (Linux): set real environment variables (recommended).
    """

    model_config = SettingsConfigDict(
        env_file=str(Path(__file__).resolve().parents[1] / ".env"),  # backend/.env
        env_file_encoding="utf-8",
        extra="ignore",
    )

        # OpenEdge pooling (KEEP SMALL; each uvicorn process has its own pool)
    openedge_pool_size: int = 5

    # Retry/circuit breaker behavior
    openedge_connect_attempts: int = 5
    openedge_connect_base_sleep: float = 0.5
    openedge_circuit_seconds: int = 60


    # OpenEdge / JDBC
    openedge_user: str = "odbcread"
    openedge_password: str

    jdbc_driver: str = "com.ddtek.jdbc.openedge.OpenEdgeDriver"
    jdbc_url: str = (
        "jdbc:datadirect:openedge://var0cm4xdb04.odqad.com:18111;"
        "databaseName=mfgdb;"
        "EncryptionMethod=ssl;"
        "CryptoProtocolVersion=TLSv1.2;"
        "validateServerCertificate=false;"
    )
    # jdbc_url: str = (
    #     "jdbc:datadirect:openedge://var0cm4xdb05.odqad.com:18111;"
    #     "databaseName=mfgdb;"
    #     "EncryptionMethod=ssl;"
    #     "CryptoProtocolVersion=TLSv1.2;"
    #     "validateServerCertificate=false;"
    #     # "truncateTooLarge=output"
    # )

    # Path to the OpenEdge JDBC jar
    openedge_jar_path: str = str(
        Path(__file__).resolve().parents[1] / "lib" / "openedge.jar"
    )

    # API
    api_title: str = "QAD Indirect Sales API"
    api_version: str = "1.0.0"


settings = Settings()
