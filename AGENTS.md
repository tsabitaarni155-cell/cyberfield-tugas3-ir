# AGENTS.md — Cyberfield / Tugas 3 Information Retrieval

> These are binding project-level instructions for coding agents (including Antigravity).

## Mission
Implement and refine a **working, deployment-ready research demo website** for Tugas 3 / Modern Information Retrieval. The repository is a continuation of the *same* Tugas 1 corpus and Tugas 2 classical baselines. Improve UX and deployment without rewriting the research.

## Project identity
- Product name: **CYBERFIELD — Intelligence Search Lab**.
- Research source: **148 Indonesian cybersecurity articles** from Wikipedia Bahasa Indonesia.
- Ground truth: **15 fixed queries** stored in `evaluation/queries.csv`.
- Methods: **TF-IDF + Cosine**, **BM25**, **Semantic Search (Sentence Transformers multilingual MiniLM)**, **Hybrid RRF**.
- Model ID: `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`.
- Cached real embeddings: `cache/doc_embeddings.npz` plus `cache/manifest.json`.
- Language: Bahasa Indonesia; English permitted only in method names and micro-labels.

## Non-negotiable integrity guardrails
1. **Do not edit** `src/`, `data/`, `index/`, `evaluation/`, `cache/`, `results/`, or research formulas to make UI prettier. Read-only use is preferred.
2. Do not fabricate any ranking, result, document, metric, benchmark, model training, or external citation.
3. Never replace semantic inference with fake keywords, static CSV ranking, mock embeddings, a third-party LLM, or a different embedding model.
4. Maintain real integration to `ModernSearchEngine` in `src/modern_engine.py`.
5. For the same query/method/top-k, document IDs and order must stay identical to the baseline app. Scores across methods have incompatible scales; do not compare them as absolute quantities.
6. Do not re-train or fine-tune the Transformer just to serve the website. Cached document embeddings are already provided; query embeddings require the same pretrained model.
7. Do not expose Google tokens, service-account keys, Drive paths, cookies, or secrets in the public repository.
8. Do not delete, rename, force-push, or overwrite an existing GitHub repository without explicit authorization.

## Files agents are encouraged to edit
- `app.py`: Streamlit pages and interaction flow.
- `ui/styles.py`: global design tokens, responsive layout, component styles.
- `ui/`: presentation-only helpers.
- `.streamlit/config.toml`: theme.
- `README.md`, `DEPLOY.md`, `PROMPT_ANTIGRAVITY_CYBERFIELD.md`, `AGENTS.md`, `SKILL.md`.
- `tests/` for **additional** regression and UI helper tests (do not weaken existing tests).

## UX expectations
- Study https://www.copyhaste.app/ and https://www.identia.com/ as *design inspiration only*. The reference sites may be unavailable to automatic crawling; rely on observed design evidence, never invent site details.
- Unique visual identity: editorial, precise, minimal, spacious, high contrast, quiet motion.
- No copying logos, brand names, mascot/illustrations, copy, CSS, screens, or assets from reference websites.
- No stock security hacker imagery, fake AI diagrams, aurora gradients, ornamental 3D, glassmorphism, or excessive animations.
- Preserve accessible native controls and keyboard navigation. Style only their surroundings or component CSS.
- Desktop 1440px, tablet 768px, mobile 390px. No overflow.
- `prefers-reduced-motion`, proper focus styles, distinguishable hover/active states.
- Real UX: query submit, four methods, Top-5/10/15, sample queries, result titles linking to source, ranking comparison, evaluation dashboard, methodology.
- Sources and query strings must be HTML-escaped; external links must be validated, use `rel="noopener noreferrer"`.

## Technical acceptance tests
From repository root:

```bash
python -m pip install -r requirements-dev.txt
python -m pytest -q tests
python -m py_compile app.py ui/styles.py
streamlit run app.py
```

Manually confirm:
- Submit `injeksi SQL` with BM25; D32 should appear among the top results.
- Query `keamanan jaringan` for all four methods.
- Semantic and hybrid use the model and cached embeddings, not fabricated rankings.
- Select Top-5 and Top-10; results update.
- Compare BM25/Semantic/Hybrid in the same query.
- Evaluation numbers are sourced from `results/summary_at5.csv`.
- Empty queries and unknown terms are handled gracefully.
- App opens on a clean landing view with no automatic inference.
- Mobile test at 390px without horizontal scroll.

## Delivery discipline
- Preserve source data and experiments.
- Prefer small, reversible changes, with meaningful commits and readable code.
- If the runtime lacks Streamlit, internet, or the pretrained model, report exactly what could and could not be tested. Never pretend a public deployment or screenshot exists.
- For deployment use **Streamlit Community Cloud** with `app.py` as entrypoint; install from `requirements.txt`.
- Only report a public URL after you have actually deployed and opened it.
