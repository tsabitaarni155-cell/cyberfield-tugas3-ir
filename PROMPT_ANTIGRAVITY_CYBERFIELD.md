# PROMPT ANTIGRAVITY — CYBERFIELD / TUGAS 3

Kamu adalah Senior Creative Frontend Engineer, Streamlit UI/UX Specialist, dan QA Engineer. Kamu bekerja **langsung pada repository yang sedang terbuka**. Bukan hanya memberi saran: baca file, implementasikan kode, jalankan pengujian, dan hasilkan website yang benar-benar berfungsi.

## A. Baca dokumen wajib dahulu
1. `AGENTS.md` (kontrak/larangan perubahan penelitian).
2. `SKILL.md` atau `.agents/skills/cyberfield-ui/SKILL.md` (workflow pelaksanaan).
3. `README.md` dan `DEPLOY.md`.
4. `app.py`, `ui/styles.py`, `src/modern_engine.py`, `src/semantic.py`.
5. `results/summary_at5.csv`, `evaluation/queries.csv`, dan `cache/manifest.json`.

**Jangan mulai dengan menciptakan ulang algoritma atau dataset.** Website sudah mempunyai backend IR nyata dan embedding dari eksperimen Colab. Jangan mengubah hasil penelitian.

## B. Goal dan konteks
Bangun pengalaman demo penelitian modern berjudul **CYBERFIELD — Intelligence Search Lab**, untuk proyek Tugas 3 Temu Kembali Informasi, Informatika UMM.

Dataset: 148 dokumen keamanan siber Wikipedia Bahasa Indonesia dari Tugas 1.

Baseline Tugas 2: BM25, TF-IDF + cosine similarity.

Modern Tugas 3: Sentence Transformers `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`, embedding 384 dimensi, 1.161 chunk yang sudah tersedia dalam cache.

Pengayaan: Hybrid Retrieval dengan RRF.

Evaluasi: 15 query, ground truth sama, metrik Precision@5, Recall@5, MRR@5, MAP@5. Angka harus dibaca dari file hasil, bukan diketik ulang atau dikarang.

## C. Referensi desain — pelajari, bukan tiru
- https://www.copyhaste.app/
- https://www.identia.com/

Pelajari secara kritis halaman referensi bila dapat diakses; jika situs tidak dapat diakses, katakan demikian dan gunakan prinsip desain umum yang relevan, bukan klaim seolah telah mengukur detailnya.

Target aesthetic:
- Editorial and expressive type scale, oversized headings with controlled kerning.
- Calm near-white/cream backgrounds, charcoal ink, restrained warm accent.
- Grid and whitespace form visual hierarchy; responsive modular layout.
- Thin outlines, elegant dividers, easy-to-scan datasets and result lists.
- Carefully curated microinteraction: hover, focus and loading feedback (150–250ms).
- Brand system unique to Cyberfield, not a clone of Copy Haste / Identia.

Avoid generic AI slop: no fake security stock photos, gradients, useless 3D, glass panels, over-rounded dashboards, glow, giant shadows, endless cards, auto-scrolling ticker, cursor trails or animation for decoration.

Typography direction: Space Grotesk or another licensed/free geometric display sans; DM Sans/Inter for body; IBM Plex Mono for method labels and metadata. Strong scale, readable body, ample line-height. Must work if external font loading fails.

Design tokens currently in `ui/styles.py`: #f8f8f5 background, #111210 ink, #dcded7 strokes, warm accent #d97836. Refine only if justified.

## D. Product structure / required behavior

### 1. Search / Pencarian
- Strong, editorial hero with project message, no marketing hype.
- Metrics intro: 148 documents, 4 retrieval methods, 384 embedding dimensions, 15 evaluation queries.
- Search field for keyword or full sentence query in Bahasa Indonesia.
- Real method selector: Semantic, Hybrid RRF, BM25, TF-IDF + Cosine.
- Top-k selector 5/10/15; keyboard submission.
- Clickable example queries: "injeksi SQL", "cara mencegah phishing", "keamanan jaringan", "autentikasi dua faktor".
- Honest loading state when the Sentence Transformers query encoder downloads/loads.
- Real ranked document output with title, doc_id, 5-digit score, source URL, relevant snippet.
- Empty-state and error-state without fake content.

### 2. Perbandingan
- User enters one query; compute BM25, Semantic Search, and Hybrid RRF using same query and corpus.
- Three-column editorial list on desktop; stack columns or use compact switching on mobile.
- Show overlap count based on actual returned `doc_id`.
- Explain that BM25/cosine/RRF scores have different numeric scales.

### 3. Evaluasi
- Read `results/summary_at5.csv` and render real Precision@5, Recall@5, MRR@5, MAP@5 for four methods.
- A restrained chart or bar comparison with high legibility.
- Detail per-query table from `results/metrics_at5.csv`.
- Important caveat: topic-based ground truth, not independent multi-annotator labels.

### 4. Metodologi
- Structured pipeline: Data Tugas 1 → preprocessing/index → classical BM25/TF-IDF → Sentence Transformers embeddings → cosine semantic → hybrid RRF → Top-k → evaluate.
- Concise explanations of chunking: 70 words, overlap 14, max 12 chunks/doc, 384-dimensional vectors.
- Identify model honestly as *pretrained inference*, not training from scratch.

### 5. Footer / identity
- Cyberfield branding, Informatika UMM, Wikipedia Bahasa Indonesia attribution and project year.
- Avoid using the original companies' logos, copy, mascot, or assets.

## E. Non-negotiable software rules
- Stay with **Streamlit** for GitHub/Streamlit Community Cloud deployment. Do not rewrite to Next.js unless expressly authorized.
- Keep `app.py` as the app entrypoint.
- Do not change algorithm formulas or modify `src/`, `cache/`, `index/`, `data/`, `evaluation/`, `results/`.
- Load model/engine via `@st.cache_resource`. Do not call `prepare_semantic()` on landing by default; lazy-load on first semantic/hybrid query.
- Query embedding must use same pretrained Sentence Transformers model as cached corpus.
- Do not alter document embeddings just to display search results.
- Use HTML escaping and validated external links (`https`, Wikipedia) for document titles/snippets.
- No client-side fake results; do not add canned backend responses as fallback.
- Do not leak token/API key, `.env`, private Google Drive paths, or credentials to GitHub.
- Add UI tests if helpful; never weaken original backend tests.

## F. QA and responsive testing
Test at 390, 768 and 1440px. No text collision or horizontal scroll, especially comparison columns. Check contrast, focus states, active navigation, clickable links, keyboard navigation and `prefers-reduced-motion`.

Run the following commands:

```bash
python -m pip install -r requirements-dev.txt
python -m pytest -q tests
python -m py_compile app.py ui/styles.py
streamlit run app.py
```

Manually verify query `injeksi SQL` with BM25 finds article D32; query `keamanan jaringan` works for all methods; Top-5 and Top-10 update; comparison page works; evaluation matches CSV; no-results message works.

If the environment has no internet/model weights and full semantic search cannot be tested, do not pretend it worked. Record blocker and test all available classical features.

## G. GitHub Tsabita + deployment
Target GitHub account: `tsabitaarni155-cell`. Desired new repository name: `cyberfield-tugas3-ir` (do not assume it exists). **Ask for the repository/permissions only if actually needed for the push step.** Do not upload to another account by accident, and never force-push into an unrelated repository.

Deployment target: Streamlit Community Cloud, branch `main`, entrypoint `app.py`, Python 3.11 where offered. Keep `cache/doc_embeddings.npz` and `cache/manifest.json` in repository; these are derived artifacts, not pretrained model weights. Pretrained model still downloads on first query in a clean Cloud environment.

Verify Cloud logs, live page and live search. Do not say deployed until a real public URL has been opened and tested. If access is unavailable, finish the implementation, repository files and deployment guide and clearly report what is pending.

## H. Required final output
Return a brief audit including:
- What code and style files changed.
- Which tested features succeeded/failed.
- 390/768/1440 screenshot evidence if browser available.
- Confirmation that research source and metrics remain unchanged.
- GitHub repository URL if push was successful.
- Public Streamlit URL if deployment succeeded.
- Remaining blockers, without claiming unperformed work.

**Implement the website directly. Keep the science intact. Polish the experience with restraint.**
