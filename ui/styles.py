"""Cyberfield editorial visual system.

Inspired by principles of Swiss/editorial precision, modular rhythm, crisp
hairline borders, generous negative space, and restrained warm accents.
Zero copied assets, zero gradients/glassmorphism/glow, accessible focus &
reduced-motion support across 390px, 768px, and 1440px viewports.
"""

CSS = r"""
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:ital,opsz,wght@0,9..40,400;0,9..40,500;0,9..40,600;0,9..40,700;1,9..40,400&family=Space+Grotesk:wght@400;500;600;700&family=IBM+Plex+Mono:wght@400;500;600&display=swap');

:root {
    --ink: #111210;
    --ink-soft: #3a3d38;
    --mute: #5d605a;
    --paper: #f8f8f5;
    --surface: #f1f1ec;
    --surface-hover: #e9e9e2;
    --white: #ffffff;
    --line: #d8dad2;
    --line-strong: #111210;
    --accent: #c95f1e;
    --accent-bright: #d97836;
    --accent-soft: #f5e6db;
    --dark-bg: #151715;
    --dark-ink: #f5f4ef;
    --dark-mute: #b8bbb3;
    --font-display: 'Space Grotesk', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
    --font-body: 'DM Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
    --font-mono: 'IBM Plex Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
}

/* ─── Base reset & Streamlit chrome cleanup ───────────────────────────────── */
html, body, [data-testid="stAppViewContainer"] {
    background: var(--paper) !important;
    color: var(--ink) !important;
    font-family: var(--font-body) !important;
    -webkit-font-smoothing: antialiased;
    overflow-x: hidden;
}

[data-testid="stAppViewContainer"] > .main {
    background: var(--paper) !important;
}

[data-testid="stHeader"] {
    background: transparent !important;
    height: 0 !important;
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
    max-width: 1240px !important;
    padding: 20px 44px 48px !important;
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

/* ─── Masthead ────────────────────────────────────────────────────────────── */
.site-head {
    display: flex;
    align-items: center;
    justify-content: space-between;
    border-bottom: 1.5px solid var(--line-strong);
    padding: 12px 0 20px;
    gap: 24px;
}

.identity {
    display: flex;
    gap: 13px;
    align-items: center;
}

.identity-mark {
    font: 700 32px/1 var(--font-display);
    letter-spacing: -0.1em;
    display: flex;
    align-items: flex-end;
    color: var(--ink);
}

.identity-mark span {
    font-size: 32px;
    color: var(--accent);
    line-height: 0.72;
    transform: translateX(1px);
}

.identity-name {
    font: 700 19px/1.05 var(--font-display);
    letter-spacing: -0.045em;
    display: block;
    color: var(--ink);
}

.identity-caption {
    display: block;
    margin-top: 4px;
    color: var(--mute);
    font: 500 10px/1 var(--font-mono);
    letter-spacing: 0.13em;
}

.head-meta {
    font: 500 10.5px/1.5 var(--font-mono);
    letter-spacing: 0.08em;
    text-align: right;
    color: var(--ink-soft);
    display: flex;
    align-items: center;
    gap: 10px;
    flex-wrap: wrap;
    justify-content: flex-end;
}

.head-divider {
    color: #9da097;
}

.live-dot {
    display: inline-block;
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: #3d7d52;
    flex-shrink: 0;
}

/* ─── Primary navigation & metric switcher (st.radio as editorial tabs) ──── */
[data-testid="stRadio"] {
    margin: 0 !important;
}

[data-testid="stRadio"] div[role="radiogroup"] {
    width: 100% !important;
    gap: 26px !important;
    border-bottom: 1px solid var(--line);
    padding: 4px 0 0;
    flex-wrap: wrap;
}

[data-testid="stRadio"] div[role="radiogroup"] label[data-baseweb="radio"] {
    position: relative;
    background: transparent !important;
    border: none !important;
    border-radius: 0 !important;
    padding: 12px 2px 13px !important;
    margin: 0 !important;
    min-height: 44px;
    display: inline-flex;
    align-items: center;
    cursor: pointer;
    transition: color 180ms ease;
}

/* Hide only the decorative radio circle; keep native <input type="radio"> focusable */
[data-testid="stRadio"] div[role="radiogroup"] label[data-baseweb="radio"] > div:first-child {
    display: none !important;
}

[data-testid="stRadio"] div[role="radiogroup"] label[data-baseweb="radio"] > div:last-child {
    padding-left: 0 !important;
}

[data-testid="stRadio"] div[role="radiogroup"] label[data-baseweb="radio"] p {
    color: var(--mute) !important;
    font: 600 13.5px/1 var(--font-body) !important;
    letter-spacing: -0.01em;
    margin: 0 !important;
    transition: color 180ms ease;
}

[data-testid="stRadio"] div[role="radiogroup"] label[data-baseweb="radio"]:hover p {
    color: var(--ink) !important;
}

[data-testid="stRadio"] div[role="radiogroup"] label[data-baseweb="radio"]:has(input:checked) p {
    color: var(--ink) !important;
}

[data-testid="stRadio"] div[role="radiogroup"] label[data-baseweb="radio"]:has(input:checked) {
    box-shadow: inset 0 -2px 0 var(--ink);
}

[data-testid="stRadio"] div[role="radiogroup"] label[data-baseweb="radio"]:has(input:focus-visible) {
    outline: 2px solid var(--accent);
    outline-offset: 2px;
}

/* ─── Eyebrow & Editorial section headers ─────────────────────────────────── */
.eyebrow {
    font: 500 10.5px/1.5 var(--font-mono);
    letter-spacing: 0.13em;
    color: var(--mute);
    text-transform: uppercase;
    display: inline-flex;
    align-items: center;
    gap: 8px;
}

.eyebrow-square {
    display: inline-block;
    width: 8px;
    height: 8px;
    background: var(--accent);
    flex-shrink: 0;
}

.section-head {
    padding: 56px 0 22px;
}

.section-head.tight {
    padding: 40px 0 20px;
}

.section-head h2 {
    font: 600 clamp(2.1rem, 4vw, 3.7rem)/1.06 var(--font-display);
    letter-spacing: -0.055em;
    margin: 10px 0 10px !important;
    color: var(--ink);
}

.section-head p {
    font: 400 15.5px/1.65 var(--font-body);
    color: var(--mute);
    max-width: 660px;
    margin: 0 !important;
}

/* ─── Hero section ────────────────────────────────────────────────────────── */
.hero {
    padding: 54px 0 28px;
}

.hero h1 {
    font: 700 clamp(3.2rem, 7.6vw, 7.6rem)/0.96 var(--font-display);
    letter-spacing: -0.07em;
    margin: 18px 0 32px !important;
    color: var(--ink);
}

.hero h1 em {
    font-style: normal;
    color: var(--accent);
}

.hero h1 .outline {
    color: transparent;
    -webkit-text-stroke: 1.5px var(--ink);
    paint-order: stroke fill;
}

.hero-footer {
    display: flex;
    align-items: flex-end;
    justify-content: space-between;
    gap: 36px;
}

.hero-footer p {
    max-width: 620px;
    font: 400 17px/1.65 var(--font-body);
    color: var(--ink-soft);
    margin: 0 !important;
}

.hero-symbol {
    width: 78px;
    height: 78px;
    background: var(--dark-bg);
    border-radius: 50%;
    color: var(--paper);
    display: grid;
    place-items: center;
    flex-shrink: 0;
    transition: transform 200ms ease, background 200ms ease;
}

.hero-symbol span {
    font: 400 34px/1 var(--font-display);
    transform: translateY(-1px);
}

/* ─── Stats ledger ────────────────────────────────────────────────────────── */
.stats-row {
    margin-top: 34px;
    border-top: 1px solid var(--line);
    border-bottom: 1.5px solid var(--line-strong);
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
}

.stats-row > div {
    padding: 24px 20px 22px 0;
    border-right: 1px solid var(--line);
    margin-right: 20px;
}

.stats-row > div:last-child {
    border-right: none;
    margin-right: 0;
}

.stats-row b {
    display: block;
    font: 600 clamp(2rem, 3.5vw, 3.4rem)/1 var(--font-display);
    letter-spacing: -0.06em;
    color: var(--ink);
}

.stats-row span {
    display: block;
    font: 500 10.5px/1.5 var(--font-mono);
    letter-spacing: 0.08em;
    color: var(--mute);
    margin-top: 8px;
}

.stats-row b .dim {
    display: inline;
    font-size: 0.48em;
    margin-left: 2px;
    color: var(--accent);
}

/* ─── Search & Compare forms ──────────────────────────────────────────────── */
[data-testid="stForm"] {
    border: 1px solid var(--line) !important;
    background: var(--surface) !important;
    border-radius: 4px !important;
    padding: 24px 26px !important;
}

.stTextInput label p,
.stSelectbox label p,
[data-testid="stForm"] [data-testid="stRadio"] > label p {
    font: 500 11px/1.4 var(--font-mono) !important;
    color: var(--mute) !important;
    letter-spacing: 0.08em !important;
    text-transform: uppercase;
    margin-bottom: 6px !important;
}

[data-testid="stTextInputRootElement"] {
    background: var(--white) !important;
    border: 1px solid #cfd2ca !important;
    border-radius: 4px !important;
    min-height: 52px !important;
    align-items: center !important;
    transition: border-color 160ms ease, box-shadow 160ms ease;
}

[data-testid="stTextInputRootElement"]:hover {
    border-color: #9ea298 !important;
}

[data-testid="stTextInputRootElement"]:focus-within {
    border-color: var(--ink) !important;
    box-shadow: 0 0 0 2px rgba(201, 95, 30, 0.18) !important;
}

[data-testid="stTextInputRootElement"] [data-baseweb="base-input"] {
    background: transparent !important;
    min-height: 50px !important;
    align-items: center !important;
}

.stTextInput input {
    font: 500 17px/1.4 var(--font-display) !important;
    background: transparent !important;
    color: var(--ink) !important;
    border: none !important;
    box-shadow: none !important;
    padding: 12px 16px !important;
    height: 50px !important;
}

.stTextInput input::placeholder {
    color: #83867e !important;
}

/* Segmented method selector inside forms */
[data-testid="stForm"] [data-testid="stRadio"] div[role="radiogroup"] {
    gap: 8px !important;
    border-bottom: none !important;
    padding: 2px 0 0 !important;
    flex-wrap: wrap;
}

[data-testid="stForm"] [data-testid="stRadio"] div[role="radiogroup"] label[data-baseweb="radio"] {
    position: relative;
    background: var(--white) !important;
    border: 1px solid #cfd2ca !important;
    border-radius: 3px !important;
    padding: 10px 16px !important;
    min-height: 44px;
    display: inline-flex;
    align-items: center;
    cursor: pointer;
    box-shadow: none !important;
    transition: background 160ms ease, border-color 160ms ease, color 160ms ease;
}

[data-testid="stForm"] [data-testid="stRadio"] div[role="radiogroup"] label[data-baseweb="radio"] p {
    color: var(--ink-soft) !important;
    font: 600 12.5px/1.2 var(--font-body) !important;
    margin: 0 !important;
}

[data-testid="stForm"] [data-testid="stRadio"] div[role="radiogroup"] label[data-baseweb="radio"]:hover {
    border-color: var(--ink) !important;
    background: #fafaf7 !important;
}

[data-testid="stForm"] [data-testid="stRadio"] div[role="radiogroup"] label[data-baseweb="radio"]:has(input:checked) {
    background: var(--dark-bg) !important;
    border-color: var(--dark-bg) !important;
    box-shadow: none !important;
}

[data-testid="stForm"] [data-testid="stRadio"] div[role="radiogroup"] label[data-baseweb="radio"]:has(input:checked) p {
    color: var(--white) !important;
}

[data-testid="stForm"] [data-testid="stRadio"] div[role="radiogroup"] label[data-baseweb="radio"]:has(input:focus-visible) {
    outline: 2px solid var(--accent) !important;
    outline-offset: 2px !important;
}

.stSelectbox div[data-baseweb="select"] > div {
    background: var(--white) !important;
    border: 1px solid #cfd2ca !important;
    border-radius: 4px !important;
    min-height: 46px !important;
}

.stSelectbox [data-baseweb="select"] {
    color: var(--ink) !important;
    font-family: var(--font-body) !important;
}

/* Buttons */
.stButton button,
.stFormSubmitButton button {
    font: 600 13px/1.4 var(--font-body) !important;
    letter-spacing: 0.005em !important;
    border: 1px solid #c9ccc3 !important;
    border-radius: 3px !important;
    box-shadow: none !important;
    min-height: 45px !important;
    padding: 10px 16px !important;
    background: var(--white) !important;
    color: var(--ink) !important;
    transition: background 160ms ease, border-color 160ms ease, color 160ms ease, transform 160ms ease !important;
}

.stButton button:hover {
    background: var(--surface-hover) !important;
    border-color: var(--ink) !important;
    transform: translateY(-1px);
}

.stButton button p {
    font-size: 12.5px !important;
    color: inherit !important;
    margin: 0 !important;
}

.stFormSubmitButton button[kind="primary"],
[data-testid="stFormSubmitButton"] button[kind="primaryFormSubmit"],
[data-testid="stFormSubmitButton"] button[data-testid="stBaseButton-primaryFormSubmit"] {
    background: var(--dark-bg) !important;
    color: var(--white) !important;
    border-color: var(--dark-bg) !important;
    min-height: 48px !important;
    padding: 12px 24px !important;
}

.stFormSubmitButton button[kind="primary"] p,
[data-testid="stFormSubmitButton"] button[kind="primaryFormSubmit"] p,
[data-testid="stFormSubmitButton"] button[data-testid="stBaseButton-primaryFormSubmit"] p {
    color: var(--white) !important;
    font-weight: 600 !important;
}

.stFormSubmitButton button[kind="primary"]:hover,
[data-testid="stFormSubmitButton"] button[kind="primaryFormSubmit"]:hover,
[data-testid="stFormSubmitButton"] button[data-testid="stBaseButton-primaryFormSubmit"]:hover {
    background: var(--accent) !important;
    border-color: var(--accent) !important;
    color: var(--white) !important;
    transform: translateY(-1px);
}

/* Method info strip */
.method-strip {
    display: flex;
    align-items: baseline;
    justify-content: space-between;
    gap: 16px;
    margin-top: 12px;
    padding: 11px 14px;
    border-left: 2px solid var(--accent);
    background: #f3f3ee;
    font: 400 13px/1.55 var(--font-body);
    color: var(--ink-soft);
}

.method-strip-tag {
    font: 600 10px/1.3 var(--font-mono);
    letter-spacing: 0.1em;
    color: var(--accent);
    white-space: nowrap;
}

.samples-label {
    font: 500 10.5px/1.4 var(--font-mono);
    color: var(--mute);
    letter-spacing: 0.12em;
    margin: 24px 0 10px;
}

/* ─── Empty / Info prompt ─────────────────────────────────────────────────── */
.empty-prompt {
    display: flex;
    align-items: flex-start;
    gap: 20px;
    background: var(--surface);
    border: 1px solid var(--line);
    border-radius: 4px;
    margin: 34px 0 20px;
    padding: 28px 30px;
}

.empty-prompt strong {
    display: block;
    font: 600 18px/1.3 var(--font-display);
    letter-spacing: -0.03em;
    color: var(--ink);
}

.empty-prompt p {
    color: var(--mute);
    font: 400 14px/1.65 var(--font-body);
    max-width: 650px;
    margin: 6px 0 0 !important;
}

.empty-arrow {
    font: 500 34px/1 var(--font-display);
    color: var(--accent);
    flex-shrink: 0;
}

/* ─── Search results ──────────────────────────────────────────────────────── */
.results-divider {
    height: 1.5px;
    background: var(--line-strong);
    margin: 56px 0 26px;
}

.results-heading {
    display: flex;
    align-items: flex-end;
    justify-content: space-between;
    margin-bottom: 24px;
    gap: 20px;
}

.results-heading h2 {
    font: 600 clamp(2rem, 3.8vw, 3.8rem)/1.08 var(--font-display);
    letter-spacing: -0.06em;
    margin: 8px 0 6px !important;
    color: var(--ink);
}

.results-heading p {
    color: var(--ink-soft);
    font: 400 14.5px/1.55 var(--font-body);
    margin: 0 !important;
}

.results-aside {
    font: 500 10.5px/1.8 var(--font-mono);
    color: var(--mute);
    text-align: right;
    letter-spacing: 0.08em;
    flex-shrink: 0;
}

.count-pill {
    font: 500 14px/1 var(--font-mono);
    letter-spacing: 0;
    border: 1px solid var(--ink);
    border-radius: 999px;
    padding: 6px 11px;
    vertical-align: middle;
    display: inline-block;
    transform: translateY(-4px);
    margin-left: 6px;
}

.results-list {
    border-top: 1px solid var(--line);
}

.result-card {
    background: transparent;
    border-bottom: 1px solid var(--line);
    padding: 24px 0 24px;
    margin: 0;
    transition: background 160ms ease;
}

.result-top {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 12px;
    margin-bottom: 11px;
}

.result-top-left {
    display: flex;
    align-items: center;
    gap: 10px;
    flex-wrap: wrap;
}

.result-rank,
.result-id {
    font: 500 10.5px/1.4 var(--font-mono);
    letter-spacing: 0.09em;
    color: var(--mute);
}

.result-id {
    padding: 2px 7px;
    border: 1px solid var(--line);
    border-radius: 2px;
    background: var(--surface);
    color: var(--ink-soft);
}

.result-card h3 {
    font: 600 clamp(1.35rem, 2.1vw, 1.95rem)/1.22 var(--font-display);
    letter-spacing: -0.035em;
    margin: 0 0 11px !important;
    word-break: break-word;
}

.result-card h3 a {
    text-decoration: none !important;
    color: var(--ink) !important;
    transition: color 160ms ease;
}

.result-card h3 a:hover {
    color: var(--accent) !important;
}

.link-arrow {
    font-size: 0.68em;
    display: inline-block;
    margin-left: 8px;
    vertical-align: top;
    opacity: 0.55;
    transition: transform 180ms ease, opacity 180ms ease;
}

.result-card h3 a:hover .link-arrow {
    opacity: 1;
    transform: translate(2px, -2px);
}

.result-snippet {
    max-width: 74ch;
    color: var(--ink-soft);
    font: 400 14.5px/1.72 var(--font-body);
    margin: 0 0 16px !important;
    word-break: break-word;
}

.result-bottom {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 12px;
    flex-wrap: wrap;
    color: var(--mute);
    font: 500 10.5px/1.4 var(--font-mono);
    letter-spacing: 0.04em;
}

.result-score {
    color: var(--ink);
    font-weight: 600;
}

/* ─── Comparison view ─────────────────────────────────────────────────────── */
.compare-summary {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    border-top: 1.5px solid var(--line-strong);
    border-bottom: 1px solid var(--line);
    margin: 26px 0 16px;
}

.compare-summary > div {
    padding: 18px 16px 16px 0;
    border-right: 1px solid var(--line);
    margin-right: 16px;
}

.compare-summary > div:last-child {
    border-right: none;
    margin-right: 0;
}

.compare-summary b {
    display: block;
    font: 600 26px/1.05 var(--font-display);
    letter-spacing: -0.05em;
    color: var(--ink);
}

.compare-summary span {
    display: block;
    margin-top: 6px;
    font: 500 10px/1.4 var(--font-mono);
    letter-spacing: 0.08em;
    color: var(--mute);
}

.compare-note {
    margin: 0 0 24px;
    padding: 14px 18px;
    border-left: 3px solid var(--accent);
    background: var(--surface);
    font: 400 13.5px/1.65 var(--font-body);
    color: var(--ink-soft);
}

.compare-note strong {
    color: var(--ink);
}

.compare-col-head {
    padding: 18px 0 14px;
    border-bottom: 2px solid var(--line-strong);
    margin-bottom: 2px;
}

.compare-col-head h3 {
    font: 600 22px/1.15 var(--font-display);
    letter-spacing: -0.04em;
    margin: 6px 0 4px !important;
    color: var(--ink);
}

.compare-col-sub {
    font: 400 12px/1.45 var(--font-body);
    color: var(--mute);
    margin: 0 !important;
}

.result-card.compact {
    padding: 16px 0 17px;
}

.compact h3 {
    font-size: 16.5px !important;
    line-height: 1.3;
    margin-bottom: 8px !important;
}

.compact .result-snippet {
    font-size: 12.5px;
    line-height: 1.58;
    margin-bottom: 11px !important;
    display: -webkit-box;
    -webkit-line-clamp: 3;
    -webkit-box-orient: vertical;
    overflow: hidden;
}

.compact .result-bottom,
.compact .result-rank,
.compact .result-id {
    font-size: 9.5px;
}

.overlap-badge {
    font: 600 9px/1 var(--font-mono);
    letter-spacing: 0.08em;
    padding: 3px 6px;
    border-radius: 2px;
    text-transform: uppercase;
}

.badge-all {
    background: var(--dark-bg);
    color: var(--white);
}

.badge-shared {
    background: var(--accent-soft);
    color: var(--accent);
}

.badge-unique {
    background: var(--surface);
    color: var(--mute);
    border: 1px solid var(--line);
}

/* ─── Evaluation dashboard ────────────────────────────────────────────────── */
.eval-feature {
    display: grid;
    grid-template-columns: 1.15fr 0.85fr;
    gap: 40px;
    background: var(--dark-bg);
    color: var(--dark-ink);
    padding: 36px 42px;
    border-radius: 4px;
    margin-top: 16px;
}

.eval-feature .eyebrow {
    color: var(--dark-mute);
}

.eval-feature-value {
    font: 600 clamp(3.4rem, 6.8vw, 6.8rem)/0.98 var(--font-display);
    letter-spacing: -0.07em;
    color: var(--dark-ink);
    margin-top: 14px;
}

.eval-feature-sub {
    font: 500 11px/1.4 var(--font-mono);
    letter-spacing: 0.1em;
    color: #efaa72;
    margin-top: 10px;
}

.eval-feature-right {
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 20px;
}

.eval-mini-grid {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 14px;
    border-bottom: 1px solid #2b2e2b;
    padding-bottom: 18px;
}

.eval-mini-grid b {
    display: block;
    font: 600 24px/1.1 var(--font-display);
    letter-spacing: -0.04em;
    color: var(--dark-ink);
}

.eval-mini-grid span {
    display: block;
    margin-top: 4px;
    font: 500 9.5px/1.4 var(--font-mono);
    letter-spacing: 0.08em;
    color: var(--dark-mute);
}

.eval-feature-text {
    color: #c8cbc3;
    font: 400 13.5px/1.7 var(--font-body);
    margin: 0 !important;
}

.table-kicker,
.chart-kicker {
    margin: 34px 0 12px;
}

.eval-bars {
    border-top: 1px solid var(--line);
    border-bottom: 1px solid var(--line);
    padding: 12px 0 16px;
}

.bar-row {
    display: grid;
    grid-template-columns: 132px minmax(10px, 1fr) 62px;
    align-items: center;
    gap: 16px;
    margin: 15px 0;
    color: var(--ink-soft);
    font: 600 13px var(--font-body);
}

.bar-val {
    font: 500 12px var(--font-mono);
    text-align: right;
    color: var(--ink);
}

.bar-track {
    height: 16px;
    background: #e7e9e1;
    border-radius: 2px;
    overflow: hidden;
}

.bar-fill {
    height: 100%;
    background: var(--dark-bg);
    transition: width 220ms ease;
}

.bar-fill.bar-lead {
    background: var(--accent);
}

.caveat {
    font: 400 13.5px/1.75 var(--font-body);
    color: var(--ink-soft);
    border-left: 3px solid var(--accent);
    background: var(--surface);
    margin: 26px 0 20px;
    padding: 16px 22px;
}

.caveat strong {
    color: var(--ink);
}

[data-testid="stDataFrame"] {
    border: 1px solid var(--line);
    border-radius: 4px;
    overflow: hidden;
}

/* ─── Methodology page ────────────────────────────────────────────────────── */
.pipeline-strip {
    display: grid;
    grid-template-columns: repeat(5, minmax(0, 1fr));
    gap: 10px;
    margin: 10px 0 30px;
}

.pipe-node {
    border: 1px solid var(--line);
    background: var(--white);
    border-radius: 3px;
    padding: 14px 14px 15px;
    position: relative;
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
    font: 600 14.5px/1.25 var(--font-display);
    letter-spacing: -0.025em;
    color: var(--ink);
}

.pipe-node small {
    display: block;
    margin-top: 5px;
    font: 400 11.5px/1.45 var(--font-body);
    color: var(--mute);
}

.spec-grid {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    border-top: 1.5px solid var(--line-strong);
    border-bottom: 1px solid var(--line);
    margin: 0 0 32px;
}

.spec-grid > div {
    padding: 16px 16px 16px 0;
    border-right: 1px solid var(--line);
    margin-right: 16px;
}

.spec-grid > div:last-child {
    border-right: none;
    margin-right: 0;
}

.spec-grid span {
    display: block;
    font: 500 9.5px/1.4 var(--font-mono);
    letter-spacing: 0.1em;
    color: var(--mute);
    text-transform: uppercase;
}

.spec-grid b {
    display: block;
    margin-top: 6px;
    font: 600 15px/1.3 var(--font-mono);
    color: var(--ink);
    word-break: break-word;
}

.method-list {
    border-top: 1px solid var(--line);
}

.method-row {
    display: grid;
    grid-template-columns: 64px minmax(170px, 0.9fr) minmax(240px, 1.5fr);
    gap: 24px;
    border-bottom: 1px solid var(--line);
    padding: 24px 0;
    align-items: start;
}

.method-row > span {
    font: 600 12px/1.4 var(--font-mono);
    color: var(--accent);
    padding-top: 4px;
}

.method-row h3 {
    font: 600 clamp(19px, 2.2vw, 26px)/1.18 var(--font-display);
    letter-spacing: -0.04em;
    margin: 0 !important;
    color: var(--ink);
}

.method-row p {
    font: 400 14.5px/1.72 var(--font-body);
    color: var(--ink-soft);
    margin: 0 !important;
}

/* ─── Footer ──────────────────────────────────────────────────────────────── */
.site-footer {
    border-top: 1.5px solid var(--line-strong);
    padding: 32px 0 18px;
    margin-top: 76px;
    display: flex;
    justify-content: space-between;
    gap: 24px;
    color: var(--mute);
}

.site-footer > div:first-child {
    display: flex;
    flex-direction: column;
    gap: 6px;
}

.site-footer strong {
    font: 700 20px/1 var(--font-display);
    letter-spacing: -0.05em;
    color: var(--ink);
}

.site-footer span {
    font: 500 10px/1.4 var(--font-mono);
    letter-spacing: 0.1em;
}

.site-footer > div:last-child {
    text-align: right;
    font: 500 10px/1.85 var(--font-mono);
    letter-spacing: 0.05em;
}

/* ─── Tablet breakpoint (<= 960px, covers 768px cleanly) ──────────────────── */
@media (max-width: 960px) {
    .block-container {
        padding: 16px 24px 36px !important;
    }

    .hero {
        padding: 40px 0 22px;
    }

    .hero h1 {
        font-size: clamp(3rem, 8.8vw, 5.6rem);
    }

    .stats-row,
    .compare-summary,
    .spec-grid {
        grid-template-columns: repeat(2, minmax(0, 1fr));
    }

    .stats-row > div,
    .compare-summary > div,
    .spec-grid > div {
        margin-right: 12px;
        padding: 18px 12px 16px 0;
        border-bottom: 1px solid var(--line);
    }

    .stats-row > div:nth-child(2n),
    .compare-summary > div:nth-child(2n),
    .spec-grid > div:nth-child(2n) {
        border-right: none;
        margin-right: 0;
    }

    .stats-row > div:nth-last-child(-n+2),
    .compare-summary > div:nth-last-child(-n+2),
    .spec-grid > div:nth-last-child(-n+2) {
        border-bottom: none;
    }

    .pipeline-strip {
        grid-template-columns: repeat(2, minmax(0, 1fr));
    }

    .method-row {
        grid-template-columns: 44px 1fr;
        gap: 10px 16px;
    }

    .method-row p {
        grid-column: 2;
    }

    .eval-feature {
        grid-template-columns: 1fr;
        padding: 28px 30px;
        gap: 22px;
    }

    /* Prevent 3 cramped columns at 768px tablet width */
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

/* ─── Mobile breakpoint (<= 640px, covers 390px cleanly) ──────────────────── */
@media (max-width: 640px) {
    .block-container {
        padding: 12px 16px 32px !important;
    }

    .site-head {
        padding: 8px 0 14px;
        gap: 12px;
    }

    .head-meta {
        display: none;
    }

    .identity-mark {
        font-size: 28px;
    }

    .identity-name {
        font-size: 17px;
    }

    [data-testid="stRadio"] div[role="radiogroup"] {
        gap: 16px !important;
    }

    .hero {
        padding: 32px 0 18px;
    }

    .hero h1 {
        font-size: clamp(2.65rem, 12.2vw, 4.2rem);
        letter-spacing: -0.06em;
        margin: 14px 0 20px !important;
    }

    .hero-footer p {
        font-size: 14.5px;
    }

    .hero-symbol {
        display: none;
    }

    .stats-row b {
        font-size: 2.2rem;
    }

    .stats-row span {
        font-size: 9.5px;
    }

    .section-head {
        padding: 38px 0 16px;
    }

    .section-head h2 {
        font-size: 2rem;
    }

    [data-testid="stForm"] {
        padding: 18px 16px !important;
    }

    [data-testid="stForm"] [data-testid="stColumn"],
    [data-testid="stForm"] [data-testid="column"] {
        min-width: 100% !important;
        flex: 1 1 100% !important;
    }

    [data-testid="stForm"] [data-testid="stHorizontalBlock"] {
        flex-wrap: wrap !important;
    }

    .method-strip {
        flex-direction: column;
        gap: 4px;
    }

    .results-divider {
        margin: 36px 0 20px;
    }

    .results-heading {
        display: block;
    }

    .results-aside {
        display: none;
    }

    .result-card h3 {
        font-size: 1.38rem;
    }

    .result-snippet {
        font-size: 13.5px;
    }

    .eval-feature {
        padding: 22px 20px;
    }

    .eval-feature-value {
        font-size: 3.3rem;
    }

    .bar-row {
        grid-template-columns: 92px minmax(10px, 1fr) 54px;
        gap: 10px;
        font-size: 12px;
    }

    .pipeline-strip {
        grid-template-columns: 1fr;
    }

    .method-row {
        grid-template-columns: 36px 1fr;
        gap: 8px 12px;
        padding: 18px 0;
    }

    .method-row h3 {
        font-size: 19px;
    }

    .empty-prompt {
        padding: 20px 18px;
        gap: 14px;
    }

    .empty-arrow {
        font-size: 28px;
    }

    .site-footer {
        flex-direction: column;
        margin-top: 52px;
        gap: 14px;
    }

    .site-footer > div:last-child {
        text-align: left;
    }
}

/* ─── Reduced motion accessibility ────────────────────────────────────────── */
@media (prefers-reduced-motion: reduce) {
    *, *::before, *::after {
        animation: none !important;
        transition: none !important;
        scroll-behavior: auto !important;
    }
}
"""
