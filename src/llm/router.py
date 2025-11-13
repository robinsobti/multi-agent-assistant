"""LLM routing utilities for planner/worker agents."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

from ops.config import Settings, get_settings

TaskType = Literal["planner", "worker", "embedding"]


@dataclass(frozen=True)
class LLMSelection:
    provider: str
    model: str
    reason: str


def select_model(task: TaskType, settings: Settings | None = None) -> LLMSelection:
    settings = settings or get_settings()

    if task == "embedding":
        return LLMSelection(
            provider="openai",
            model=settings.provider.embedding_model,
            reason="RAG ingestion + retrieval",
        )

    model = settings.provider.primary_model
    provider = "openai"
    reason = "default planner/worker route"

    if settings.feature_flags.enable_open_source_llm:
        provider = "oss"
        model = settings.provider.fallback_model or "mistral-small"
        reason = "feature flag preference for OSS stack"

    return LLMSelection(provider=provider, model=model, reason=reason)
