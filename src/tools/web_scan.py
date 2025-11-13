"""Placeholder web scanning tool adapter."""

from __future__ import annotations

from dataclasses import dataclass
from typing import List


@dataclass
class WebScanResult:
    url: str
    findings: List[str]


def dry_run_scan(urls: List[str]) -> List[WebScanResult]:
    """Dry-run implementation that returns canned results."""
    return [WebScanResult(url=url, findings=["fetch skipped (dry-run)"]) for url in urls]
