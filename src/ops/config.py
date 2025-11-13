"""Centralized configuration and feature-flag management."""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path
from typing import List, Optional

from pydantic import BaseModel, Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class FeatureFlags(BaseModel):
    """Feature toggles that allow flows to be rolled out safely."""

    enable_open_source_llm: bool = Field(
        default=True,
        description="Route traffic through OSS inference (vLLM/TGI) instead of OpenAI where possible.",
    )
    enable_gmail: bool = Field(
        default=False,
        description="Allow the Gmail drafting flow to call production APIs.",
    )
    enable_calendar: bool = Field(
        default=False,
        description="Allow the Calendar event flow to call production APIs.",
    )
    enable_web_scan: bool = Field(
        default=True,
        description="Allow the web-scanner tool to fetch external pages.",
    )


class ProviderConfig(BaseModel):
    """Model routing configuration."""

    primary_model: str = Field(default="gpt-4o-mini", description="Planner+worker default.")
    fallback_model: Optional[str] = Field(
        default="gpt-3.5-turbo",
        description="Used when the primary model is unavailable.",
    )
    embedding_model: str = Field(
        default="text-embedding-3-large",
        description="Embedding model for RAG ingestion.",
    )


class Settings(BaseSettings):
    """Loads environment variables once and shares them across the app."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        env_nested_delimiter="__",
        extra="ignore",
    )

    openai_api_key: Optional[str] = Field(default=None, alias="OPENAI_API_KEY")
    search_provider: str = Field(default="serpapi", alias="SEARCH_PROVIDER")
    search_provider_api_key: Optional[str] = Field(default=None, alias="SEARCH_PROVIDER_API_KEY")
    gmail_service_account: Optional[str] = Field(default=None, alias="GMAIL_SERVICE_ACCOUNT_JSON")
    calendar_service_account: Optional[str] = Field(
        default=None, alias="CALENDAR_SERVICE_ACCOUNT_JSON"
    )
    allowlist_domains_raw: str = Field(default="example.com", alias="ALLOWLIST_DOMAINS")
    feature_flags: FeatureFlags = Field(default_factory=FeatureFlags)
    provider: ProviderConfig = Field(default_factory=ProviderConfig)
    rag_seed_path: str = Field(default="data/seed_docs", alias="RAG_SEED_PATH")
    pinecone_api_key: Optional[str] = Field(default=None, alias="PINECONE_API_KEY")
    pinecone_index_name: str = Field(
        default="multi-agent-assistant",
        alias="PINECONE_INDEX_NAME",
        description="Pinecone index holding RAG vectors.",
    )
    pinecone_cloud: str = Field(
        default="aws",
        alias="PINECONE_CLOUD",
        description="Cloud vendor for Pinecone serverless indexes.",
    )
    pinecone_region: str = Field(
        default="us-east-1",
        alias="PINECONE_REGION",
        description="Region for Pinecone serverless indexes.",
    )
    pinecone_dimension: int = Field(
        default=3072,
        alias="PINECONE_DIMENSION",
        description="Embedding dimension (match the chosen embedding model).",
    )

    def missing_critical(self) -> List[str]:
        """Returns a list of variables that block the default flows."""
        missing: List[str] = []
        if not self.openai_api_key and not self.feature_flags.enable_open_source_llm:
            missing.append("OPENAI_API_KEY (or enable_open_source_llm)")
        if self.feature_flags.enable_gmail and not self.gmail_service_account:
            missing.append("GMAIL_SERVICE_ACCOUNT_JSON")
        if self.feature_flags.enable_calendar and not self.calendar_service_account:
            missing.append("CALENDAR_SERVICE_ACCOUNT_JSON")
        if self.feature_flags.enable_web_scan and not self.search_provider_api_key:
            missing.append("SEARCH_PROVIDER_API_KEY")
        if not self.pinecone_api_key:
            missing.append("PINECONE_API_KEY")
        return missing

    def rag_seed_dir(self) -> Path:
        return Path(self.rag_seed_path)

    @property
    def allowlist_domains(self) -> List[str]:
        return [domain.strip() for domain in self.allowlist_domains_raw.split(",") if domain.strip()]


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Singleton-style accessor."""
    return Settings()
