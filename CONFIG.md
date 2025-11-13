# Configuration Guide

Milestone 0 focuses on documenting the knobs that future milestones will use. Set the following environment variables in a local `.env` (copy `.env.example`).

## Environment Variables

| Variable | Required | Description |
| --- | --- | --- |
| `OPENAI_API_KEY` | Conditionally (required unless `FEATURE_FLAGS__ENABLE_OPEN_SOURCE_LLM=true`) | Primary key for planner/worker/embedding calls. |
| `OPENAI_MODEL` | Optional | Overrides `provider.primary_model` from `pyproject`. |
| `RAG_EMBEDDING_MODEL` | Optional | Embedding model name for RAG ingestion. |
| `SEARCH_PROVIDER` | Yes (defaults to `serpapi`) | Identifier for the web-scan provider adapter. |
| `SEARCH_PROVIDER_API_KEY` | Required when `FEATURE_FLAGS__ENABLE_WEB_SCAN=true` | Credential for `SEARCH_PROVIDER`. |
| `ALLOWLIST_DOMAINS` | Yes | Comma-separated domains for web scanning. Anything not listed gets filtered out. |
| `GMAIL_SERVICE_ACCOUNT_JSON` | Required when `FEATURE_FLAGS__ENABLE_GMAIL=true` | Path or JSON blob for Gmail drafting credentials. |
| `CALENDAR_SERVICE_ACCOUNT_JSON` | Required when `FEATURE_FLAGS__ENABLE_CALENDAR=true` | Path or JSON blob for the Calendar flow. |
| `PINECONE_API_KEY` | Yes | API key for Pinecone. |
| `PINECONE_INDEX_NAME` | Optional (defaults `multi-agent-assistant`) | Index that stores RAG embeddings. |
| `PINECONE_CLOUD` | Optional | Serverless cloud for auto-provisioning (`aws`, `gcp`). |
| `PINECONE_REGION` | Optional | Serverless region (`us-east-1` by default). |
| `PINECONE_DIMENSION` | Optional | Embedding dimensionality; must match the selected embedding model (e.g., 3072 for `text-embedding-3-large`). |
| `RAG_SEED_PATH` | Optional | Directory containing ingestion-ready seed documents. |

## Feature Flags

Set nested flags using `FEATURE_FLAGS__<FLAG_NAME>=true|false`.

- `ENABLE_OPEN_SOURCE_LLM`: Route generation through the OSS stack (vLLM/TGI) instead of OpenAI. Requires the OSS infra to be configured separately.
- `ENABLE_GMAIL`: Allow the Gmail drafting tool to hit live APIs.
- `ENABLE_CALENDAR`: Allow the Calendar event writer to hit live APIs.
- `ENABLE_WEB_SCAN`: Toggle the Serp/Web fetch adapter.

## Model Switcher

`Settings.provider` in `src/ops/config.py` exposes `primary_model`, `fallback_model`, and `embedding_model`. Override each via nested env vars (e.g., `PROVIDER__PRIMARY_MODEL=gpt-4o-mini`). The LLM router (`src/llm/router.py`) inspects `FeatureFlags.enable_open_source_llm` to determine whether to call OpenAI or an OSS stack. The Pinecone dimension should stay in sync with `provider.embedding_model`.
