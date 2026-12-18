# Test Report — CYBERFIELD (Streamlit Edition)

Date: 2026-12-18.

## Verified automatically
- `python -m py_compile app.py ui/styles.py ui/components.py`: **passed**.
- `python -m pytest -q tests`: **20 passed** (11 original backend tests in `tests/test_task3.py` + 9 UI helper, security-escaping, manifest, and Streamlit `AppTest` end-to-end tests in `tests/test_ui_helpers.py`).
- All 148 corpus URLs in `data/dataset_crawling_ir.csv` verified as `https://id.wikipedia.org/...` and pass `safe_url()`.
- Cached embeddings verified via `ModernSearchEngine.prepare_semantic()`: **148 × 384** document embeddings and **1,161 × 384** chunk embeddings; corpus SHA-256 matches `cache/manifest.json`.
- Real pretrained model `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` (384D) loaded and executed live without retraining:
  - Query `injeksi SQL` (BM25): **D32 at rank 1** (`['D32', 'D148', 'D147']`).
  - Query `keamanan jaringan` (Q01 Top-5) verified bit-for-bit against `results/ranking_comparison_at5.csv`:
    - BM25: `['D12', 'D1', 'D51', 'D106', 'D120']` (`matches_csv: True`)
    - TF-IDF + Cosine: `['D12', 'D1', 'D38', 'D137', 'D55']`
    - Semantic Search: `['D12', 'D1', 'D11', 'D45', 'D35']` (`matches_csv: True`)
    - Hybrid RRF: `['D12', 'D1', 'D11', 'D51', 'D120']` (`matches_csv: True`)
- Top-k selector (`5` / `10` / `15`) updates result counts accurately (`Top-5` vs `Top-10` verified).
- Empty query submission displays validation warning; unknown lexical term (`xyzqwerty987654321`) displays clean empty state without fabricated results.
- Evaluation page renders actual figures from `results/summary_at5.csv` (Hybrid RRF MAP@5 `0.6944`, Semantic Recall@5 `0.7400`, Semantic Precision@5 `0.3867`, MRR@5 `1.0000`) and per-query table from `results/metrics_at5.csv`.

## Verified visually in live Chromium (Playwright against `http://127.0.0.1:8501`)
- Desktop `1440×900`: Landing, BM25 results, Semantic results, Hybrid RRF results, 3-column Bandingkan, Evaluasi, Metodologi — `scrollWidth == innerWidth (1440)`, **zero horizontal overflow**.
- Tablet `768×1024`: Landing and Bandingkan (clean vertical stacking below 960px, 2×2 stat/overlap ledgers) — `scrollWidth == innerWidth (768)`, **zero horizontal overflow**.
- Mobile `390×844`: Landing, BM25 results, and Bandingkan (single-row editorial nav, vertically aligned input, stacked form & CTA) — `scrollWidth == innerWidth (390)`, **zero horizontal overflow**.
- Accessibility verified: HTML escaping on all dynamic text, `rel="noopener noreferrer"` on Wikipedia links, native `<input type="radio">` preserved for keyboard focus while hiding decorative circles, explicit `:focus-visible` outlines, and `prefers-reduced-motion` support.

## Research integrity confirmation
- Zero edits made to `src/`, `data/`, `index/`, `evaluation/`, `cache/`, or `results/`.
- SHA-256 hashes of dataset, inverted index, ground truth, embedding cache, manifest, and evaluation CSVs remain unchanged.

## Pending external deployment
- Target GitHub repository `https://github.com/tsabitaarni155-cell/cyberfield-tugas3-ir` does not exist yet (`remote: Repository not found`), and authentication for account `tsabitaarni155-cell` is not configured in this local environment.
- Local Git repository is initialized on branch `main` with clean commit history and `origin` configured; push and Streamlit Community Cloud deployment remain pending repository creation and sign-in by the account owner.
