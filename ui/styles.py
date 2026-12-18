"""CYBERFIELD V2 — Contemporary Editorial × Precision Interface Visual System.

Exact V2 design tokens, geometric editorial typography (Manrope + Inter +
IBM Plex Mono), restrained CSS motion system (180-420ms easing), custom
navigation styling, asymmetric hero, editorial result index, and full
responsive coverage for 1440px, 768px, and 390px viewports.
"""

CSS = r"""
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Manrope:wght@500;600;700;800&family=IBM+Plex+Mono:wght@400;500;600&display=swap');

:root {
    --bg: #F7F7F5;
    --surface: #FFFFFF;
    --surface-subtle: #EFEFEA;
    --ink: #141414;
    --ink-secondary: #62635F;
    --ink-muted: #898A85;
    --border: #DDDED9;
    --accent: #C65D24;
    --accent-hover: #A84719;
    --accent-tint: #FBF1EB;
    --dark-bg: #171918;
    --dark-surface: #242625;
    --dark-border: #303331;
    --dark-ink: #F5F4EE;
    --dark-muted: #9A9C96;

    --font-display: 'Manrope', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
    --font-body: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
    --font-mono: 'IBM Plex Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;

    --ease-expo: cubic-bezier(0.16, 1, 0.3, 1);
    --ease-out: cubic-bezier(0.22, 1, 0.36, 1);
    --t-fast: 200ms;
    --t-med: 300ms;
    --t-page: 540ms;
}

/* ─── Choreographed Motion System (Blur-Dissolve + Expo-Out, GPU-Composited) */
@keyframes routeGlide {
    0% {
        opacity: 0;
        transform: translate3d(0, 18px, 0) scale(0.992);
        filter: blur(4px);
    }
    55% {
        filter: blur(0px);
    }
    100% {
        opacity: 1;
        transform: translate3d(0, 0, 0) scale(1);
        filter: blur(0px);
    }
}

@keyframes routeRevealSoft {
    0% {
        opacity: 0;
        transform: translate3d(0, 14px, 0) scale(0.985);
        filter: blur(3px);
    }
    100% {
        opacity: 1;
        transform: translate3d(0, 0, 0) scale(1);
        filter: blur(0px);
    }
}

@keyframes svgFloat {
    0%, 100% { transform: translate3d(0, 0, 0); }
    50% { transform: translate3d(0, -3px, 0); }
}

@keyframes svgOrbit {
    0% { transform: rotate(0deg); }
    100% { transform: rotate(360deg); }
}

@keyframes arrivalPulse {
    0% {
        box-shadow: 0 0 0 0 rgba(198, 93, 36, 0.34), 0 4px 18px rgba(198, 93, 36, 0.12);
        border-color: var(--accent);
    }
    65% {
        box-shadow: 0 0 0 6px rgba(198, 93, 36, 0.08), 0 4px 18px rgba(198, 93, 36, 0.06);
        border-color: var(--accent);
    }
    100% {
        box-shadow: 0 1px 2px rgba(20, 20, 20, 0.03);
        border-color: var(--border);
    }
}

@keyframes progressSweepPencarian {
    0% { transform: scaleX(0); opacity: 0.95; }
    65% { transform: scaleX(0.96); opacity: 0.9; }
    100% { transform: scaleX(1); opacity: 0; }
}

@keyframes progressSweepBandingkan {
    0% { transform: scaleX(0); opacity: 0.95; }
    65% { transform: scaleX(0.96); opacity: 0.9; }
    100% { transform: scaleX(1); opacity: 0; }
}

@keyframes progressSweepEvaluasi {
    0% { transform: scaleX(0); opacity: 0.95; }
    65% { transform: scaleX(0.96); opacity: 0.9; }
    100% { transform: scaleX(1); opacity: 0; }
}

@keyframes progressSweepMetodologi {
    0% { transform: scaleX(0); opacity: 0.95; }
    65% { transform: scaleX(0.96); opacity: 0.9; }
    100% { transform: scaleX(1); opacity: 0; }
}

@keyframes barGrowMap {
    0% { transform: scaleX(0); opacity: 0.4; }
    100% { transform: scaleX(1); opacity: 1; }
}

@keyframes barGrowPrec {
    0% { transform: scaleX(0); opacity: 0.4; }
    100% { transform: scaleX(1); opacity: 1; }
}

@keyframes barGrowRec {
    0% { transform: scaleX(0); opacity: 0.4; }
    100% { transform: scaleX(1); opacity: 1; }
}

@keyframes barGrowMrr {
    0% { transform: scaleX(0); opacity: 0.4; }
    100% { transform: scaleX(1); opacity: 1; }
}

@keyframes dotPop {
    0% { transform: scale(0); opacity: 0; }
    100% { transform: scale(1); opacity: 1; }
}

@keyframes signalFlow {
    0% {
        stroke-dashoffset: 180;
        opacity: 0.15;
    }
    35% {
        opacity: 0.95;
    }
    100% {
        stroke-dashoffset: 0;
        opacity: 0.15;
    }
}

@keyframes softPulse {
    0%, 100% {
        opacity: 0.45;
    }
    50% {
        opacity: 1;
    }
}

/* Soften Streamlit's abrupt stale-element dimming during route transitions */
[data-stale="true"],
[data-testid="stElementContainer"][data-stale="true"] {
    opacity: 0.88 !important;
    filter: blur(0.6px);
    transition: opacity 240ms var(--ease-expo), filter 240ms var(--ease-expo) !important;
}

/* Smooth scrolling across all Streamlit scroll containers */
html, body,
[data-testid="stAppViewContainer"],
section[data-testid="stMain"] {
    scroll-behavior: smooth !important;
}

#search-workspace {
    scroll-margin-top: 24px;
}

/* Collapse zero-height smooth-scroll bridge iframe container */
[data-testid="stElementContainer"]:has(iframe[height="0"]) {
    display: none !important;
    margin: 0 !important;
    padding: 0 !important;
}

/* Top viewport copper hairline transition indicator on every route switch */
.route-progress {
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 2.5px;
    background: var(--accent);
    transform-origin: left center;
    transform: scaleX(0);
    opacity: 0;
    pointer-events: none;
    z-index: 9999;
    will-change: transform, opacity;
}

.route-progress.route-pencarian {
    animation: progressSweepPencarian 620ms var(--ease-expo) forwards;
}

.route-progress.route-bandingkan {
    animation: progressSweepBandingkan 620ms var(--ease-expo) forwards;
}

.route-progress.route-evaluasi {
    animation: progressSweepEvaluasi 620ms var(--ease-expo) forwards;
}

.route-progress.route-metodologi {
    animation: progressSweepMetodologi 620ms var(--ease-expo) forwards;
}

/* Keyed route stage containers: choreographed expo-out entrance per page switch */
[class*="st-key-route_stage_"] > [data-testid="stElementContainer"],
[class*="st-key-route_stage_"] > [data-testid="stLayoutWrapper"],
[class*="st-key-route_stage_"] > [data-testid="stVerticalBlock"] > [data-testid="stElementContainer"],
[class*="st-key-route_stage_"] > [data-testid="stVerticalBlock"] > [data-testid="stLayoutWrapper"] {
    animation: routeGlide var(--t-page) var(--ease-expo) backwards;
}

[class*="st-key-route_stage_"] > :nth-child(2),
[class*="st-key-route_stage_"] > [data-testid="stVerticalBlock"] > :nth-child(2) {
    animation-delay: 55ms;
}

[class*="st-key-route_stage_"] > :nth-child(3),
[class*="st-key-route_stage_"] > [data-testid="stVerticalBlock"] > :nth-child(3) {
    animation-delay: 110ms;
}

[class*="st-key-route_stage_"] > :nth-child(4),
[class*="st-key-route_stage_"] > [data-testid="stVerticalBlock"] > :nth-child(4) {
    animation-delay: 165ms;
}

[class*="st-key-route_stage_"] > :nth-child(5),
[class*="st-key-route_stage_"] > [data-testid="stVerticalBlock"] > :nth-child(5) {
    animation-delay: 215ms;
}

[class*="st-key-route_stage_"] > :nth-child(n+6),
[class*="st-key-route_stage_"] > [data-testid="stVerticalBlock"] > :nth-child(n+6) {
    animation-delay: 260ms;
}

/* ─── Base & Streamlit Chrome Cleanup ─────────────────────────────────────── */
html {
    scroll-behavior: smooth;
}

html, body, [data-testid="stAppViewContainer"] {
    background: var(--bg) !important;
    color: var(--ink) !important;
    font-family: var(--font-body) !important;
    -webkit-font-smoothing: antialiased;
    overflow-x: hidden;
}

[data-testid="stAppViewContainer"] > .main {
    background: var(--bg) !important;
}

[data-testid="stHeader"] {
    display: none !important;
    pointer-events: none !important;
}

[data-testid="stDecoration"],
[data-testid="stToolbar"],
#MainMenu {
    display: none !important;
}

footer {
    visibility: hidden;
    height: 0;
}

.block-container {
    max-width: 1260px !important;
    padding: 14px 44px 52px !important;
}

h1, h2, h3, h4, p {
    color: var(--ink);
}

a:focus-visible,
button:focus-visible,
input:focus-visible,
select:focus-visible,
[tabindex]:focus-visible {
    outline: 2px solid var(--accent) !important;
    outline-offset: 2px !important;
}

/* ─── 3-Zone Editorial Product Navigation Bar ─────────────────────────────── */
[data-testid="stHorizontalBlock"]:has(.nav-brand) {
    border-bottom: 1px solid var(--border);
    padding: 2px 0 12px !important;
    margin-bottom: 10px !important;
    align-items: center !important;
    gap: 16px !important;
}

.nav-brand {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
}

.nav-brand-left {
    display: flex;
    align-items: center;
    gap: 11px;
}

.brand-mark {
    width: 30px;
    height: 30px;
    border-radius: 4px;
    background: var(--dark-bg);
    color: var(--dark-ink);
    font: 800 16px/1 var(--font-display);
    letter-spacing: -0.06em;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
}

.brand-mark span {
    color: var(--accent);
}

.brand-name {
    display: block;
    font: 800 15px/1.05 var(--font-display);
    letter-spacing: -0.02em;
    color: var(--ink);
}

.brand-sub {
    display: block;
    margin-top: 2px;
    font: 500 9.5px/1 var(--font-mono);
    letter-spacing: 0.11em;
    color: var(--ink-muted);
    text-transform: uppercase;
}

.mobile-status-pill {
    display: none;
    align-items: center;
    gap: 6px;
    font: 500 9.5px/1 var(--font-mono);
    letter-spacing: 0.08em;
    color: var(--ink-secondary);
    padding: 5px 8px;
    border: 1px solid var(--border);
    border-radius: 999px;
    background: var(--surface);
}

.nav-status {
    display: flex;
    align-items: center;
    justify-content: flex-end;
    gap: 9px;
    font: 500 10.5px/1.3 var(--font-mono);
    letter-spacing: 0.08em;
    color: var(--ink-secondary);
    text-transform: uppercase;
}

.status-dot {
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: var(--accent);
    display: inline-block;
    flex-shrink: 0;
    animation: softPulse 3s ease-in-out infinite;
}

/* Hide decorative radio circle on BOTH BaseWeb (<=1.57) and React Aria (>=1.58 Cloud) while preserving <input> */
[data-testid="stRadio"] {
    margin: 0 !important;
}

[data-testid="stRadio"] div[role="radiogroup"] label[data-baseweb="radio"] > div:first-child,
[data-testid="stRadio"] div[role="radiogroup"] label[data-testid="stRadioOption"] > div > div:first-child:not([data-testid="stMarkdownContainer"]) {
    display: none !important;
}

[data-testid="stRadio"] div[role="radiogroup"] label[data-baseweb="radio"] > div:last-child {
    padding-left: 0 !important;
}

/* Center navbar radio links */
[data-testid="stHorizontalBlock"]:has(.nav-brand) [data-testid="stRadio"] div[role="radiogroup"] {
    display: flex !important;
    justify-content: center !important;
    gap: 28px !important;
    border-bottom: none !important;
    padding: 0 !important;
    flex-wrap: nowrap !important;
}

[data-testid="stHorizontalBlock"]:has(.nav-brand) [data-testid="stRadio"] div[role="radiogroup"] label {
    position: relative;
    background: transparent !important;
    border: none !important;
    border-radius: 0 !important;
    padding: 10px 2px 11px !important;
    margin: 0 !important;
    min-height: 40px;
    display: inline-flex;
    align-items: center;
    cursor: pointer;
    transition: transform 180ms var(--ease-expo), opacity 180ms ease;
}

[data-testid="stHorizontalBlock"]:has(.nav-brand) [data-testid="stRadio"] div[role="radiogroup"] label:active {
    transform: translateY(1px) scale(0.985);
}

[data-testid="stHorizontalBlock"]:has(.nav-brand) [data-testid="stRadio"] div[role="radiogroup"] label::after {
    content: "";
    position: absolute;
    left: 0;
    right: 0;
    bottom: 0;
    height: 2px;
    background: var(--accent);
    transform: scaleX(0);
    transform-origin: left center;
    transition: transform 320ms var(--ease-expo), background 200ms ease;
}

[data-testid="stHorizontalBlock"]:has(.nav-brand) [data-testid="stRadio"] div[role="radiogroup"] label p {
    color: var(--ink-secondary) !important;
    font: 500 13.5px/1 var(--font-body) !important;
    letter-spacing: -0.005em;
    margin: 0 !important;
    transition: color 220ms var(--ease-expo);
}

[data-testid="stHorizontalBlock"]:has(.nav-brand) [data-testid="stRadio"] div[role="radiogroup"] label:hover p {
    color: var(--ink) !important;
}

[data-testid="stHorizontalBlock"]:has(.nav-brand) [data-testid="stRadio"] div[role="radiogroup"] label:hover::after {
    transform: scaleX(1);
}

[data-testid="stHorizontalBlock"]:has(.nav-brand) [data-testid="stRadio"] div[role="radiogroup"] label:has(input:checked) p,
[data-testid="stHorizontalBlock"]:has(.nav-brand) [data-testid="stRadio"] div[role="radiogroup"] label[data-selected="true"] p {
    color: var(--accent) !important;
    font-weight: 600 !important;
}

[data-testid="stHorizontalBlock"]:has(.nav-brand) [data-testid="stRadio"] div[role="radiogroup"] label:has(input:checked)::after,
[data-testid="stHorizontalBlock"]:has(.nav-brand) [data-testid="stRadio"] div[role="radiogroup"] label[data-selected="true"]::after {
    transform: scaleX(1);
}

[data-testid="stHorizontalBlock"]:has(.nav-brand) [data-testid="stRadio"] div[role="radiogroup"] label:has(input:focus-visible) {
    outline: 2px solid var(--accent);
    outline-offset: 3px;
}

/* ─── Compact Asymmetric Editorial Hero (62% / 38%) ───────────────────────── */
.hero-grid {
    display: grid;
    grid-template-columns: minmax(0, 1.42fr) minmax(320px, 0.94fr);
    gap: 36px;
    align-items: center;
    padding: 4px 0 16px;
}

.hero-left {
    animation: routeGlide 540ms var(--ease-expo) backwards;
}

.hero-right {
    animation: routeRevealSoft 620ms var(--ease-expo) 90ms backwards;
}

.eyebrow {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    font: 500 11px/1.4 var(--font-mono);
    letter-spacing: 0.12em;
    color: var(--ink-secondary);
    text-transform: uppercase;
}

.eyebrow-dot {
    width: 7px;
    height: 7px;
    background: var(--accent);
    display: inline-block;
    flex-shrink: 0;
}

.hero-left h1 {
    font: 800 clamp(2.8rem, 4.95vw, 4.8rem)/0.97 var(--font-display);
    letter-spacing: -0.045em;
    margin: 10px 0 14px !important;
    color: var(--ink);
}

.hero-left h1 em {
    font-style: normal;
    color: var(--accent);
}

.hero-left h1 .outline {
    color: transparent;
    -webkit-text-stroke: 1.5px var(--ink);
    paint-order: stroke fill;
}

.hero-lead {
    max-width: 54ch;
    font: 400 15px/1.6 var(--font-body);
    color: var(--ink-secondary);
    margin: 0 0 16px !important;
}

.hero-actions {
    display: flex;
    align-items: center;
    gap: 18px;
    flex-wrap: wrap;
}

.hero-cta {
    position: relative;
    overflow: hidden;
    isolation: isolate;
    display: inline-flex;
    align-items: center;
    gap: 10px;
    padding: 12px 22px;
    background: var(--accent);
    color: #FFFFFF !important;
    text-decoration: none !important;
    border-radius: 5px;
    font: 600 13.5px/1.2 var(--font-body);
    letter-spacing: -0.005em;
    transition: transform 240ms var(--ease-expo), box-shadow 260ms var(--ease-expo);
}

.hero-cta::before {
    content: "";
    position: absolute;
    inset: 0;
    background: var(--dark-bg);
    transform: translateX(-101%);
    transition: transform 360ms var(--ease-expo);
    z-index: -1;
}

.hero-cta:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 20px rgba(20, 20, 20, 0.14);
    color: #FFFFFF !important;
}

.hero-cta:hover::before {
    transform: translateX(0);
}

.hero-cta:active {
    transform: translateY(0) scale(0.975);
}

.hero-cta .cta-arrow {
    display: inline-block;
    transition: transform 280ms var(--ease-expo);
}

.hero-cta:hover .cta-arrow {
    transform: translateY(3px);
}

.hero-meta-inline {
    font: 500 11px/1.5 var(--font-mono);
    letter-spacing: 0.06em;
    color: var(--ink-muted);
}

/* Right Light Architectural SVG Retrieval Card */
.hero-diagram-card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 15px 16px 13px;
    color: var(--ink);
    box-shadow: 0 2px 10px rgba(20, 20, 20, 0.03);
    transition: border-color 280ms var(--ease-expo), transform 320ms var(--ease-expo), box-shadow 320ms var(--ease-expo);
}

.hero-diagram-card:hover {
    border-color: #C7C8C1;
    transform: translateY(-2px);
    box-shadow: 0 12px 28px rgba(20, 20, 20, 0.06);
}

.diagram-head {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    padding-bottom: 10px;
    border-bottom: 1px solid #ECECE7;
    margin-bottom: 8px;
}

.diagram-title {
    display: inline-flex;
    align-items: center;
    gap: 7px;
    font: 600 10px/1 var(--font-mono);
    letter-spacing: 0.11em;
    color: var(--ink);
}

.diagram-dot {
    width: 6px;
    height: 6px;
    border-radius: 50%;
    background: var(--accent);
    display: inline-block;
    animation: softPulse 2.6s ease-in-out infinite;
}

.diagram-spec {
    font: 500 10px/1 var(--font-mono);
    letter-spacing: 0.08em;
    color: var(--accent);
}

.pipeline-svg {
    width: 100%;
    height: auto;
    display: block;
}

.svg-signal {
    stroke-dasharray: 22 158;
    stroke-dashoffset: 180;
    animation: signalFlow 3.2s cubic-bezier(0.4, 0, 0.2, 1) infinite;
}

.svg-signal.s2 { animation-delay: 0.55s; }
.svg-signal.s3 { animation-delay: 1.1s; }
.svg-signal.s4 { animation-delay: 1.45s; }
.svg-signal.s5 { animation-delay: 1.95s; }
.svg-signal.s6 { animation-delay: 2.35s; }

.svg-float {
    animation: svgFloat 5.2s ease-in-out infinite;
}

.svg-float.f2 { animation-delay: 1.2s; }
.svg-float.f3 { animation-delay: 2.4s; }

.svg-orbit {
    transform-box: fill-box;
    transform-origin: center;
    animation: svgOrbit 26s linear infinite;
}

.svg-pulse {
    animation: softPulse 2.4s ease-in-out infinite;
}

.diagram-foot {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    padding-top: 9px;
    border-top: 1px solid #ECECE7;
    font: 500 9.5px/1.3 var(--font-mono);
    letter-spacing: 0.06em;
    color: var(--ink-muted);
}

.diagram-foot em {
    font-style: normal;
    color: var(--ink);
    font-weight: 600;
}

/* ─── Slim Research Metrics Strip ─────────────────────────────────────────── */
.metrics-strip {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    border-top: 1px solid var(--border);
    border-bottom: 1px solid var(--border);
    background: var(--surface);
    margin: 0 0 16px;
}

.metric-cell {
    padding: 12px 16px;
    border-right: 1px solid var(--border);
    position: relative;
    transition: background var(--t-fast) var(--ease-expo);
    animation: routeGlide 480ms var(--ease-expo) calc(80ms + var(--i, 0) * 45ms) backwards;
}

.metric-cell::before {
    content: "";
    position: absolute;
    top: -1px;
    left: 0;
    right: 0;
    height: 2px;
    background: var(--accent);
    transform: scaleX(0);
    transform-origin: left;
    transition: transform var(--t-med) var(--ease-out);
}

.metric-cell:hover {
    background: #FCFCFA;
}

.metric-cell:hover::before {
    transform: scaleX(1);
}

.metric-cell:last-child {
    border-right: none;
}

.metric-top {
    display: flex;
    align-items: baseline;
    gap: 8px;
}

.metric-cell b {
    font: 700 clamp(1.55rem, 2.3vw, 2.05rem)/1 var(--font-display);
    letter-spacing: -0.04em;
    color: var(--ink);
}

.metric-cell b .dim {
    font-size: 0.56em;
    color: var(--accent);
    margin-left: 1px;
}

.metric-label {
    font: 500 11px/1.3 var(--font-mono);
    letter-spacing: 0.07em;
    color: var(--ink-secondary);
    text-transform: uppercase;
    margin-top: 6px;
    display: block;
}

.metric-hint {
    display: block;
    margin-top: 3px;
    font: 400 11.5px/1.35 var(--font-body);
    color: var(--ink-muted);
    transition: color var(--t-fast) ease;
}

.metric-cell:hover .metric-hint {
    color: var(--ink-secondary);
}

/* ─── Section Headers ─────────────────────────────────────────────────────── */
.section-head {
    padding: 2px 0 12px;
    display: flex;
    align-items: flex-end;
    justify-content: space-between;
    gap: 24px;
    flex-wrap: wrap;
}

.section-head.page-intro {
    padding: 10px 0 22px;
    border-bottom: 1px solid var(--border);
    margin-bottom: 24px;
}

.section-head h2 {
    font: 700 clamp(1.85rem, 3.1vw, 2.55rem)/1.06 var(--font-display);
    letter-spacing: -0.04em;
    margin: 6px 0 4px !important;
    color: var(--ink);
}

.section-head p {
    font: 400 15px/1.6 var(--font-body);
    color: var(--ink-secondary);
    max-width: 60ch;
    margin: 0 !important;
}

.section-tag {
    font: 500 10.5px/1.3 var(--font-mono);
    letter-spacing: 0.1em;
    color: var(--accent);
    padding: 5px 10px;
    border: 1px solid #E7C7B4;
    background: var(--accent-tint);
    border-radius: 3px;
    text-transform: uppercase;
    white-space: nowrap;
}

/* ─── Search & Compare Workspace Console ──────────────────────────────────── */
[data-testid="stForm"] {
    border: 1px solid var(--border) !important;
    background: var(--surface) !important;
    border-radius: 6px !important;
    padding: 24px 26px 22px !important;
    box-shadow: 0 1px 2px rgba(20, 20, 20, 0.03) !important;
    transition: border-color 280ms var(--ease-expo), box-shadow 320ms var(--ease-expo);
}

[data-testid="stForm"].search-arrived {
    animation: arrivalPulse 1050ms var(--ease-expo) both;
}

.stTextInput label p,
.stSelectbox label p,
[data-testid="stForm"] [data-testid="stRadio"] > label p {
    font: 500 10.5px/1.3 var(--font-mono) !important;
    color: var(--ink-secondary) !important;
    letter-spacing: 0.09em !important;
    text-transform: uppercase;
    margin-bottom: 7px !important;
}

/* Search Input with subtle inline SVG magnifying glass */
[data-testid="stTextInputRootElement"] {
    position: relative;
    background: var(--bg) !important;
    border: 1px solid var(--border) !important;
    border-radius: 5px !important;
    min-height: 54px !important;
    align-items: center !important;
    padding-left: 40px !important;
    transition: border-color 200ms ease, background 200ms ease, box-shadow 200ms ease;
}

[data-testid="stTextInputRootElement"]::before {
    content: "";
    position: absolute;
    left: 14px;
    top: 50%;
    transform: translateY(-50%);
    width: 17px;
    height: 17px;
    pointer-events: none;
    background-repeat: no-repeat;
    background-size: contain;
    background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='18' height='18' viewBox='0 0 24 24' fill='none' stroke='%23898A85' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Ccircle cx='11' cy='11' r='7'/%3E%3Cpath d='m20 20-3.5-3.5'/%3E%3C/svg%3E");
    opacity: 0.9;
}

[data-testid="stTextInputRootElement"]:hover {
    border-color: #B8B9B2 !important;
    background: var(--surface) !important;
}

[data-testid="stTextInputRootElement"]:focus-within {
    border-color: var(--accent) !important;
    background: var(--surface) !important;
    box-shadow: 0 0 0 3px rgba(198, 93, 36, 0.14) !important;
}

[data-testid="stTextInputRootElement"] [data-baseweb="base-input"] {
    background: transparent !important;
    min-height: 52px !important;
    align-items: center !important;
}

.stTextInput input {
    font: 500 16px/1.4 var(--font-body) !important;
    background: transparent !important;
    color: var(--ink) !important;
    border: none !important;
    box-shadow: none !important;
    padding: 12px 14px 12px 4px !important;
    height: 52px !important;
}

.stTextInput input::placeholder {
    color: var(--ink-muted) !important;
}

/* Segmented Control for Methods (and Eval metric switcher) */
[data-testid="stForm"] [data-testid="stRadio"] div[role="radiogroup"],
[data-testid="stElementContainer"]:has(.eval-switcher-wrap) + [data-testid="stElementContainer"] [data-testid="stRadio"] div[role="radiogroup"] {
    display: inline-flex !important;
    gap: 6px !important;
    background: var(--bg);
    border: 1px solid var(--border);
    border-radius: 5px;
    padding: 4px !important;
    flex-wrap: wrap !important;
}

[data-testid="stForm"] [data-testid="stRadio"] div[role="radiogroup"] label,
[data-testid="stElementContainer"]:has(.eval-switcher-wrap) + [data-testid="stElementContainer"] [data-testid="stRadio"] div[role="radiogroup"] label {
    position: relative;
    background: transparent !important;
    border: 1px solid transparent !important;
    border-radius: 4px !important;
    padding: 8px 14px !important;
    margin: 0 !important;
    min-height: 38px;
    display: inline-flex;
    align-items: center;
    gap: 7px;
    cursor: pointer;
    transition: background 240ms var(--ease-expo), border-color 240ms var(--ease-expo), color 240ms var(--ease-expo), transform 180ms var(--ease-expo);
}

[data-testid="stForm"] [data-testid="stRadio"] div[role="radiogroup"] label:active,
[data-testid="stElementContainer"]:has(.eval-switcher-wrap) + [data-testid="stElementContainer"] [data-testid="stRadio"] div[role="radiogroup"] label:active {
    transform: scale(0.98);
}

[data-testid="stForm"] [data-testid="stRadio"] div[role="radiogroup"] label p,
[data-testid="stElementContainer"]:has(.eval-switcher-wrap) + [data-testid="stElementContainer"] [data-testid="stRadio"] div[role="radiogroup"] label p {
    color: var(--ink-secondary) !important;
    font: 500 13px/1.2 var(--font-body) !important;
    margin: 0 !important;
    transition: color var(--t-fast) ease;
}

[data-testid="stForm"] [data-testid="stRadio"] div[role="radiogroup"] label:hover,
[data-testid="stElementContainer"]:has(.eval-switcher-wrap) + [data-testid="stElementContainer"] [data-testid="stRadio"] div[role="radiogroup"] label:hover {
    background: var(--surface) !important;
    border-color: var(--border) !important;
}

[data-testid="stForm"] [data-testid="stRadio"] div[role="radiogroup"] label:hover p,
[data-testid="stElementContainer"]:has(.eval-switcher-wrap) + [data-testid="stElementContainer"] [data-testid="stRadio"] div[role="radiogroup"] label:hover p {
    color: var(--ink) !important;
}

[data-testid="stForm"] [data-testid="stRadio"] div[role="radiogroup"] label:has(input:checked),
[data-testid="stForm"] [data-testid="stRadio"] div[role="radiogroup"] label[data-selected="true"],
[data-testid="stElementContainer"]:has(.eval-switcher-wrap) + [data-testid="stElementContainer"] [data-testid="stRadio"] div[role="radiogroup"] label:has(input:checked),
[data-testid="stElementContainer"]:has(.eval-switcher-wrap) + [data-testid="stElementContainer"] [data-testid="stRadio"] div[role="radiogroup"] label[data-selected="true"] {
    background: var(--dark-bg) !important;
    border-color: var(--dark-bg) !important;
}

[data-testid="stForm"] [data-testid="stRadio"] div[role="radiogroup"] label:has(input:checked)::before,
[data-testid="stForm"] [data-testid="stRadio"] div[role="radiogroup"] label[data-selected="true"]::before,
[data-testid="stElementContainer"]:has(.eval-switcher-wrap) + [data-testid="stElementContainer"] [data-testid="stRadio"] div[role="radiogroup"] label:has(input:checked)::before,
[data-testid="stElementContainer"]:has(.eval-switcher-wrap) + [data-testid="stElementContainer"] [data-testid="stRadio"] div[role="radiogroup"] label[data-selected="true"]::before {
    content: "";
    width: 6px;
    height: 6px;
    border-radius: 50%;
    background: var(--accent);
    flex-shrink: 0;
    animation: dotPop 240ms var(--ease-expo) backwards;
}

[data-testid="stForm"] [data-testid="stRadio"] div[role="radiogroup"] label:has(input:checked) p,
[data-testid="stForm"] [data-testid="stRadio"] div[role="radiogroup"] label[data-selected="true"] p,
[data-testid="stElementContainer"]:has(.eval-switcher-wrap) + [data-testid="stElementContainer"] [data-testid="stRadio"] div[role="radiogroup"] label:has(input:checked) p,
[data-testid="stElementContainer"]:has(.eval-switcher-wrap) + [data-testid="stElementContainer"] [data-testid="stRadio"] div[role="radiogroup"] label[data-selected="true"] p {
    color: var(--dark-ink) !important;
    font-weight: 600 !important;
}

[data-testid="stForm"] [data-testid="stRadio"] div[role="radiogroup"] label:has(input:focus-visible),
[data-testid="stElementContainer"]:has(.eval-switcher-wrap) + [data-testid="stElementContainer"] [data-testid="stRadio"] div[role="radiogroup"] label:has(input:focus-visible) {
    outline: 2px solid var(--accent) !important;
    outline-offset: 2px !important;
}

/* Selectbox */
.stSelectbox div[data-baseweb="select"] > div {
    background: var(--bg) !important;
    border: 1px solid var(--border) !important;
    border-radius: 5px !important;
    min-height: 48px !important;
    align-items: center !important;
    transition: border-color var(--t-fast) ease;
}

.stSelectbox div[data-baseweb="select"] > div:hover {
    border-color: #B8B9B2 !important;
    background: var(--surface) !important;
}

.stSelectbox [data-baseweb="select"] {
    color: var(--ink) !important;
    font-family: var(--font-body) !important;
    font-size: 13.5px !important;
}

/* Signature Studio Buttons: Curtain-Sweep Primary + Accent-Edge Secondary */
.stButton button,
.stFormSubmitButton button {
    position: relative;
    overflow: hidden;
    isolation: isolate;
    font: 500 13px/1.3 var(--font-body) !important;
    border: 1px solid var(--border) !important;
    border-radius: 5px !important;
    box-shadow: none !important;
    min-height: 44px !important;
    padding: 9px 14px !important;
    background: var(--surface) !important;
    color: var(--ink) !important;
    transition: background 240ms var(--ease-expo), border-color 240ms var(--ease-expo), color 240ms var(--ease-expo), transform 240ms var(--ease-expo), box-shadow 260ms var(--ease-expo) !important;
}

.stButton button::before {
    content: "";
    position: absolute;
    left: 0;
    top: 0;
    bottom: 0;
    width: 3px;
    background: var(--accent);
    transform: scaleY(0);
    transform-origin: bottom center;
    transition: transform 280ms var(--ease-expo);
}

.stButton button:hover,
.stFormSubmitButton button:hover {
    background: var(--accent-tint) !important;
    border-color: var(--accent) !important;
    color: var(--accent) !important;
    transform: translateY(-2px);
    box-shadow: 0 6px 16px rgba(198, 93, 36, 0.09) !important;
}

.stButton button:hover::before {
    transform: scaleY(1);
}

.stButton button:active,
.stFormSubmitButton button:active {
    transform: translateY(0) scale(0.978) !important;
}

.stButton button p,
.stFormSubmitButton button p {
    font-size: 13px !important;
    color: inherit !important;
    margin: 0 !important;
    transition: transform 240ms var(--ease-expo);
}

.stButton button:hover p {
    transform: translateX(2px);
}

.stFormSubmitButton button[kind="primary"],
[data-testid="stFormSubmitButton"] button[kind="primaryFormSubmit"],
[data-testid="stFormSubmitButton"] button[data-testid="stBaseButton-primaryFormSubmit"] {
    background: var(--accent) !important;
    color: #FFFFFF !important;
    border-color: var(--accent) !important;
    min-height: 46px !important;
    padding: 11px 22px !important;
}

.stFormSubmitButton button[kind="primary"]::before,
[data-testid="stFormSubmitButton"] button[kind="primaryFormSubmit"]::before,
[data-testid="stFormSubmitButton"] button[data-testid="stBaseButton-primaryFormSubmit"]::before {
    content: "";
    position: absolute;
    inset: 0;
    background: var(--dark-bg);
    transform: translateX(-101%);
    transition: transform 360ms var(--ease-expo);
    z-index: -1;
}

.stFormSubmitButton button[kind="primary"] p,
[data-testid="stFormSubmitButton"] button[kind="primaryFormSubmit"] p,
[data-testid="stFormSubmitButton"] button[data-testid="stBaseButton-primaryFormSubmit"] p {
    color: #FFFFFF !important;
    font-weight: 600 !important;
}

.stFormSubmitButton button[kind="primary"]:hover,
[data-testid="stFormSubmitButton"] button[kind="primaryFormSubmit"]:hover,
[data-testid="stFormSubmitButton"] button[data-testid="stBaseButton-primaryFormSubmit"]:hover {
    background: var(--accent) !important;
    border-color: var(--dark-bg) !important;
    color: #FFFFFF !important;
    transform: translateY(-2px);
    box-shadow: 0 8px 20px rgba(20, 20, 20, 0.14) !important;
}

.stFormSubmitButton button[kind="primary"]:hover::before,
[data-testid="stFormSubmitButton"] button[kind="primaryFormSubmit"]:hover::before,
[data-testid="stFormSubmitButton"] button[data-testid="stBaseButton-primaryFormSubmit"]:hover::before {
    transform: translateX(0);
}

/* Active method description strip */
.method-strip {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 16px;
    margin-top: 12px;
    padding: 11px 16px;
    border: 1px solid var(--border);
    border-left: 3px solid var(--accent);
    border-radius: 4px;
    background: var(--surface);
    font: 400 13px/1.55 var(--font-body);
    color: var(--ink-secondary);
}

.method-strip strong {
    color: var(--ink);
}

.method-strip-tag {
    font: 600 10px/1.2 var(--font-mono);
    letter-spacing: 0.1em;
    color: var(--accent);
    white-space: nowrap;
}

.samples-label {
    font: 500 10.5px/1.3 var(--font-mono);
    color: var(--ink-muted);
    letter-spacing: 0.12em;
    margin: 20px 0 9px;
    text-transform: uppercase;
}

/* ─── Empty / Info Callout ────────────────────────────────────────────────── */
.empty-prompt {
    display: flex;
    align-items: flex-start;
    gap: 18px;
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 6px;
    margin: 26px 0 18px;
    padding: 24px 26px;
}

.empty-prompt strong {
    display: block;
    font: 700 17px/1.3 var(--font-display);
    letter-spacing: -0.02em;
    color: var(--ink);
}

.empty-prompt p {
    color: var(--ink-secondary);
    font: 400 14px/1.65 var(--font-body);
    max-width: 64ch;
    margin: 5px 0 0 !important;
}

.empty-icon {
    width: 38px;
    height: 38px;
    border-radius: 5px;
    background: var(--accent-tint);
    color: var(--accent);
    font: 600 19px/1 var(--font-display);
    display: grid;
    place-items: center;
    flex-shrink: 0;
}

/* ─── Editorial Search Results Index ──────────────────────────────────────── */
.results-divider {
    height: 1px;
    background: var(--ink);
    margin: 44px 0 22px;
}

.results-heading {
    display: flex;
    align-items: flex-end;
    justify-content: space-between;
    margin-bottom: 20px;
    gap: 20px;
}

.results-heading h2 {
    font: 700 clamp(1.9rem, 3.2vw, 2.9rem)/1.08 var(--font-display);
    letter-spacing: -0.04em;
    margin: 8px 0 5px !important;
    color: var(--ink);
}

.results-heading p {
    color: var(--ink-secondary);
    font: 400 14.5px/1.5 var(--font-body);
    margin: 0 !important;
}

.results-aside {
    font: 500 10.5px/1.7 var(--font-mono);
    color: var(--ink-muted);
    text-align: right;
    letter-spacing: 0.08em;
    flex-shrink: 0;
}

.count-pill {
    font: 600 13px/1 var(--font-mono);
    letter-spacing: 0.02em;
    background: var(--dark-bg);
    color: var(--dark-ink);
    border-radius: 999px;
    padding: 6px 12px;
    vertical-align: middle;
    display: inline-block;
    transform: translateY(-3px);
    margin-left: 8px;
}

.results-list {
    border-top: 1px solid var(--border);
}

.result-row {
    display: grid;
    grid-template-columns: 76px minmax(0, 1fr);
    gap: 24px;
    border-bottom: 1px solid var(--border);
    padding: 22px 16px 22px 12px;
    margin: 0;
    transition: background 240ms var(--ease-expo), box-shadow 240ms var(--ease-expo);
    animation: routeGlide 480ms var(--ease-expo) calc(min(var(--i, 0), 8) * 45ms) backwards;
}

.result-row:hover {
    background: var(--surface);
    box-shadow: inset 3px 0 0 var(--accent);
}

.result-index-col {
    display: flex;
    flex-direction: column;
    align-items: flex-start;
    gap: 8px;
    padding-top: 2px;
}

.result-rank-num {
    font: 700 26px/1 var(--font-display);
    letter-spacing: -0.04em;
    color: var(--ink);
}

.result-id {
    font: 500 10.5px/1.2 var(--font-mono);
    letter-spacing: 0.08em;
    padding: 3px 7px;
    border: 1px solid var(--border);
    border-radius: 3px;
    background: var(--bg);
    color: var(--ink-secondary);
}

.result-main-col h3,
.result-row.compact h3 {
    font: 700 clamp(1.3rem, 2vw, 1.65rem)/1.25 var(--font-display);
    letter-spacing: -0.025em;
    margin: 0 0 9px !important;
    word-break: break-word;
}

.result-main-col h3 a,
.result-row.compact h3 a {
    text-decoration: none !important;
    color: var(--ink) !important;
    display: inline;
    transition: color var(--t-fast) ease;
}

.result-main-col h3 a:hover,
.result-row.compact h3 a:hover {
    color: var(--accent) !important;
}

.link-arrow {
    font-size: 0.72em;
    display: inline-block;
    margin-left: 7px;
    color: var(--ink-muted);
    transition: transform var(--t-fast) var(--ease-out), color var(--t-fast) ease;
}

.result-main-col h3 a:hover .link-arrow,
.result-row.compact h3 a:hover .link-arrow {
    color: var(--accent);
    transform: translate(2px, -2px);
}

.result-snippet {
    max-width: 72ch;
    color: var(--ink-secondary);
    font: 400 14.5px/1.68 var(--font-body);
    margin: 0 0 14px !important;
    word-break: break-word;
}

.result-bottom {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 14px;
    flex-wrap: wrap;
    font: 500 11px/1.3 var(--font-mono);
    color: var(--ink-muted);
}

.result-source {
    display: inline-flex;
    align-items: center;
    gap: 7px;
}

.result-url-link {
    color: var(--ink-secondary) !important;
    text-decoration: none !important;
    transition: color var(--t-fast) ease;
}

.result-url-link:hover {
    color: var(--accent) !important;
    text-decoration: underline !important;
}

.meta-sep {
    color: var(--border);
}

.result-score-wrap {
    display: inline-flex;
    align-items: center;
    gap: 10px;
}

.score-meter {
    width: 48px;
    height: 4px;
    border-radius: 999px;
    background: var(--border);
    overflow: hidden;
    display: inline-block;
}

.score-meter-fill {
    display: block;
    height: 100%;
    background: var(--accent);
}

.result-score {
    color: var(--ink);
    font-weight: 600;
}

/* Compact comparison rows */
.result-row.compact {
    display: block;
    padding: 15px 10px 16px;
}

.result-row.compact .result-top {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 8px;
    margin-bottom: 8px;
}

.result-row.compact .result-top-left {
    display: flex;
    align-items: center;
    gap: 8px;
    flex-wrap: wrap;
}

.result-row.compact .result-rank {
    font: 700 13px/1 var(--font-mono);
    color: var(--ink);
}

.result-row.compact h3 {
    font-size: 16px !important;
    line-height: 1.32;
    margin-bottom: 7px !important;
}

.result-row.compact .result-snippet {
    font-size: 12.5px;
    line-height: 1.56;
    margin-bottom: 10px !important;
    display: -webkit-box;
    -webkit-line-clamp: 3;
    -webkit-box-orient: vertical;
    overflow: hidden;
}

.result-row.compact .result-bottom {
    font-size: 10px;
}

/* ─── Comparison View ─────────────────────────────────────────────────────── */
.compare-telemetry {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    background: var(--dark-bg);
    color: var(--dark-ink);
    border-radius: 6px;
    margin: 24px 0 16px;
    overflow: hidden;
}

.compare-telemetry > div {
    padding: 18px 20px;
    border-right: 1px solid var(--dark-border);
}

.compare-telemetry > div:last-child {
    border-right: none;
}

.compare-telemetry b {
    display: block;
    font: 700 26px/1.05 var(--font-display);
    letter-spacing: -0.04em;
    color: var(--dark-ink);
}

.compare-telemetry > div:last-child b {
    color: #E3976B;
}

.compare-telemetry span {
    display: block;
    margin-top: 6px;
    font: 500 10px/1.35 var(--font-mono);
    letter-spacing: 0.08em;
    color: var(--dark-muted);
}

.compare-note {
    margin: 0 0 22px;
    padding: 13px 18px;
    border: 1px solid var(--border);
    border-left: 3px solid var(--accent);
    border-radius: 4px;
    background: var(--surface);
    font: 400 13.5px/1.6 var(--font-body);
    color: var(--ink-secondary);
}

.compare-note strong {
    color: var(--ink);
}

.compare-col-head {
    padding: 16px 10px 13px;
    border-top: 2px solid var(--dark-bg);
    border-bottom: 1px solid var(--border);
    background: var(--surface);
}

.compare-col-head.accent-head {
    border-top-color: var(--accent);
}

.compare-col-head h3 {
    font: 700 20px/1.2 var(--font-display);
    letter-spacing: -0.03em;
    margin: 5px 0 3px !important;
    color: var(--ink);
}

.compare-col-sub {
    font: 400 12px/1.4 var(--font-body);
    color: var(--ink-muted);
    margin: 0 !important;
}

.overlap-badge {
    font: 600 9px/1 var(--font-mono);
    letter-spacing: 0.08em;
    padding: 3px 6px;
    border-radius: 3px;
    text-transform: uppercase;
}

.badge-all {
    background: var(--dark-bg);
    color: var(--dark-ink);
}

.badge-shared {
    background: var(--accent-tint);
    color: var(--accent);
}

.badge-unique {
    background: var(--bg);
    color: var(--ink-muted);
    border: 1px solid var(--border);
}

/* ─── Evaluation Dashboard ────────────────────────────────────────────────── */
.eval-feature {
    display: grid;
    grid-template-columns: 1.15fr 0.85fr;
    gap: 36px;
    background: var(--dark-bg);
    color: var(--dark-ink);
    padding: 34px 40px;
    border-radius: 6px;
    margin-bottom: 28px;
}

.eval-feature .eyebrow {
    color: var(--dark-muted);
}

.eval-feature-value {
    font: 800 clamp(3.4rem, 6.2vw, 6.2rem)/0.96 var(--font-display);
    letter-spacing: -0.055em;
    color: var(--dark-ink);
    margin-top: 12px;
}

.eval-feature-sub {
    font: 500 11px/1.4 var(--font-mono);
    letter-spacing: 0.1em;
    color: #E3976B;
    margin-top: 10px;
}

.eval-feature-right {
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 18px;
}

.eval-mini-grid {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 14px;
    border-bottom: 1px solid var(--dark-border);
    padding-bottom: 16px;
}

.eval-mini-grid b {
    display: block;
    font: 700 24px/1.1 var(--font-display);
    letter-spacing: -0.03em;
    color: var(--dark-ink);
}

.eval-mini-grid span {
    display: block;
    margin-top: 4px;
    font: 500 9.5px/1.4 var(--font-mono);
    letter-spacing: 0.08em;
    color: var(--dark-muted);
}

.eval-feature-text {
    color: #C4C6BF;
    font: 400 13.5px/1.68 var(--font-body);
    margin: 0 !important;
}

.table-kicker,
.chart-kicker {
    margin: 28px 0 11px;
}

.eval-bars {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 6px;
    padding: 12px 22px;
    margin-top: 12px;
}

.bar-row {
    display: grid;
    grid-template-columns: 30px 118px minmax(10px, 1fr) 64px;
    align-items: center;
    gap: 14px;
    padding: 13px 0;
    border-bottom: 1px solid var(--bg);
    animation: routeGlide 420ms var(--ease-expo) calc(var(--i, 0) * 55ms) backwards;
}

.bar-row:last-child {
    border-bottom: none;
}

.bar-rank {
    font: 500 11px var(--font-mono);
    color: var(--ink-muted);
}

.bar-label {
    font: 600 13.5px var(--font-body);
    color: var(--ink);
}

.bar-val {
    font: 600 12.5px var(--font-mono);
    text-align: right;
    color: var(--ink);
}

.bar-track {
    height: 12px;
    background: var(--surface-subtle);
    border-radius: 3px;
    overflow: hidden;
}

.bar-fill {
    height: 100%;
    background: var(--dark-bg);
    border-radius: 3px;
    transform-origin: left center;
    animation: barGrowMap 640ms var(--ease-expo) calc(90ms + var(--i, 0) * 60ms) backwards;
}

.bars-precision5 .bar-fill {
    animation-name: barGrowPrec;
}

.bars-recall5 .bar-fill {
    animation-name: barGrowRec;
}

.bars-mrr5 .bar-fill {
    animation-name: barGrowMrr;
}

.bar-fill.bar-lead {
    background: var(--accent);
}

.caveat {
    font: 400 13.5px/1.7 var(--font-body);
    color: var(--ink-secondary);
    border: 1px solid var(--border);
    border-left: 3px solid var(--accent);
    border-radius: 4px;
    background: var(--surface);
    margin: 24px 0 18px;
    padding: 16px 20px;
}

.caveat strong {
    color: var(--ink);
}

[data-testid="stDataFrame"] {
    border: 1px solid var(--border);
    border-radius: 6px;
    overflow: hidden;
    background: var(--surface);
}

/* ─── Methodology Page ────────────────────────────────────────────────────── */
.dark-spec-strip {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    background: var(--dark-bg);
    color: var(--dark-ink);
    border-radius: 6px;
    margin-bottom: 26px;
    overflow: hidden;
}

.dark-spec-strip > div {
    padding: 18px 20px;
    border-right: 1px solid var(--dark-border);
}

.dark-spec-strip > div:last-child {
    border-right: none;
}

.dark-spec-strip span {
    display: block;
    font: 500 9.5px/1.3 var(--font-mono);
    letter-spacing: 0.1em;
    color: var(--dark-muted);
    text-transform: uppercase;
}

.dark-spec-strip b {
    display: block;
    margin-top: 7px;
    font: 600 13.5px/1.35 var(--font-mono);
    color: var(--dark-ink);
    word-break: break-word;
}

.pipeline-strip {
    display: grid;
    grid-template-columns: repeat(5, minmax(0, 1fr));
    gap: 10px;
    margin: 0 0 28px;
}

.pipe-node {
    border: 1px solid var(--border);
    background: var(--surface);
    border-radius: 5px;
    padding: 15px 15px 16px;
    transition: border-color 220ms var(--ease-expo), transform 220ms var(--ease-expo);
    animation: routeGlide 460ms var(--ease-expo) calc(60ms + var(--i, 0) * 50ms) backwards;
}

.pipe-node:hover {
    border-color: var(--accent);
    transform: translateY(-2px);
}

.pipe-node span {
    display: block;
    font: 600 10px/1 var(--font-mono);
    letter-spacing: 0.1em;
    color: var(--accent);
    margin-bottom: 7px;
}

.pipe-node strong {
    display: block;
    font: 700 14.5px/1.25 var(--font-display);
    letter-spacing: -0.02em;
    color: var(--ink);
}

.pipe-node small {
    display: block;
    margin-top: 5px;
    font: 400 12px/1.45 var(--font-body);
    color: var(--ink-secondary);
}

.method-list {
    border-top: 1px solid var(--border);
    background: var(--surface);
    border-radius: 6px;
    border: 1px solid var(--border);
    padding: 4px 24px;
    margin-bottom: 24px;
}

.method-row {
    display: grid;
    grid-template-columns: 56px minmax(180px, 0.85fr) minmax(240px, 1.55fr);
    gap: 24px;
    border-bottom: 1px solid var(--bg);
    padding: 20px 0;
    align-items: start;
    animation: routeGlide 480ms var(--ease-expo) calc(80ms + var(--i, 0) * 45ms) backwards;
}

.method-row:last-child {
    border-bottom: none;
}

.method-row > span {
    font: 600 12px/1.4 var(--font-mono);
    color: var(--accent);
    padding-top: 3px;
}

.method-row h3 {
    font: 700 19px/1.25 var(--font-display);
    letter-spacing: -0.025em;
    margin: 0 !important;
    color: var(--ink);
}

.method-row p {
    font: 400 14.5px/1.7 var(--font-body);
    color: var(--ink-secondary);
    margin: 0 !important;
}

.matrix-grid {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 12px;
    margin-bottom: 24px;
}

.matrix-card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 5px;
    padding: 16px 16px 18px;
    transition: border-color 220ms var(--ease-expo), transform 220ms var(--ease-expo);
    animation: routeGlide 460ms var(--ease-expo) calc(80ms + var(--i, 0) * 50ms) backwards;
}

.matrix-card:hover {
    border-color: var(--accent);
    transform: translateY(-2px);
}

.matrix-card span {
    display: block;
    font: 600 9.5px/1.2 var(--font-mono);
    letter-spacing: 0.1em;
    color: var(--accent);
    margin-bottom: 6px;
}

.matrix-card h4 {
    font: 700 16px/1.2 var(--font-display);
    margin: 0 0 8px !important;
    color: var(--ink);
}

.matrix-card p {
    font: 400 12.5px/1.55 var(--font-body);
    color: var(--ink-secondary);
    margin: 0 !important;
}

/* ─── Footer Colophon ─────────────────────────────────────────────────────── */
.site-footer {
    border-top: 1px solid var(--ink);
    padding: 28px 0 12px;
    margin-top: 64px;
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    gap: 24px;
    color: var(--ink-secondary);
}

.site-footer > div:first-child {
    display: flex;
    flex-direction: column;
    gap: 5px;
}

.site-footer strong {
    font: 800 17px/1 var(--font-display);
    letter-spacing: -0.03em;
    color: var(--ink);
}

.site-footer span {
    font: 500 10px/1.4 var(--font-mono);
    letter-spacing: 0.1em;
    color: var(--ink-muted);
}

.site-footer > div:last-child {
    text-align: right;
    font: 500 10px/1.85 var(--font-mono);
    letter-spacing: 0.05em;
    color: var(--ink-secondary);
}

/* ─── Tablet Breakpoint (<= 960px, covers 768px) ──────────────────────────── */
@media (max-width: 960px) {
    .block-container {
        padding: 14px 24px 40px !important;
    }

    [data-testid="stHorizontalBlock"]:has(.nav-brand) {
        flex-wrap: wrap !important;
        gap: 10px !important;
    }

    .nav-status {
        display: none !important;
    }

    .mobile-status-pill {
        display: inline-flex;
    }

    [data-testid="stHorizontalBlock"]:has(.nav-brand) > [data-testid="stColumn"]:last-child,
    [data-testid="stHorizontalBlock"]:has(.nav-brand) > [data-testid="column"]:last-child {
        display: none !important;
    }

    [data-testid="stHorizontalBlock"]:has(.nav-brand) > [data-testid="stColumn"]:first-child,
    [data-testid="stHorizontalBlock"]:has(.nav-brand) > [data-testid="column"]:first-child,
    [data-testid="stHorizontalBlock"]:has(.nav-brand) > [data-testid="stColumn"]:nth-child(2),
    [data-testid="stHorizontalBlock"]:has(.nav-brand) > [data-testid="column"]:nth-child(2) {
        min-width: 100% !important;
        flex: 1 1 100% !important;
    }

    [data-testid="stHorizontalBlock"]:has(.nav-brand) [data-testid="stRadio"] div[role="radiogroup"] {
        justify-content: flex-start !important;
        gap: 24px !important;
    }

    .hero-grid {
        grid-template-columns: 1fr;
        gap: 24px;
        padding: 8px 0 22px;
    }

    .hero-left h1 {
        font-size: clamp(3.3rem, 7.8vw, 4.4rem);
    }

    .metrics-strip,
    .compare-telemetry,
    .dark-spec-strip,
    .matrix-grid {
        grid-template-columns: repeat(2, minmax(0, 1fr));
    }

    .metric-cell,
    .compare-telemetry > div,
    .dark-spec-strip > div {
        border-bottom: 1px solid var(--border);
    }

    .compare-telemetry > div,
    .dark-spec-strip > div {
        border-bottom-color: var(--dark-border);
    }

    .metric-cell:nth-child(2n),
    .compare-telemetry > div:nth-child(2n),
    .dark-spec-strip > div:nth-child(2n) {
        border-right: none;
    }

    .metric-cell:nth-last-child(-n+2),
    .compare-telemetry > div:nth-last-child(-n+2),
    .dark-spec-strip > div:nth-last-child(-n+2) {
        border-bottom: none;
    }

    .pipeline-strip {
        grid-template-columns: repeat(2, minmax(0, 1fr));
    }

    .method-row {
        grid-template-columns: 40px 1fr;
        gap: 8px 16px;
    }

    .method-row p {
        grid-column: 2;
    }

    .eval-feature {
        grid-template-columns: 1fr;
        padding: 26px 28px;
        gap: 22px;
    }

    /* Stack 3 comparison columns cleanly on tablet & mobile */
    [data-testid="stHorizontalBlock"]:has(.compare-col-head) {
        flex-wrap: wrap !important;
        gap: 20px !important;
    }

    [data-testid="stHorizontalBlock"]:has(.compare-col-head) > [data-testid="stColumn"],
    [data-testid="stHorizontalBlock"]:has(.compare-col-head) > [data-testid="column"] {
        min-width: 100% !important;
        flex: 1 1 100% !important;
    }
}

/* ─── Mobile Breakpoint (<= 640px, covers 390px) ──────────────────────────── */
@media (max-width: 640px) {
    .block-container {
        padding: 10px 16px 32px !important;
    }

    /* Compact full-width 2x2 navigation grid on mobile (never overlapping brand) */
    .nav-brand {
        padding-bottom: 10px !important;
        margin-bottom: 4px !important;
    }

    [data-testid="stHorizontalBlock"]:has(.nav-brand) [data-testid="stRadio"],
    [data-testid="stHorizontalBlock"]:has(.nav-brand) [data-testid="stRadio"] > div {
        width: 100% !important;
        display: block !important;
    }

    [data-testid="stHorizontalBlock"]:has(.nav-brand) [data-testid="stRadio"] div[role="radiogroup"] {
        display: grid !important;
        grid-template-columns: repeat(2, minmax(0, 1fr)) !important;
        gap: 8px !important;
        width: 100% !important;
    }

    [data-testid="stHorizontalBlock"]:has(.nav-brand) [data-testid="stRadio"] div[role="radiogroup"] label {
        width: 100% !important;
        background: var(--surface) !important;
        border: 1px solid var(--border) !important;
        border-radius: 4px !important;
        justify-content: center !important;
        padding: 10px 10px !important;
        min-height: 42px;
    }

    [data-testid="stHorizontalBlock"]:has(.nav-brand) [data-testid="stRadio"] div[role="radiogroup"] label::after {
        display: none !important;
    }

    [data-testid="stHorizontalBlock"]:has(.nav-brand) [data-testid="stRadio"] div[role="radiogroup"] label:has(input:checked),
    [data-testid="stHorizontalBlock"]:has(.nav-brand) [data-testid="stRadio"] div[role="radiogroup"] label[data-selected="true"] {
        background: var(--accent-tint) !important;
        border-color: var(--accent) !important;
    }

    .hero-left h1 {
        font-size: clamp(2.55rem, 11vw, 3.35rem);
        letter-spacing: -0.04em;
        margin: 12px 0 14px !important;
    }

    .hero-lead {
        font-size: 14.5px;
    }

    .hero-diagram-card {
        padding: 14px 14px 12px;
    }

    .diagram-foot {
        flex-direction: column;
        align-items: flex-start;
        gap: 4px;
    }

    .section-head h2 {
        font-size: 1.85rem;
    }

    [data-testid="stForm"] {
        padding: 16px 15px !important;
    }

    [data-testid="stForm"] [data-testid="stHorizontalBlock"] {
        flex-wrap: wrap !important;
    }

    [data-testid="stForm"] [data-testid="stColumn"],
    [data-testid="stForm"] [data-testid="column"] {
        min-width: 100% !important;
        flex: 1 1 100% !important;
    }

    [data-testid="stForm"] [data-testid="stRadio"] div[role="radiogroup"] {
        display: grid !important;
        grid-template-columns: repeat(2, minmax(0, 1fr)) !important;
        width: 100% !important;
    }

    [data-testid="stForm"] [data-testid="stRadio"] div[role="radiogroup"] label {
        justify-content: center;
        padding: 9px 8px !important;
    }

    .method-strip {
        flex-direction: column;
        align-items: flex-start;
        gap: 6px;
    }

    .results-heading {
        display: block;
    }

    .results-aside {
        display: none;
    }

    .result-row {
        grid-template-columns: 1fr;
        gap: 8px;
        padding: 18px 8px;
    }

    .result-index-col {
        flex-direction: row;
        align-items: center;
        gap: 10px;
    }

    .result-rank-num {
        font-size: 18px;
    }

    .result-main-col h3 {
        font-size: 1.3rem;
    }

    .result-snippet {
        font-size: 13.5px;
    }

    .score-meter {
        display: none;
    }

    .eval-feature {
        padding: 22px 20px;
    }

    .eval-feature-value {
        font-size: 3.1rem;
    }

    .bar-row {
        grid-template-columns: 22px 86px minmax(10px, 1fr) 54px;
        gap: 8px;
    }

    .pipeline-strip,
    .matrix-grid {
        grid-template-columns: 1fr;
    }

    .method-list {
        padding: 4px 16px;
    }

    .method-row {
        grid-template-columns: 32px 1fr;
        gap: 6px 10px;
    }

    .site-footer {
        flex-direction: column;
        margin-top: 44px;
        gap: 12px;
    }

    .site-footer > div:last-child {
        text-align: left;
    }
}

/* ─── Reduced Motion Accessibility ────────────────────────────────────────── */
@media (prefers-reduced-motion: reduce) {
    html {
        scroll-behavior: auto !important;
    }

    *, *::before, *::after {
        animation: none !important;
        transition: none !important;
    }
}
"""
