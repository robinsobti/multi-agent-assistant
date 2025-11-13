# Multi-Agent Assistant — Product Brief

## Vision
Deliver an opinionated workspace copilot that can summarize inputs, scan the web with citations, answer questions over internal knowledge, and draft comms/events inside Gmail and Calendar.

## Guardrails
- All outbound web fetches must respect the allowlist in CONFIG.md.
- Gmail/Calendar flows stay in dry-run mode until feature flags are flipped.
- Every RAG answer surfaces inline citations back to the seed_docs source.
