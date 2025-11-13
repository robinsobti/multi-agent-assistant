# Multi-Agent Assistant

Milestone 0 scaffolding for a LangChain/LangGraph powered assistant that supports:

- Summaries
- Web scan + synthesis (with links)
- RAG QA (with citations)
- Gmail draft generation
- Calendar event creation

The goal for this milestone is to frame the architecture, land the repo structure, and validate environment wiring.

## Stack

- LangChain + LangGraph for planner/worker DAGs
- Streamlit UI (`src/app/main.py`)
- Pinecone for RAG storage (LangChain `PineconeVectorStore`)
- OpenAI as the default LLM provider (OSS switches via feature flags)

## Repository Layout

```
src/
  agents/      # Flow blueprints + future planners
  tools/       # Tool adapters (web scan, Pinecone store, etc.)
  llm/         # Model routing helpers
  ops/         # Settings + diagnostics
  app/         # Streamlit entrypoint
artifacts/     # Vector store + run outputs
evals/         # Placeholder for evaluation harnesses
data/seed_docs # Seed content for initial RAG experiments
scripts/       # Env check + ops utilities
```

## Getting Started

1. **Install** (ideally in a virtualenv):
   ```bash
   make install
   ```
2. **Configure**: copy `.env.example` to `.env` and fill in provider keys + feature flags.
3. **Validate**:
   ```bash
   make env-check
   ```
4. **Run UI**:
   ```bash
   make run-app
   ```

## Demo Script

1. Launch `streamlit run src/app/main.py`.
2. Confirm the sidebar shows the environment snapshot (including Pinecone index) + feature flags.
3. Review each flow tab to inspect the planned DAG + toolchain.
4. Toggle feature flags in `.env`, rerun `make env-check`, and watch the Streamlit status badges update.

## Next Steps

- Flesh out LangGraph graphs per flow.
- Implement tool adapters (web fetcher, Gmail, Calendar) behind feature flags.
- Add evaluation harnesses under `evals/` once flows return real outputs.
