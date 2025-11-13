# Architecture — Milestone 0

> Goal: frame the multi-agent system before writing production logic.

## Planner → Worker DAG

```
User Prompt
   ↓
Planner Agent (LangGraph node)
   ↓ (decides flow)
Flow-specific Worker Subgraph
   ↓
Tools / External APIs
   ↓
Response Synthesizer → UI (Streamlit)
```

Each core flow maps to a LangGraph subgraph:

1. **Summarize**: `planner → summary_worker → critique loop`.
2. **Web Scan + Synthesize**: `planner → parallel_fetch (tool adapter) → synthesis_worker (citations)`.
3. **RAG-QA**: `planner → retriever (Pinecone) → answerer → verifier`.
4. **Gmail Draft**: `planner → tone+style worker → Gmail tool`.
5. **Calendar Event**: `intent classifier → slot proposer → calendar writer`.

## Tool Adapters

| Tool | Location | Notes |
| --- | --- | --- |
| Web scanner | `src/tools/web_scan.py` | Wraps the search provider, enforces `ALLOWLIST_DOMAINS`. |
| RAG store | `src/tools/rag_store.py` | Pinecone helper with dry-run ingest hook (LangChain `PineconeVectorStore`). |
| Gmail / Calendar | (future) `src/tools/google/*.py` | Gated by feature flags and service accounts. |

Adapters expose a consistent LangChain tool signature so the planner can drop them into the DAG without double-wiring.

## Data Flow

1. **Input** arrives via Streamlit (`src/app/main.py`).
2. **Settings** hydrate from `.env` (`src/ops/config.py`).
3. **Planner** selects the flow blueprint (`src/agents/registry.py`).
4. **Worker Subgraph** routes generation through the LLM router (`src/llm/router.py`).
5. **Tools** access external systems (web scan, Pinecone, Gmail, Calendar) respecting feature flags and allowlists.
6. **Artifacts** capture run outputs (e.g., planned prompt logs) under `artifacts/`.
7. **Outputs** return to the UI with citations/links where required.

## Observability & Ops

Milestone 0 only exposes `scripts/env_check.py` plus Streamlit status badges. Future milestones will attach tracing (LangSmith/OpenTelemetry) and evaluation harnesses under `evals/`.
