# Test Report — CYBERFIELD V2 (Streamlit Editorial Redesign)

Date: 2026-12-18.

## Verified automatically
- `python -m py_compile app.py ui/styles.py ui/components.py`: **passed**.
- `python -m pytest -q tests`: **21 passed** (11 original backend tests in `tests/test_task3.py` + 10 UI, SVG architecture, escaping, manifest, CSV, and Streamlit `AppTest` tests in `tests/test_ui_helpers.py`).
- All 148 corpus URLs in `data/dataset_crawling_ir.csv` verified as `https://id.wikipedia.org/...` and pass `safe_url()`.
- Cached embeddings verified via `ModernSearchEngine.prepare_semantic()`: **148 × 384** document embeddings and **1,161 × 384** chunk embeddings; corpus SHA-256 unchanged.
- Real pretrained model `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` (384D) verified live against `results/ranking_comparison_at5.csv`:
  - `injeksi SQL` (BM25): **D32 at rank 1** (`['D32', 'D148', 'D147']`).
  - `keamanan jaringan` (Q01 Top-5): BM25 `['D12', 'D1', 'D51', 'D106', 'D120']`, Semantic `['D12', 'D1', 'D11', 'D45', 'D35']`, Hybrid RRF `['D12', 'D1', 'D11', 'D51', 'D120']` — 100% identical to Colab outputs (`matches_csv: True`).
  - `cara mencegah phishing` (Semantic): Rank 01 `D17` (*Pengelabuan*, cosine `0.73198`).
- `.streamlit/config.toml` configured with V2 palette tokens (`#F7F7F5` / `#FFFFFF` / `#141414` / `#C65D24`) and `fileWatcherType = "none"` to prevent Streamlit watcher stalls on lazy `transformers` modules.

## Verified visually in live Chromium (Playwright against `http://127.0.0.1:8501`)
- Desktop `1440×900`: 3-zone top navbar (zero click interception after hiding `stHeader`), compact asymmetric hero + SVG retrieval telemetry diagram + slim metrics strip + search input visible right at the fold (`search form top=813.9px`), segmented method control, editorial index results, 3-column Bandingkan with dark intersection telemetry, Evaluasi dark feature + table + segmented bar switcher, Metodologi dark manifest spec strip + 5-stage pipeline + method matrix — `scrollWidth == 1440`, **zero horizontal overflow**.
- Tablet `768×1024`: Clean stacked hero + diagram, 2×2 metric grids, clean stacked comparison columns — `scrollWidth == 768`, **zero horizontal overflow**.
- Mobile `390×844`: Full-width 2×2 mobile navigation grid below brand header (no overlap, not cramped onto 1 row), responsive hero & SVG diagram, 2×2 segmented method selector, stacked CTA — `scrollWidth == 390`, **zero horizontal overflow**.

## Research integrity confirmation
- Zero edits made to `src/`, `data/`, `index/`, `evaluation/`, `cache/`, or `results/`.
- All evaluation figures are read dynamically from `results/summary_at5.csv` and `results/metrics_at5.csv`.
