---
name: cyberfield-streamlit-ui
description: Design, test and deploy Cyberfield’s Streamlit user interface and research demo while preserving the original IR algorithms, cached embeddings, dataset, and evaluation. Use when editing UI/UX, testing, or deploying this project.
---

# CYBERFIELD UI Engineering Skill

This is a project-local skill for Antigravity and coding assistants. Read `AGENTS.md` before working.

## Use this skill when
- Redesigning Cyberfield's Streamlit UI/UX.
- Integrating search controls with existing IR backend methods.
- Auditing functionality, accessibility, or responsive behavior.
- Preparing GitHub / Streamlit Cloud deployment.

## Input artifacts
- `app.py`: existing working Streamlit app.
- `ui/styles.py`: editorial CSS and design tokens.
- `src/modern_engine.py`: method API and returned result schema.
- `results/summary_at5.csv`: source of truth for dashboard metrics.
- `cache/doc_embeddings.npz` and `cache/manifest.json`: verified document embeddings.
- `evaluation/queries.csv`: fixed 15-query ground truth.

## Step 1 — Inspect before editing
Read `README.md`, `AGENTS.md`, `app.py`, `ui/styles.py`, and `src/modern_engine.py`. Check installed dependencies, cache manifest, and existing tests. Record initial status. Preserve the research code.

## Step 2 — Design system
Create or refine a cohesive design system using high contrast neutral surfaces, one restrained warm accent, wide negative space and editorial typographic hierarchy. The references may inspire design principles, never copied output. Keep CSS scoped to app components. No brand or copyrighted assets from references.

## Step 3 — Wire functionality
Methods must dispatch to the real backend:

```python
engine = ModernSearchEngine(ROOT)
engine.prepare_semantic(show_progress=False)  # only for semantic/hybrid
hits = engine.search(query, "semantic", k=5)
```

Available methods: `bm25`, `tfidf`, `semantic`, `hybrid`. `engine.search` returns `rank`, `doc_id`, `title`, `url`, `score`, `snippet`, `crawl_date`. Render this data as received; never hardcode search results.

## Step 4 — Optimize inference
Use `st.cache_resource` for model/engine, lazy-load on first query, and reuse the cached document embeddings. Avoid building new embeddings on every search or page load. Explain that initial pretrained model download requires internet.

## Step 5 — Evaluation page
Read actual `results/summary_at5.csv` on page load. Display Precision@5, Recall@5, MRR@5, MAP@5 for all four methods. Ground-truth labels are topic based and have not been independently adjudicated; show this limitation.

## Step 6 — Accessibility & interaction QA
Check keyboard support, form labels, empty/error/loading states, safe links, HTML escaping, 390/768/1440 responsive layouts, reduced-motion preference, and that click targets are large enough. Run regression tests and verify no ranking drift.

## Step 7 — Deploy safely
Ship only necessary assets and configuration. Use `requirements.txt` for Cloud runtime and `requirements-dev.txt` for report generation/testing. Confirm the GitHub account/repository before pushing; never force push. In Streamlit Cloud set branch `main`, file `app.py`, Python 3.11 where offered. Check deployment logs and try live search before claiming success.

## Completion checklist
- [ ] Search works for all four methods.
- [ ] Top-k 5/10/15 works.
- [ ] Comparison works.
- [ ] Actual metrics match the CSV.
- [ ] No fabricated results.
- [ ] Dataset and embedding hashes remain unchanged.
- [ ] All backend tests pass.
- [ ] Mobile and desktop reviewed.
- [ ] Deployment instructions included.
- [ ] Public link provided only after actual deployment.
