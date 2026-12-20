"""
ResearchOS — HTML UI Components, Telemetry & Safe Data Helpers.

All HTML builders flatten leading whitespace so Streamlit's Markdown parser
never renders indented HTML as code blocks. Every dynamic string is escaped
via html.escape(). All displayed run metrics (runtime, word count, read time,
character counts) are derived strictly from the real backend output.
"""

from __future__ import annotations

import html
import json
import math
import re
from typing import Any


PIPELINE_STAGES = [
    {
        "number": "01",
        "key": "search_results",
        "name": "Search Agent",
        "description": "Retrieves recent, reliable web evidence for the query.",
        "icon": (
            '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" '
            'stroke="currentColor" stroke-width="2" stroke-linecap="round" '
            'stroke-linejoin="round"><circle cx="11" cy="11" r="8"/>'
            '<line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>'
        ),
    },
    {
        "number": "02",
        "key": "scraped_content",
        "name": "Reader Agent",
        "description": "Selects the top source URL and extracts deep page content.",
        "icon": (
            '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" '
            'stroke="currentColor" stroke-width="2" stroke-linecap="round" '
            'stroke-linejoin="round"><path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"/>'
            '<path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/></svg>'
        ),
    },
    {
        "number": "03",
        "key": "report",
        "name": "Writer Chain",
        "description": "Synthesizes search & scraped material into a structured report.",
        "icon": (
            '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" '
            'stroke="currentColor" stroke-width="2" stroke-linecap="round" '
            'stroke-linejoin="round"><path d="M12 20h9"/>'
            '<path d="M16.5 3.5a2.121 2.121 0 0 1 3 3L7 19l-4 1 1-4L16.5 3.5z"/></svg>'
        ),
    },
    {
        "number": "04",
        "key": "feedback",
        "name": "Critic Chain",
        "description": "Audits the generated report and returns critical review.",
        "icon": (
            '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" '
            'stroke="currentColor" stroke-width="2" stroke-linecap="round" '
            'stroke-linejoin="round"><path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"/>'
            '<polyline points="22 4 12 14.01 9 11.01"/></svg>'
        ),
    },
]

STATUS_META = {
    "idle": ("Idle", "ros-badge--idle", ""),
    "running": ("Running", "ros-badge--running", "ros-stage-card--running"),
    "completed": ("Completed", "ros-badge--completed", "ros-stage-card--completed"),
    "warning": ("Empty", "ros-badge--warning", ""),
    "failed": ("Failed", "ros-badge--failed", "ros-stage-card--failed"),
}


def _flatten_html(raw_html: str) -> str:
    """Strip leading indentation on every line to prevent Markdown code blocks."""
    return "\n".join(line.strip() for line in raw_html.splitlines() if line.strip())


def extract_display_text(value: Any) -> str:
    """Safely convert a backend output value into clean displayable text."""
    if value is None:
        return ""
    if hasattr(value, "content") and not isinstance(value, (str, bytes, dict, list)):
        value = getattr(value, "content")
    if isinstance(value, str):
        return value.strip()
    if isinstance(value, list):
        parts: list[str] = []
        for item in value:
            if isinstance(item, str):
                parts.append(item)
            elif isinstance(item, dict) and "text" in item:
                parts.append(str(item["text"]))
            else:
                parts.append(json.dumps(item, indent=2, default=str))
        return "\n\n".join(p.strip() for p in parts if p and p.strip())
    if isinstance(value, dict):
        return json.dumps(value, indent=2, default=str)
    return str(value).strip()


def serialize_for_json(obj: Any) -> Any:
    """Recursively normalize backend objects into JSON-serializable structures."""
    if obj is None or isinstance(obj, (str, int, float, bool)):
        return obj
    if hasattr(obj, "content") and not isinstance(obj, (dict, list)):
        return {
            "type": type(obj).__name__,
            "content": serialize_for_json(getattr(obj, "content")),
        }
    if isinstance(obj, dict):
        return {str(k): serialize_for_json(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [serialize_for_json(item) for item in obj]
    return str(obj)


def prepare_run_record(
    topic: str,
    raw_result: dict[str, Any],
    duration_s: float,
    timestamp: str,
) -> dict[str, Any]:
    """
    Pre-extract and cache formatted strings & serialized JSON once per run so
    switching tabs or history items is instantaneous with zero re-parsing lag.
    """
    report_text = extract_display_text(raw_result.get("report"))
    feedback_text = extract_display_text(raw_result.get("feedback"))
    search_text = extract_display_text(raw_result.get("search_results"))
    scraped_text = extract_display_text(raw_result.get("scraped_content"))
    serialized = serialize_for_json(raw_result)
    pretty_json = json.dumps(serialized, indent=2, ensure_ascii=False)
    word_count = len(report_text.split()) if report_text else 0
    read_minutes = max(1, math.ceil(word_count / 220)) if word_count > 0 else 0

    return {
        "topic": topic,
        "result": raw_result,
        "duration_s": duration_s,
        "timestamp": timestamp,
        "report_text": report_text,
        "feedback_text": feedback_text,
        "search_text": search_text,
        "scraped_text": scraped_text,
        "serialized": serialized,
        "pretty_json": pretty_json,
        "word_count": word_count,
        "read_minutes": read_minutes,
    }


def derive_stage_statuses(
    pipeline_status: str,
    run_record: dict[str, Any] | None,
) -> dict[str, str]:
    """Derive honest per-stage statuses strictly from real execution state."""
    if pipeline_status == "running":
        return {stage["key"]: "running" for stage in PIPELINE_STAGES}
    if pipeline_status == "failed":
        return {stage["key"]: "failed" for stage in PIPELINE_STAGES}
    if pipeline_status == "completed" and isinstance(run_record, dict):
        key_to_field = {
            "search_results": "search_text",
            "scraped_content": "scraped_text",
            "report": "report_text",
            "feedback": "feedback_text",
        }
        return {
            stage["key"]: (
                "completed" if run_record.get(key_to_field[stage["key"]]) else "warning"
            )
            for stage in PIPELINE_STAGES
        }
    return {stage["key"]: "idle" for stage in PIPELINE_STAGES}


def slugify_filename(topic: str, ext: str = "md") -> str:
    """Create a clean export filename from the research topic."""
    cleaned = re.sub(r"[^a-zA-Z0-9]+", "-", topic.strip().lower()).strip("-")
    slug = cleaned[:60] if cleaned else "report"
    return f"researchos-{slug}.{ext}"


def render_sidebar_brand() -> str:
    """Render the ResearchOS sidebar logo and version pill."""
    return _flatten_html(
        """
        <div class="ros-brand">
            <div class="ros-brand-left">
                <div class="ros-brand-mark" aria-hidden="true">
                    <svg width="18" height="18" viewBox="0 0 24 24" fill="none"
                         stroke="#C8F33B" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                        <polygon points="12 2 2 7 12 12 22 7 12 2"/>
                        <polyline points="2 17 12 22 22 17"/>
                        <polyline points="2 12 12 17 22 12"/>
                    </svg>
                </div>
                <div>
                    <div class="ros-brand-title">ResearchOS</div>
                    <div class="ros-brand-sub">AI Research Engine</div>
                </div>
            </div>
            <span class="ros-version-pill">v2.0</span>
        </div>
        """
    )


def render_sidebar_agent_status(stage_statuses: dict[str, str]) -> str:
    """Render compact live agent status rows inside the sidebar."""
    rows: list[str] = []
    for stage in PIPELINE_STAGES:
        state_key = stage_statuses.get(stage["key"], "idle")
        label, badge_cls, _ = STATUS_META.get(state_key, STATUS_META["idle"])
        rows.append(
            f'<div class="ros-rail-row">'
            f'<span class="ros-rail-name">'
            f'<span class="ros-rail-idx">{stage["number"]}</span>'
            f'{html.escape(stage["name"])}'
            f'</span>'
            f'<span class="ros-badge {badge_cls}">'
            f'<span class="ros-badge-dot"></span>{label}'
            f'</span>'
            f'</div>'
        )
    return _flatten_html(f'<div class="ros-sidebar-rail">{"".join(rows)}</div>')


def render_topbar(pipeline_status: str, history_count: int) -> str:
    """Render the sleek glassmorphic status bar at the top of the workspace."""
    status_copy = {
        "idle": "ENGINE READY · 2 AGENTS · 2 CHAINS",
        "running": "EXECUTING SYNCHRONOUS PIPELINE",
        "completed": "PIPELINE COMPLETED · RESULTS VERIFIED",
        "failed": "PIPELINE ERROR · DIAGNOSTICS AVAILABLE",
    }.get(pipeline_status, "ENGINE READY")

    run_label = "1 session run" if history_count == 1 else f"{history_count} session runs"
    return _flatten_html(
        f"""
        <div class="ros-topbar">
            <div class="ros-topbar-left">
                <span class="ros-live-dot"></span>
                <span>{html.escape(status_copy)}</span>
            </div>
            <div class="ros-topbar-right">
                <span>pipeline.py &rarr; run_research_pipeline()</span>
                <span>&middot;</span>
                <span>{html.escape(run_label)}</span>
            </div>
        </div>
        """
    )


def render_hero(compact: bool = False) -> str:
    """Render the asymmetric editorial hero with architectural spec strip."""
    grid_cls = "ros-hero-grid ros-hero-grid--compact" if compact else "ros-hero-grid"
    spec_strip = ""
    if not compact:
                spec_strip = """
        <div class="ros-spec-strip">
            <div class="ros-spec-pill">
                <div class="ros-spec-val">2 Agents &middot; 2 Chains</div>
                <div class="ros-spec-key">4-Stage Pipeline</div>
            </div>
            <div class="ros-spec-pill">
                <div class="ros-spec-val">Live Web</div>
                <div class="ros-spec-key">Search + Scrape</div>
            </div>
            <div class="ros-spec-pill">
                <div class="ros-spec-val">Critic Pass</div>
                <div class="ros-spec-key">Verified Output</div>
            </div>
        </div>
        """

    return _flatten_html(
        f"""
        <section class="{grid_cls}">
            <div>
                <h1 class="ros-hero-title">
                    Go deep. <span class="ros-hero-highlight">Get the signal.</span>
                </h1>
                <p class="ros-hero-subtitle">
                    Your AI research team. One question. Two agents, two chains, one powerful research report.                
                </p>
            </div>
            {spec_strip}
        </section>
        """
    )


def render_pipeline_cards(
    stage_statuses: dict[str, str],
    pipeline_status: str,
) -> str:
    """Render the multi-agent pipeline visualization."""
    meta_map = {
        "running": "Executing run_research_pipeline(topic) · sequential LLM/tool stages",
        "completed": "Returned cleanly · Status verified per dictionary key",
        "failed": "Execution interrupted · Expand technical diagnostics below",
        "idle": "Search → Reader → Writer → Critic · Ready",
    }
    meta_text = meta_map.get(pipeline_status, meta_map["idle"])

    cards: list[str] = []
    for stage in PIPELINE_STAGES:
        state_key = stage_statuses.get(stage["key"], "idle")
        label, badge_cls, card_cls = STATUS_META.get(state_key, STATUS_META["idle"])
        cards.append(
            f'<div class="ros-stage-card {card_cls}">'
            f'<div class="ros-stage-top">'
            f'<div class="ros-stage-id">'
            f'<div class="ros-stage-icon">{stage["icon"]}</div>'
            f'<span class="ros-stage-num">{stage["number"]}</span>'
            f'</div>'
            f'<span class="ros-badge {badge_cls}">'
            f'<span class="ros-badge-dot"></span>{label}'
            f'</span>'
            f'</div>'
            f'<div>'
            f'<div class="ros-stage-name">{html.escape(stage["name"])}</div>'
            f'<p class="ros-stage-desc">{html.escape(stage["description"])}</p>'
            f'</div>'
            f'<div class="ros-stage-foot">'
            f'<span>key: {html.escape(stage["key"])}</span>'
            f'<span>stage {stage["number"]}/04</span>'
            f'</div>'
            f'</div>'
        )

    return _flatten_html(
        f"""
        <div class="ros-section-header">
            <div class="ros-section-title">Multi-Agent Pipeline</div>
            <div class="ros-section-meta">{html.escape(meta_text)}</div>
        </div>
        <div class="ros-pipeline-grid">
            {"".join(cards)}
        </div>
        """
    )


def render_run_header(run_record: dict[str, Any]) -> str:
    """Render the high-contrast obsidian executive header for an active run."""
    topic = run_record.get("topic") or "Untitled Research Run"
    duration_s = run_record.get("duration_s")
    timestamp = run_record.get("timestamp", "")
    word_count = run_record.get("word_count", 0)
    read_minutes = run_record.get("read_minutes", 0)

    chips: list[str] = []
    if duration_s is not None:
        chips.append(f'<span class="ros-dark-chip">Runtime {duration_s:.1f}s</span>')
    if word_count > 0:
        chips.append(f'<span class="ros-dark-chip">{word_count:,} words · ~{read_minutes} min read</span>')
    if timestamp:
        chips.append(f'<span class="ros-dark-chip">{html.escape(timestamp)}</span>')

    return _flatten_html(
        f"""
        <div class="ros-run-card">
            <div>
                <div class="ros-run-kicker">Active Research Brief</div>
                <div class="ros-run-topic">{html.escape(topic)}</div>
            </div>
            <div class="ros-run-chips">
                {"".join(chips)}
            </div>
        </div>
        """
    )


def render_source_banner(title: str, dict_key: str, char_count: int) -> str:
    """Render a clean header banner for Search vs Scraped source panels."""
    meta = f'state["{dict_key}"] · {char_count:,} chars' if char_count > 0 else f'state["{dict_key}"] · empty'
    return _flatten_html(
        f"""
        <div class="ros-source-banner">
            <span class="ros-source-title">{html.escape(title)}</span>
            <span class="ros-source-meta">{html.escape(meta)}</span>
        </div>
        """
    )


def render_empty_workspace() -> str:
    """Render a calm, intentional empty state before any run executes."""
    return _flatten_html(
        """
        <div class="ros-empty-card">
            <div class="ros-empty-badge" aria-hidden="true">
                <svg width="18" height="18" viewBox="0 0 24 24" fill="none"
                     stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                    <circle cx="11" cy="11" r="8"/>
                    <line x1="21" y1="21" x2="16.65" y2="16.65"/>
                </svg>
            </div>
            <div class="ros-empty-title">Ready to investigate</div>
            <p class="ros-empty-copy">
                Enter any topic above or click a suggested prompt to dispatch the Search Agent,
                Reader Agent, Writer Chain, and Critic Chain.
            </p>
        </div>
        """
    )