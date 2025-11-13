"""Streamlit entrypoint for milestone-0 scaffolding."""

from __future__ import annotations

import json

import streamlit as st

from agents.registry import list_flows
from ops.config import get_settings
from ops.diagnostics import collect_checks, overall_status


def render_env_panel() -> None:
    settings = get_settings()
    st.sidebar.subheader("Environment")
    st.sidebar.write(
        {
            "search_provider": settings.search_provider,
            "pinecone_index": settings.pinecone_index_name,
            "allowlist_domains": settings.allowlist_domains,
        }
    )
    st.sidebar.subheader("Feature Flags")
    st.sidebar.json(json.loads(settings.feature_flags.model_dump_json()))


def main() -> None:
    st.set_page_config(page_title="Multi-Agent Assistant", layout="wide")
    st.title("Multi-Agent Assistant — Milestone 0")
    st.caption("Framing + scaffolding for summarize, web-scan, RAG QA, Gmail, and Calendar flows.")

    render_env_panel()

    checks = collect_checks()
    status = overall_status(checks)
    status_text = "✅ Ready for next milestone" if status else "⚠️ Needs configuration"
    st.markdown(f"### Validation Status: {status_text}")
    for check in checks:
        st.write(f"- {'✅' if check.passed else '❌'} **{check.name}** — {check.details}")

    st.markdown("---")
    st.subheader("Flow Blueprints")
    flows = list_flows()
    tabs = st.tabs([flow.title for flow in flows])
    for tab, flow in zip(tabs, flows):
        with tab:
            st.markdown(f"**Description**: {flow.description}")
            st.markdown(f"**Status**: `{flow.status}`")
            st.markdown(f"**Planner → Worker DAG**: `{ ' → '.join(flow.dag) }`")
            st.markdown(f"**Tools**: {', '.join(flow.tools)}")
            st.markdown(f"**Citations required**: {'Yes' if flow.citations_required else 'No'}")
            st.info("Implementation stubbed for Milestone 0.")


if __name__ == "__main__":
    main()
