"""
ResearchOS — Flagship 2026/2027 AI SaaS Design System & CSS.

Inspired by Linear, Perplexity, Raycast, and editorial print systems:
- Warm architectural alabaster canvas (#F6F5F0) & crisp paper cards (#FFFFFF)
- Deep obsidian charcoal ink (#111110) with high-contrast WCAG hierarchy
- Electric chartreuse-lime signature accent (#C8F33B / #192900)
- Space Grotesk (display) + DM Sans (UI/body) + DM Mono (telemetry/metadata)
- Pre-cached via st.cache_data in app.py for zero per-rerun overhead
"""

from __future__ import annotations


def get_global_styles() -> str:
    """Return the complete structured stylesheet wrapped in <style> tags."""
    css = """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=DM+Sans:ital,opsz,wght@0,9..40,400;0,9..40,500;0,9..40,600;0,9..40,700;1,9..40,400&family=Space+Grotesk:wght@500;600;700&display=swap');

    /* =====================================================================
       1. DESIGN TOKENS
       ===================================================================== */
    :root {
        --bg-canvas: #F6F5F0;
        --bg-surface: #FFFFFF;
        --bg-elevated: #FCFBF8;
        --bg-subtle: #ECEAE2;
        --bg-sidebar: #EFECE4;
        --bg-obsidian: #131312;

        --ink-primary: #111110;
        --ink-secondary: #52514B;
        --ink-muted: #7F7D74;
        --ink-on-dark: #F6F5F0;

        --border-hairline: #E3E0D6;
        --border-strong: #C9C5B8;

        --accent-lime: #C8F33B;
        --accent-lime-hover: #BCE82C;
        --accent-lime-deep: #3E6300;
        --accent-lime-ink: #162400;
        --accent-lime-tint: #F2F9DA;

        --st-idle-bg: #EFECE5;
        --st-idle-ink: #626059;
        --st-idle-dot: #9A978E;

        --st-run-bg: #FFF4D6;
        --st-run-ink: #8C5200;
        --st-run-dot: #E08700;

        --st-done-bg: #E6F6EB;
        --st-done-ink: #145A2B;
        --st-done-dot: #1D8C42;

        --st-warn-bg: #FDEFE2;
        --st-warn-ink: #964500;
        --st-warn-dot: #D96B00;

        --st-fail-bg: #FCE9E8;
        --st-fail-ink: #9C1D18;
        --st-fail-dot: #D6332C;

        --font-display: 'Space Grotesk', -apple-system, BlinkMacSystemFont, sans-serif;
        --font-body: 'DM Sans', -apple-system, BlinkMacSystemFont, sans-serif;
        --font-mono: 'DM Mono', ui-monospace, SFMono-Regular, monospace;

        --r-sm: 7px;
        --r-md: 12px;
        --r-lg: 16px;
        --shadow-xs: 0 1px 2px rgba(17, 17, 16, 0.04);
        --shadow-sm: 0 4px 16px rgba(17, 17, 16, 0.045), 0 1px 3px rgba(17, 17, 16, 0.03);
        --shadow-md: 0 10px 30px rgba(17, 17, 16, 0.06), 0 2px 6px rgba(17, 17, 16, 0.04);
    }

    /* =====================================================================
       2. GLOBAL CANVAS & SUBTLE ARCHITECTURAL GRID
       ===================================================================== */
        html, body, [data-testid="stAppViewContainer"] {
        background-color: var(--bg-canvas) !important;
        background-image:
            radial-gradient(650px circle at 88% 6%, rgba(200, 243, 59, 0.22), transparent 60%),
            radial-gradient(550px circle at 12% 85%, rgba(226, 212, 182, 0.28), transparent 60%),
            linear-gradient(rgba(17, 17, 16, 0.032) 1px, transparent 1px),
            linear-gradient(90deg, rgba(17, 17, 16, 0.032) 1px, transparent 1px);
        background-size: 100% 100%, 100% 100%, 44px 44px, 44px 44px;
        background-attachment: fixed;
        color: var(--ink-primary) !important;
        font-family: var(--font-body) !important;
        -webkit-font-smoothing: antialiased;
    }


    [data-testid="stHeader"] {
        background-color: rgba(246, 245, 240, 0.78) !important;
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border-bottom: 1px solid var(--border-hairline);
    }

    .main .block-container {
        max-width: 1160px !important;
        padding-top: 1.8rem !important;
        padding-bottom: 4.5rem !important;
        padding-left: 2.2rem !important;
        padding-right: 2.2rem !important;
    }

    #MainMenu, footer { visibility: hidden; }

    h1, h2, h3, h4 {
        font-family: var(--font-display) !important;
        color: var(--ink-primary) !important;
        letter-spacing: -0.025em !important;
    }

    p, li, span, label { font-family: var(--font-body); }
    code, pre { font-family: var(--font-mono) !important; }

    /* =====================================================================
       3. SIDEBAR — EDITORIAL COMMAND RAIL
       ===================================================================== */
    [data-testid="stSidebar"] {
        background-color: var(--bg-sidebar) !important;
        border-right: 1px solid var(--border-hairline) !important;
    }

    [data-testid="stSidebar"] > div:first-child {
        padding: 1.35rem 1.1rem 1.5rem 1.1rem !important;
    }

    .ros-brand {
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding-bottom: 1rem;
        margin-bottom: 1rem;
        border-bottom: 1px solid var(--border-hairline);
    }

    .ros-brand-left {
        display: flex;
        align-items: center;
        gap: 10px;
    }

    .ros-brand-mark {
        width: 34px;
        height: 34px;
        border-radius: 9px;
        background: var(--bg-obsidian);
        display: flex;
        align-items: center;
        justify-content: center;
        box-shadow: 0 2px 6px rgba(17, 17, 16, 0.18);
        flex-shrink: 0;
    }

    .ros-brand-title {
        font-family: var(--font-display);
        font-size: 1.08rem;
        font-weight: 700;
        color: var(--ink-primary);
        letter-spacing: -0.025em;
        line-height: 1.1;
    }

    .ros-brand-sub {
        font-family: var(--font-mono);
        font-size: 0.65rem;
        color: var(--ink-muted);
        text-transform: uppercase;
        letter-spacing: 0.07em;
        margin-top: 2px;
    }

    .ros-version-pill {
        font-family: var(--font-mono);
        font-size: 0.64rem;
        font-weight: 500;
        color: var(--accent-lime-ink);
        background: var(--accent-lime);
        border-radius: 999px;
        padding: 2px 7px;
        letter-spacing: 0.03em;
    }

    .ros-sidebar-label {
        font-family: var(--font-mono);
        font-size: 0.66rem;
        font-weight: 500;
        text-transform: uppercase;
        letter-spacing: 0.09em;
        color: var(--ink-muted);
        margin: 1.2rem 0 0.5rem 0;
    }

    .ros-sidebar-rail {
        background: var(--bg-surface);
        border: 1px solid var(--border-hairline);
        border-radius: var(--r-md);
        padding: 0.7rem 0.85rem;
        box-shadow: var(--shadow-xs);
    }

    .ros-rail-row {
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding: 5px 0;
        border-bottom: 1px solid #F3F1EA;
    }

    .ros-rail-row:last-child { border-bottom: none; }

    .ros-rail-name {
        display: flex;
        align-items: center;
        gap: 8px;
        font-size: 0.8rem;
        font-weight: 500;
        color: var(--ink-primary);
    }

    .ros-rail-idx {
        font-family: var(--font-mono);
        font-size: 0.68rem;
        color: var(--ink-muted);
    }

    .ros-sidebar-empty {
        font-size: 0.8rem;
        color: var(--ink-muted);
        background: rgba(255, 255, 255, 0.55);
        border: 1px dashed var(--border-strong);
        border-radius: var(--r-sm);
        padding: 0.75rem 0.85rem;
        line-height: 1.45;
    }

    /* =====================================================================
       4. TOP STATUS STRIP & EDITORIAL HERO
       ===================================================================== */
    .ros-topbar {
        display: flex;
        align-items: center;
        justify-content: space-between;
        flex-wrap: wrap;
        gap: 10px;
        margin-bottom: 1.25rem;
        padding: 0.5rem 0.85rem;
        background: rgba(255, 255, 255, 0.82);
        backdrop-filter: blur(8px);
        border: 1px solid var(--border-hairline);
        border-radius: 999px;
        box-shadow: var(--shadow-xs);
    }

    .ros-topbar-left {
        display: flex;
        align-items: center;
        gap: 9px;
        font-family: var(--font-mono);
        font-size: 0.7rem;
        font-weight: 500;
        color: var(--ink-secondary);
        letter-spacing: 0.05em;
        text-transform: uppercase;
    }

    .ros-live-dot {
        width: 7px;
        height: 7px;
        border-radius: 50%;
        background: #4CA600;
        box-shadow: 0 0 0 3px rgba(200, 243, 59, 0.45);
        display: inline-block;
    }

    .ros-topbar-right {
        display: flex;
        align-items: center;
        gap: 12px;
        font-family: var(--font-mono);
        font-size: 0.69rem;
        color: var(--ink-muted);
    }

    .ros-hero-grid {
        display: flex;
        align-items: flex-end;
        justify-content: space-between;
        flex-wrap: wrap;
        gap: 1.25rem;
        padding: 0.25rem 0 1.35rem 0;
    }

    .ros-hero-grid--compact {
        padding: 0.1rem 0 0.8rem 0;
    }

    .ros-hero-title {
        font-family: var(--font-display);
        font-size: clamp(2.15rem, 3.8vw, 3.05rem);
        font-weight: 700;
        letter-spacing: -0.04em;
        line-height: 1.05;
        color: var(--ink-primary);
        margin: 0 0 0.55rem 0;
    }

    .ros-hero-highlight {
        background: linear-gradient(180deg, transparent 62%, var(--accent-lime) 62%);
        padding: 0 3px;
    }

    .ros-hero-subtitle {
        font-size: 1rem;
        line-height: 1.55;
        color: var(--ink-secondary);
        max-width: 590px;
        margin: 0;
    }

    .ros-spec-strip {
        display: flex;
        align-items: stretch;
        gap: 8px;
        flex-wrap: wrap;
    }

    .ros-spec-pill {
        background: var(--bg-surface);
        border: 1px solid var(--border-hairline);
        border-radius: var(--r-md);
        padding: 0.5rem 0.8rem;
        min-width: 112px;
        box-shadow: var(--shadow-xs);
    }

    .ros-spec-val {
        font-family: var(--font-display);
        font-size: 0.92rem;
        font-weight: 700;
        color: var(--ink-primary);
        line-height: 1.2;
    }

    .ros-spec-key {
        font-family: var(--font-mono);
        font-size: 0.64rem;
        text-transform: uppercase;
        letter-spacing: 0.06em;
        color: var(--ink-muted);
        margin-top: 2px;
    }

    /* =====================================================================
       5. COMMAND-STYLE TOPIC INPUT & BUTTONS
       ===================================================================== */
    [data-testid="stVerticalBlockBorderWrapper"] {
        background: var(--bg-surface) !important;
        border: 1px solid var(--border-hairline) !important;
        border-radius: var(--r-lg) !important;
        box-shadow: var(--shadow-sm) !important;
    }

    .ros-input-eyebrow {
        display: flex;
        align-items: center;
        justify-content: space-between;
        font-family: var(--font-mono);
        font-size: 0.68rem;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        color: var(--ink-muted);
        margin-bottom: 0.5rem;
    }

    .ros-suggestions-label {
        font-family: var(--font-mono);
        font-size: 0.67rem;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        color: var(--ink-muted);
        margin: 0.65rem 0 0.45rem 0;
    }

    [data-testid="stTextInput"] input {
        background-color: var(--bg-canvas) !important;
        border: 1.5px solid var(--border-hairline) !important;
        border-radius: var(--r-md) !important;
        color: var(--ink-primary) !important;
        font-family: var(--font-body) !important;
        font-size: 1rem !important;
        padding: 0.78rem 1rem !important;
        transition: border-color 0.16s ease, box-shadow 0.16s ease, background-color 0.16s ease;
    }

    [data-testid="stTextInput"] input:focus {
        border-color: var(--ink-primary) !important;
        background-color: var(--bg-surface) !important;
        box-shadow: 0 0 0 3px rgba(200, 243, 59, 0.38) !important;
    }

    .stButton > button[kind="primary"] {
        background-color: var(--bg-obsidian) !important;
        color: #FFFFFF !important;
        border: 1px solid var(--bg-obsidian) !important;
        border-radius: var(--r-md) !important;
        font-family: var(--font-body) !important;
        font-weight: 600 !important;
        font-size: 0.92rem !important;
        padding: 0.68rem 1.2rem !important;
        min-height: 48px !important;
        transition: transform 0.14s ease, background-color 0.14s ease, box-shadow 0.14s ease !important;
        box-shadow: 0 2px 6px rgba(17, 17, 16, 0.14) !important;
    }

    .stButton > button[kind="primary"]:hover:not(:disabled) {
        background-color: #252522 !important;
        transform: translateY(-1px);
        box-shadow: 0 6px 14px rgba(17, 17, 16, 0.18) !important;
    }

    .stButton > button[kind="primary"]:disabled {
        opacity: 0.55 !important;
        cursor: not-allowed !important;
    }

    .stButton > button[kind="secondary"] {
        background-color: var(--bg-elevated) !important;
        color: var(--ink-primary) !important;
        border: 1px solid var(--border-hairline) !important;
        border-radius: var(--r-sm) !important;
        font-family: var(--font-body) !important;
        font-weight: 500 !important;
        font-size: 0.84rem !important;
        padding: 0.45rem 0.85rem !important;
        transition: all 0.14s ease !important;
    }

    .stButton > button[kind="secondary"]:hover:not(:disabled) {
        background-color: var(--accent-lime-tint) !important;
        border-color: #B4DD2A !important;
        color: var(--accent-lime-ink) !important;
    }

    [data-testid="stDownloadButton"] > button {
        background-color: var(--accent-lime) !important;
        color: var(--accent-lime-ink) !important;
        border: 1px solid #B0DC22 !important;
        border-radius: var(--r-sm) !important;
        font-family: var(--font-body) !important;
        font-weight: 600 !important;
        font-size: 0.85rem !important;
        padding: 0.5rem 0.95rem !important;
        transition: all 0.14s ease !important;
    }

    [data-testid="stDownloadButton"] > button:hover {
        background-color: var(--accent-lime-hover) !important;
        transform: translateY(-1px);
        box-shadow: 0 4px 10px rgba(176, 220, 34, 0.3) !important;
    }

    /* =====================================================================
       6. CONNECTED MULTI-AGENT PIPELINE FLOW
       ===================================================================== */
    .ros-section-header {
        display: flex;
        align-items: center;
        justify-content: space-between;
        flex-wrap: wrap;
        gap: 8px;
        margin: 1.15rem 0 0.7rem 0;
    }

    .ros-section-title {
        font-family: var(--font-display);
        font-size: 1rem;
        font-weight: 600;
        color: var(--ink-primary);
        letter-spacing: -0.02em;
    }

    .ros-section-meta {
        font-family: var(--font-mono);
        font-size: 0.7rem;
        color: var(--ink-muted);
    }

    .ros-pipeline-grid {
        display: grid;
        grid-template-columns: repeat(4, minmax(0, 1fr));
        gap: 12px;
        margin-bottom: 1.45rem;
    }

    .ros-stage-card {
        position: relative;
        overflow: hidden;
        background: var(--bg-surface);
        border: 1px solid var(--border-hairline);
        border-radius: var(--r-md);
        padding: 1rem 1rem 0.9rem 1rem;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        gap: 10px;
        box-shadow: var(--shadow-xs);
        transition: border-color 0.2s ease, transform 0.2s ease, box-shadow 0.2s ease;
    }

    .ros-stage-card:hover {
        border-color: var(--border-strong);
        box-shadow: var(--shadow-sm);
    }

    .ros-stage-card--running {
        border-color: #E2A83B;
        background: linear-gradient(180deg, #FFFDF5 0%, #FFFFFF 100%);
    }

    .ros-stage-card--running::before {
        content: "";
        position: absolute;
        top: 0;
        left: -60%;
        width: 60%;
        height: 3px;
        background: linear-gradient(90deg, transparent, #E08700, var(--accent-lime), transparent);
        animation: rosShimmer 1.6s ease-in-out infinite;
    }

    .ros-stage-card--completed {
        border-color: #B9DFC5;
    }

    .ros-stage-card--completed::before {
        content: "";
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 2.5px;
        background: #1D8C42;
    }

    .ros-stage-card--failed {
        border-color: #EABBB9;
    }

    .ros-stage-card--failed::before {
        content: "";
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 2.5px;
        background: #D6332C;
    }

    @keyframes rosShimmer {
        0% { left: -60%; }
        100% { left: 120%; }
    }

    .ros-stage-top {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 8px;
    }

    .ros-stage-id {
        display: flex;
        align-items: center;
        gap: 8px;
    }

    .ros-stage-icon {
        width: 30px;
        height: 30px;
        border-radius: 8px;
        background: var(--bg-canvas);
        border: 1px solid var(--border-hairline);
        display: flex;
        align-items: center;
        justify-content: center;
        color: var(--ink-primary);
        flex-shrink: 0;
    }

    .ros-stage-num {
        font-family: var(--font-mono);
        font-size: 0.72rem;
        font-weight: 500;
        color: var(--ink-muted);
    }

    .ros-stage-name {
        font-family: var(--font-display);
        font-size: 0.96rem;
        font-weight: 600;
        color: var(--ink-primary);
        margin: 2px 0 3px 0;
        line-height: 1.2;
    }

    .ros-stage-desc {
        font-size: 0.79rem;
        line-height: 1.45;
        color: var(--ink-secondary);
        margin: 0;
    }

    .ros-stage-foot {
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding-top: 8px;
        border-top: 1px solid #F3F1EA;
        font-family: var(--font-mono);
        font-size: 0.65rem;
        color: var(--ink-muted);
    }

    /* Status pill badges */
    .ros-badge {
        display: inline-flex;
        align-items: center;
        gap: 5px;
        font-family: var(--font-mono);
        font-size: 0.67rem;
        font-weight: 500;
        padding: 3px 8px;
        border-radius: 999px;
        white-space: nowrap;
    }

    .ros-badge-dot {
        width: 6px;
        height: 6px;
        border-radius: 50%;
        display: inline-block;
    }

    .ros-badge--idle { background: var(--st-idle-bg); color: var(--st-idle-ink); }
    .ros-badge--idle .ros-badge-dot { background: var(--st-idle-dot); }

    .ros-badge--running { background: var(--st-run-bg); color: var(--st-run-ink); }
    .ros-badge--running .ros-badge-dot {
        background: var(--st-run-dot);
        animation: rosPulse 1.2s ease-in-out infinite;
    }

    .ros-badge--completed { background: var(--st-done-bg); color: var(--st-done-ink); }
    .ros-badge--completed .ros-badge-dot { background: var(--st-done-dot); }

    .ros-badge--warning { background: var(--st-warn-bg); color: var(--st-warn-ink); }
    .ros-badge--warning .ros-badge-dot { background: var(--st-warn-dot); }

    .ros-badge--failed { background: var(--st-fail-bg); color: var(--st-fail-ink); }
    .ros-badge--failed .ros-badge-dot { background: var(--st-fail-dot); }

    @keyframes rosPulse {
        0%, 100% { opacity: 1; transform: scale(1); }
        50% { opacity: 0.35; transform: scale(0.75); }
    }

    /* =====================================================================
       7. EXECUTIVE RESULTS WORKSPACE & EDITORIAL PROSE
       ===================================================================== */
    .ros-run-card {
        display: flex;
        align-items: center;
        justify-content: space-between;
        flex-wrap: wrap;
        gap: 14px;
        background: var(--bg-obsidian);
        color: var(--ink-on-dark);
        border-radius: var(--r-md);
        padding: 1.05rem 1.3rem;
        margin-bottom: 1.15rem;
        box-shadow: var(--shadow-md);
    }

    .ros-run-kicker {
        font-family: var(--font-mono);
        font-size: 0.65rem;
        text-transform: uppercase;
        letter-spacing: 0.09em;
        color: var(--accent-lime);
        margin-bottom: 3px;
    }

    .ros-run-topic {
        font-family: var(--font-display);
        font-size: 1.18rem;
        font-weight: 600;
        color: #FFFFFF;
        letter-spacing: -0.02em;
        margin: 0;
    }

    .ros-run-chips {
        display: flex;
        align-items: center;
        flex-wrap: wrap;
        gap: 8px;
    }

    .ros-dark-chip {
        font-family: var(--font-mono);
        font-size: 0.7rem;
        color: #E2E0D8;
        background: rgba(255, 255, 255, 0.08);
        border: 1px solid rgba(255, 255, 255, 0.14);
        border-radius: 6px;
        padding: 4px 9px;
    }

    /* Segmented Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 6px;
        background: var(--bg-subtle);
        padding: 5px;
        border-radius: var(--r-md);
        border: 1px solid var(--border-hairline);
        margin-bottom: 1.15rem !important;
    }

    .stTabs [data-baseweb="tab"] {
        font-family: var(--font-body) !important;
        font-size: 0.87rem !important;
        font-weight: 500 !important;
        color: var(--ink-secondary) !important;
        background: transparent !important;
        border-radius: 8px !important;
        padding: 0.5rem 1.05rem !important;
        border: none !important;
    }

    .stTabs [aria-selected="true"] {
        color: var(--ink-primary) !important;
        font-weight: 600 !important;
        background: var(--bg-surface) !important;
        box-shadow: var(--shadow-xs) !important;
    }

    .stTabs [data-baseweb="tab-highlight"] {
        display: none !important;
    }

    .ros-doc-kicker {
        font-family: var(--font-mono);
        font-size: 0.69rem;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        color: var(--ink-muted);
        margin-bottom: 0.35rem;
    }

    /* Editorial prose inside report / critic containers */
    [data-testid="stVerticalBlockBorderWrapper"] .stMarkdown p {
        font-size: 0.96rem;
        line-height: 1.72;
        color: #232320;
    }

    [data-testid="stVerticalBlockBorderWrapper"] .stMarkdown blockquote {
        border-left: 3px solid var(--accent-lime-deep);
        background: var(--bg-canvas);
        padding: 0.6rem 1rem;
        border-radius: 0 var(--r-sm) var(--r-sm) 0;
        color: var(--ink-secondary);
    }

    .ros-source-banner {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 8px;
        background: var(--bg-subtle);
        border: 1px solid var(--border-hairline);
        border-radius: var(--r-sm);
        padding: 0.55rem 0.9rem;
        margin-bottom: 0.7rem;
    }

    .ros-source-title {
        font-family: var(--font-display);
        font-size: 0.9rem;
        font-weight: 600;
        color: var(--ink-primary);
    }

    .ros-source-meta {
        font-family: var(--font-mono);
        font-size: 0.69rem;
        color: var(--ink-muted);
    }

    /* Calm architectural empty state */
    .ros-empty-card {
        background: var(--bg-surface);
        border: 1px solid var(--border-hairline);
        border-radius: var(--r-lg);
        padding: 2.2rem 1.6rem;
        text-align: center;
        box-shadow: var(--shadow-xs);
    }

    .ros-empty-badge {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        width: 40px;
        height: 40px;
        border-radius: 10px;
        background: var(--bg-canvas);
        border: 1px solid var(--border-hairline);
        margin-bottom: 0.75rem;
        color: var(--ink-primary);
    }

    .ros-empty-title {
        font-family: var(--font-display);
        font-size: 1.08rem;
        font-weight: 600;
        color: var(--ink-primary);
        margin-bottom: 0.35rem;
    }

    .ros-empty-copy {
        font-size: 0.88rem;
        color: var(--ink-secondary);
        max-width: 500px;
        margin: 0 auto;
        line-height: 1.55;
    }

    [data-testid="stExpander"] {
        background: var(--bg-surface) !important;
        border: 1px solid var(--border-hairline) !important;
        border-radius: var(--r-md) !important;
    }

    /* =====================================================================
       8. RESPONSIVE BREAKPOINTS
       ===================================================================== */
    @media (max-width: 1024px) {
        .main .block-container {
            padding-left: 1.4rem !important;
            padding-right: 1.4rem !important;
        }
        .ros-pipeline-grid {
            grid-template-columns: repeat(2, minmax(0, 1fr));
        }
    }

    @media (max-width: 680px) {
        .main .block-container {
            padding-top: 1.2rem !important;
            padding-left: 1rem !important;
            padding-right: 1rem !important;
        }
        .ros-pipeline-grid {
            grid-template-columns: 1fr;
        }
        .ros-run-card {
            flex-direction: column;
            align-items: flex-start;
        }
    }
    </style>
    """
    return "\n".join(line.strip() for line in css.splitlines())