"""
ResearchOS — Production Streamlit Frontend (Portfolio Edition).

Connects directly to the untouched multi-agent backend entry point:
    from pipeline import run_research_pipeline

Performance & Architecture Highlights:
- Global CSS cached with @st.cache_data to eliminate per-rerun string overhead.
- Completed run outputs are normalized and JSON-serialized once upon completion
  so switching tabs or history items is instantaneous.
- Honest synchronous execution UI with shimmer pipeline state and st.status.
- Graceful handling of transient network/API errors (e.g. Groq WinError 10054)
  with 1-click Retry and expandable technical diagnostics.
- Strict Streamlit session-state safety: all widget mutations happen in callbacks.
"""

from __future__ import annotations

import time
import traceback
from datetime import datetime
from typing import Any

import streamlit as st

from ui_components import (
    derive_stage_statuses,
    prepare_run_record,
    render_empty_workspace,
    render_hero,
    render_pipeline_cards,
    render_run_header,
    render_sidebar_agent_status,
    render_sidebar_brand,
    render_source_banner,
    render_topbar,
    slugify_filename,
)
from ui_styles import get_global_styles

# Direct, untouched backend import with clean startup diagnostic guard
PIPELINE_IMPORT_ERROR: str | None = None
PIPELINE_IMPORT_TRACEBACK: str | None = None
try:
    from pipeline import run_research_pipeline
except Exception as exc:  # pragma: no cover - surfaced cleanly in UI
    run_research_pipeline = None  # type: ignore[assignment]
    PIPELINE_IMPORT_ERROR = f"{type(exc).__name__}: {exc}"
    PIPELINE_IMPORT_TRACEBACK = traceback.format_exc()


SUGGESTED_TOPICS: list[str] = [
    "Future of Generative AI",
    "AI in Healthcare",
    "Rise of Agentic AI",
]


# =============================================================================
# PAGE CONFIGURATION & CACHED ASSETS
# =============================================================================

st.set_page_config(
    page_title="ResearchOS — Multi-Agent AI Research Workspace",
    page_icon="◈",
    layout="wide",
    initial_sidebar_state="expanded",
)


@st.cache_data(show_spinner=False)
def _cached_global_styles() -> str:
    """Cache the CSS payload across reruns for instant UI transitions."""
    return get_global_styles()


def init_session_state() -> None:
    """Initialize all ResearchOS session state keys before widget instantiation."""
    defaults: dict[str, Any] = {
        "topic_input": "",
        "pipeline_status": "idle",  # idle | running | completed | failed
        "is_running": False,
        "active_run": None,  # pre-normalized run record dict
        "error_message": None,
        "error_traceback": None,
        "history": [],  # list of real completed run records
        "validation_warning": None,
        "active_view": "Workspace",
    }
    for key, default_val in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = default_val


# =============================================================================
# CALLBACKS (RUN BEFORE WIDGET INSTANTIATION)
# =============================================================================

def select_suggestion_callback(topic: str) -> None:
    """Populate the topic input widget cleanly via callback."""
    st.session_state["topic_input"] = topic
    st.session_state["validation_warning"] = None
    st.session_state["active_view"] = "Workspace"


def reset_workspace_callback() -> None:
    """Reset the active research run and clear the topic input safely."""
    st.session_state["topic_input"] = ""
    st.session_state["pipeline_status"] = "idle"
    st.session_state["is_running"] = False
    st.session_state["active_run"] = None
    st.session_state["error_message"] = None
    st.session_state["error_traceback"] = None
    st.session_state["validation_warning"] = None
    st.session_state["active_view"] = "Workspace"


def load_history_item_callback(history_index: int) -> None:
    """Restore a real completed research run from session history instantaneously."""
    history = st.session_state.get("history", [])
    if 0 <= history_index < len(history):
        entry = history[history_index]
        st.session_state["topic_input"] = entry["topic"]
        st.session_state["active_run"] = entry
        st.session_state["pipeline_status"] = "completed"
        st.session_state["error_message"] = None
        st.session_state["error_traceback"] = None
        st.session_state["validation_warning"] = None
        st.session_state["active_view"] = "Workspace"


def switch_view_callback(view_name: str) -> None:
    """Switch between Workspace and Architecture views cleanly."""
    st.session_state["active_view"] = view_name


# =============================================================================
# PIPELINE EXECUTION
# =============================================================================

def execute_research(topic: str, pipeline_placeholder: Any) -> None:
    """Invoke the untouched synchronous backend pipeline and store real results."""
    cleaned_topic = topic.strip()
    if not cleaned_topic:
        st.session_state["validation_warning"] = (
            "Enter a research topic before starting the pipeline."
        )
        return

    if run_research_pipeline is None:
        st.session_state["pipeline_status"] = "failed"
        st.session_state["error_message"] = (
            "Unable to import `run_research_pipeline` from `pipeline.py`."
        )
        st.session_state["error_traceback"] = PIPELINE_IMPORT_TRACEBACK
        return

    st.session_state["validation_warning"] = None
    st.session_state["is_running"] = True
    st.session_state["pipeline_status"] = "running"
    st.session_state["active_run"] = None
    st.session_state["error_message"] = None
    st.session_state["error_traceback"] = None

    # Immediately paint honest Running state with shimmer animation
    running_statuses = derive_stage_statuses("running", None)
    pipeline_placeholder.markdown(
        render_pipeline_cards(running_statuses, "running"),
        unsafe_allow_html=True,
    )

    started_at = time.perf_counter()
    try:
        with st.status(
            f"Running ResearchOS pipeline for “{cleaned_topic}”…",
            expanded=True,
        ) as status_box:
            st.write(
                "Executing `run_research_pipeline(topic)` synchronously on your backend. "
                "This runs 4 sequential LLM/tool stages (Search → Reader → Writer → Critic) "
                "and typically takes 20–60s depending on web scraping and model latency."
            )
            raw_result = run_research_pipeline(cleaned_topic)

            if not isinstance(raw_result, dict):
                raise TypeError(
                    "Expected `run_research_pipeline` to return a `dict`, "
                    f"got `{type(raw_result).__name__}`."
                )

            elapsed_s = time.perf_counter() - started_at
            completed_at = datetime.now().strftime("%b %d, %Y · %H:%M")

            run_record = prepare_run_record(
                topic=cleaned_topic,
                raw_result=raw_result,
                duration_s=elapsed_s,
                timestamp=completed_at,
            )
            st.session_state["active_run"] = run_record
            st.session_state["pipeline_status"] = "completed"
            st.session_state["history"].insert(0, run_record)

            status_box.update(
                label=f"Research brief ready in {elapsed_s:.1f}s",
                state="complete",
                expanded=False,
            )
    except Exception as exc:
        st.session_state["pipeline_status"] = "failed"
        st.session_state["error_message"] = f"{type(exc).__name__}: {exc}"
        st.session_state["error_traceback"] = traceback.format_exc()
    finally:
        st.session_state["is_running"] = False


# =============================================================================
# SIDEBAR
# =============================================================================

def render_sidebar(stage_statuses: dict[str, str]) -> None:
    """Render the collapsible ResearchOS command rail."""
    with st.sidebar:
        st.markdown(render_sidebar_brand(), unsafe_allow_html=True)

        st.button(
            "+ New Research",
            key="sidebar_new_research_btn",
            type="primary",
            use_container_width=True,
            disabled=st.session_state["is_running"],
            on_click=reset_workspace_callback,
        )

        st.markdown(
            '<div class="ros-sidebar-label">Navigation</div>',
            unsafe_allow_html=True,
        )
        nav_col1, nav_col2 = st.columns(2, gap="small")
        with nav_col1:
            st.button(
                "Workspace",
                key="nav_workspace_btn",
                type=(
                    "primary"
                    if st.session_state["active_view"] == "Workspace"
                    else "secondary"
                ),
                use_container_width=True,
                on_click=switch_view_callback,
                args=("Workspace",),
            )
        with nav_col2:
            st.button(
                "Architecture",
                key="nav_about_btn",
                type=(
                    "primary"
                    if st.session_state["active_view"] == "About"
                    else "secondary"
                ),
                use_container_width=True,
                on_click=switch_view_callback,
                args=("About",),
            )

        st.markdown(
            '<div class="ros-sidebar-label">Pipeline Status</div>',
            unsafe_allow_html=True,
        )
        st.markdown(
            render_sidebar_agent_status(stage_statuses),
            unsafe_allow_html=True,
        )

        st.markdown(
            '<div class="ros-sidebar-label">Session History</div>',
            unsafe_allow_html=True,
        )
        history = st.session_state["history"]
        if not history:
            st.markdown(
                '<div class="ros-sidebar-empty">'
                "Completed runs from this session will appear here for instant recall."
                "</div>",
                unsafe_allow_html=True,
            )
        else:
            for idx, item in enumerate(history):
                label_topic = item["topic"]
                if len(label_topic) > 30:
                    label_topic = label_topic[:29].rstrip() + "…"
                dur = item.get("duration_s")
                dur_hint = f" · {dur:.0f}s" if isinstance(dur, (int, float)) else ""
                st.button(
                    f"{label_topic}{dur_hint}",
                    key=f"sidebar_history_item_{idx}",
                    help=f'{item["topic"]} ({item.get("timestamp", "")})',
                    use_container_width=True,
                    disabled=st.session_state["is_running"],
                    on_click=load_history_item_callback,
                    args=(idx,),
                )


# =============================================================================
# RESULTS WORKSPACE
# =============================================================================

def render_results_workspace(run_record: dict[str, Any]) -> None:
    """Render the 4-tab executive output workspace from pre-normalized run data."""
    st.markdown(render_run_header(run_record), unsafe_allow_html=True)

    active_topic = run_record.get("topic", "research")
    report_text = run_record.get("report_text", "")
    feedback_text = run_record.get("feedback_text", "")
    search_text = run_record.get("search_text", "")
    scraped_text = run_record.get("scraped_text", "")
    serialized = run_record.get("serialized", {})
    pretty_json = run_record.get("pretty_json", "{}")

    tab_report, tab_critic, tab_sources, tab_raw = st.tabs(
        [
            "Final Report",
            "Critic Feedback",
            "Research Sources",
            "Raw Output",
        ]
    )

    # --- Tab 1: Final Report -------------------------------------------------
    with tab_report:
        top_left, top_md, top_json = st.columns([3.2, 1.15, 1.05], vertical_alignment="center")
        with top_left:
            st.markdown(
                '<div class="ros-doc-kicker">03 · Writer Chain Output</div>',
                unsafe_allow_html=True,
            )
        with top_md:
            if report_text:
                st.download_button(
                    label="Download .md",
                    data=report_text,
                    file_name=slugify_filename(active_topic, "md"),
                    mime="text/markdown",
                    key="download_report_md_btn",
                    use_container_width=True,
                )
        with top_json:
            st.download_button(
                label="Export .json",
                data=pretty_json,
                file_name=slugify_filename(active_topic, "json"),
                mime="application/json",
                key="download_run_json_btn",
                use_container_width=True,
            )

        if report_text:
            with st.container(border=True):
                st.markdown(report_text)
        else:
            st.warning(
                "The backend returned an empty or missing `report` field for this run."
            )

    # --- Tab 2: Critic Feedback ----------------------------------------------
    with tab_critic:
        st.markdown(
            '<div class="ros-doc-kicker">04 · Critic Chain Review</div>',
            unsafe_allow_html=True,
        )
        if feedback_text:
            with st.container(border=True):
                st.markdown(feedback_text)
        else:
            st.info(
                "The backend returned an empty or missing `feedback` field for this run."
            )

    # --- Tab 3: Research Sources (Responsive Split View) ---------------------
    with tab_sources:
        src_col1, src_col2 = st.columns(2, gap="medium")
        with src_col1:
            st.markdown(
                render_source_banner(
                    "01 · Search Agent Output",
                    "search_results",
                    len(search_text),
                ),
                unsafe_allow_html=True,
            )
            if search_text:
                with st.container(border=True):
                    st.markdown(search_text)
            else:
                st.info("No search results were returned in `state['search_results']`.")

        with src_col2:
            st.markdown(
                render_source_banner(
                    "02 · Reader Agent Scraped Content",
                    "scraped_content",
                    len(scraped_text),
                ),
                unsafe_allow_html=True,
            )
            if scraped_text:
                with st.container(border=True):
                    st.markdown(scraped_text)
            else:
                st.info("No scraped content was returned in `state['scraped_content']`.")

    # --- Tab 4: Raw Output ---------------------------------------------------
    with tab_raw:
        with st.expander("Interactive Pipeline Dictionary", expanded=True):
            st.json(serialized)
        with st.expander("Formatted JSON (Copyable)", expanded=False):
            st.code(pretty_json, language="json")


# =============================================================================
# ARCHITECTURE / ABOUT VIEW
# =============================================================================

def render_about_view() -> None:
    """Render a concise architectural & performance overview of ResearchOS."""
    st.markdown(render_hero(compact=True), unsafe_allow_html=True)
    with st.container(border=True):
        st.subheader("System Architecture")
        st.markdown(
            """
**ResearchOS** cleanly decouples its Streamlit presentation layer (`app.py`, `ui_styles.py`, `ui_components.py`) from the multi-agent backend (`pipeline.py`, `Agents.py`, `tools.py`).

- **Backend Contract**: `from pipeline import run_research_pipeline` → `run_research_pipeline(topic: str) -> dict`
- **4-Stage Orchestration**:
  1. **01 — Search Agent** (`search_results`): Retrieves recent web sources.
  2. **02 — Reader Agent** (`scraped_content`): Selects and scrapes a high-signal URL.
  3. **03 — Writer Chain** (`report`): Synthesizes a structured Markdown research report.
  4. **04 — Critic Chain** (`feedback`): Reviews the generated report.
- **Why Runs Take Time**: Each run executes 4 sequential LLM and web-tool calls inside `run_research_pipeline(topic)`. The UI caches styles and pre-normalizes completed outputs once per run so navigation, tab switching, and history recall stay instant.
            """
        )


# =============================================================================
# MAIN APPLICATION ENTRY POINT
# =============================================================================

def main() -> None:
    init_session_state()
    st.markdown(_cached_global_styles(), unsafe_allow_html=True)

    active_run = st.session_state["active_run"]
    pipeline_status = st.session_state["pipeline_status"]
    stage_statuses = derive_stage_statuses(pipeline_status, active_run)

    render_sidebar(stage_statuses)

    if st.session_state["active_view"] == "About":
        render_about_view()
        return

    st.markdown(
        render_topbar(pipeline_status, len(st.session_state["history"])),
        unsafe_allow_html=True,
    )

    if PIPELINE_IMPORT_ERROR:
        st.error(
            f"Backend import error: {PIPELINE_IMPORT_ERROR}. "
            "Verify that `pipeline.py`, `Agents.py`, `tools.py`, and your `.env` "
            "credentials are present in the project root."
        )
        if PIPELINE_IMPORT_TRACEBACK:
            with st.expander("Backend Import Traceback", expanded=False):
                st.code(PIPELINE_IMPORT_TRACEBACK, language="python")

    # Hero
    st.markdown(render_hero(compact=active_run is not None), unsafe_allow_html=True)

    # Command-Style Research Input Card
    with st.container(border=True):
        st.markdown(
            '<div class="ros-input-eyebrow">'
            '<span>Research Query</span>'
            '<span>2 Agents · 2 Chains Pipeline</span>'
            '</div>',
            unsafe_allow_html=True,
        )
        input_col, btn_col = st.columns([4.3, 1.3], gap="small")
        with input_col:
            st.text_input(
                label="Research topic",
                key="topic_input",
                placeholder="Ask a deep research question (e.g., How is Agentic AI reshaping enterprise software?)",
                label_visibility="collapsed",
                disabled=st.session_state["is_running"],
            )
        with btn_col:
            start_clicked = st.button(
                "Start Research →",
                key="start_research_btn",
                type="primary",
                use_container_width=True,
                disabled=st.session_state["is_running"],
            )

        st.markdown(
            '<div class="ros-suggestions-label">Quick Launch Topics</div>',
            unsafe_allow_html=True,
        )
        sug_cols = st.columns(len(SUGGESTED_TOPICS), gap="small")
        for idx, suggestion in enumerate(SUGGESTED_TOPICS):
            with sug_cols[idx]:
                st.button(
                    f"↗  {suggestion}",
                    key=f"suggested_topic_btn_{idx}",
                    type="secondary",
                    use_container_width=True,
                    disabled=st.session_state["is_running"],
                    on_click=select_suggestion_callback,
                    args=(suggestion,),
                )

    if st.session_state["validation_warning"]:
        st.warning(st.session_state["validation_warning"])

    # Multi-Agent Pipeline Visualization
    pipeline_placeholder = st.empty()
    pipeline_placeholder.markdown(
        render_pipeline_cards(stage_statuses, pipeline_status),
        unsafe_allow_html=True,
    )

    # Error Display with 1-click Retry for transient network/API drops
    retry_clicked = False
    if st.session_state["error_message"]:
        err_msg = st.session_state["error_message"]
        err_tb = st.session_state.get("error_traceback") or ""
        is_conn_drop = (
            "APIConnectionError" in err_msg
            or "WinError 10054" in err_tb
            or "ReadError" in err_tb
        )
        err_col, retry_col = st.columns([4.4, 1.2], vertical_alignment="center")
        with err_col:
            if is_conn_drop:
                st.error(
                    f"Pipeline execution failed: {err_msg} — The remote LLM API closed "
                    "the connection mid-run (common transient socket reset on Windows/Groq). "
                    "Click Retry to run again."
                )
            else:
                st.error(f"Pipeline execution failed: {err_msg}")
        with retry_col:
            retry_clicked = st.button(
                "Retry Research",
                key="retry_research_btn",
                type="secondary",
                use_container_width=True,
                disabled=st.session_state["is_running"],
            )
        if err_tb:
            with st.expander("Technical Error Details", expanded=False):
                st.code(err_tb, language="python")

    if (start_clicked or retry_clicked) and not st.session_state["is_running"]:
        execute_research(st.session_state["topic_input"], pipeline_placeholder)
        st.rerun()

    if active_run is not None:
        render_results_workspace(active_run)
    elif not st.session_state["error_message"]:
        st.markdown(render_empty_workspace(), unsafe_allow_html=True)


if __name__ == "__main__":
    main()