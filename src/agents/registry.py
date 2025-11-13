"""Blueprint metadata for milestone-0 agent flows."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List


@dataclass(frozen=True)
class FlowBlueprint:
    key: str
    title: str
    description: str
    dag: List[str] = field(default_factory=list)
    tools: List[str] = field(default_factory=list)
    status: str = "planned"
    citations_required: bool = False


FLOW_BLUEPRINTS: Dict[str, FlowBlueprint] = {
    "summarize": FlowBlueprint(
        key="summarize",
        title="Summarize",
        description="Single-document summarization with optional critique loop.",
        dag=["ingest:planner", "worker:summary", "ops:feedback"],
        tools=["DocumentLoader", "SummaryWorker"],
        status="scaffolded",
    ),
    "web_scan": FlowBlueprint(
        key="web_scan",
        title="Web Scan + Synthesis",
        description="Fan out across allowlisted URLs, extract facts, synthesize with citations.",
        dag=["planner", "parallel:fetch", "synthesis"],
        tools=["WebBrowserTool", "HtmlCleaner", "CitationFormatter"],
        status="scaffolded",
        citations_required=True,
    ),
    "rag_qa": FlowBlueprint(
        key="rag_qa",
        title="RAG QA",
        description="Retriever-augmented QA over seed docs with inline citations.",
        dag=["retriever", "answer", "verification"],
        tools=["PineconeVectorStore", "ContextCompressor"],
        status="scaffolded",
        citations_required=True,
    ),
    "gmail_draft": FlowBlueprint(
        key="gmail_draft",
        title="Gmail Draft",
        description="Generate Gmail drafts with structured intents and policy guardrails.",
        dag=["planner", "draft", "critique", "ops:gmail"],
        tools=["GmailAPI", "ToneAdjuster"],
        status="planned",
    ),
    "calendar_event": FlowBlueprint(
        key="calendar_event",
        title="Calendar Event",
        description="Summarize meeting ask, propose slots, and prepare Google Calendar payload.",
        dag=["intent", "slot_proposal", "calendar_writer"],
        tools=["CalendarAPI", "DateMath"],
        status="planned",
    ),
}


def list_flows() -> List[FlowBlueprint]:
    return list(FLOW_BLUEPRINTS.values())
