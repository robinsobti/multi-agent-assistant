"""Utility helpers for milestone-0 validation."""

from __future__ import annotations

from dataclasses import dataclass
from typing import List

from .config import Settings, get_settings


@dataclass
class CheckResult:
    name: str
    passed: bool
    details: str


def check_environment(settings: Settings | None = None) -> CheckResult:
    settings = settings or get_settings()
    missing = settings.missing_critical()
    if missing:
        return CheckResult(
            name="Environment variables",
            passed=False,
            details="Missing: " + ", ".join(missing),
        )
    return CheckResult(name="Environment variables", passed=True, details="All critical keys present.")


def check_seed_docs(settings: Settings | None = None) -> CheckResult:
    settings = settings or get_settings()
    seed_dir = settings.rag_seed_dir()
    docs = list(seed_dir.glob("*"))
    if not docs:
        return CheckResult(
            name="Seed documents",
            passed=False,
            details=f"No documents found in {seed_dir}.",
        )
    return CheckResult(
        name="Seed documents",
        passed=True,
        details=f"{len(docs)} files discovered in {seed_dir}.",
    )


def check_vector_store_config(settings: Settings | None = None) -> CheckResult:
    settings = settings or get_settings()
    missing: List[str] = []
    if not settings.pinecone_api_key:
        missing.append("PINECONE_API_KEY")
    if not settings.pinecone_index_name:
        missing.append("PINECONE_INDEX_NAME")
    if missing:
        return CheckResult(
            name="Vector store",
            passed=False,
            details="Missing: " + ", ".join(missing),
        )
    return CheckResult(
        name="Vector store",
        passed=True,
        details=f"Pinecone index `{settings.pinecone_index_name}` configured.",
    )


def collect_checks() -> List[CheckResult]:
    settings = get_settings()
    return [
        check_environment(settings),
        check_seed_docs(settings),
        check_vector_store_config(settings),
    ]


def overall_status(checks: List[CheckResult]) -> bool:
    return all(check.passed for check in checks)
