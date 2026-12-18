"""CYBERFIELD — Modern Information Retrieval Research Demo (Task 3).

Research algorithms, corpus, cached embeddings, and evaluation outputs are
imported unchanged from src/, cache/, evaluation/, and results/.
"""
from __future__ import annotations

from pathlib import Path

import pandas as pd
import streamlit as st

from src.modern_engine import ModernSearchEngine
from ui.components import (
    METHOD_META,
    METHODS,
    SAMPLE_QUERIES,
    compute_comparison_stats,
    esc,
    load_manifest_summary,
    render_metric_bars,
    render_results_list,
)
from ui.styles import CSS

ROOT = Path(__file__).resolve().parent

st.set_page_config(
    page_title="CYBERFIELD — Intelligence Search Lab",
    page_icon="⌕",
    layout="wide",
    initial_sidebar_state="collapsed",
)
st.markdown(f"<style>{CSS}</style>", unsafe_allow_html=True)


@st.cache_resource(show_spinner=False)
def get_engine(need_semantic: bool = False) -> ModernSearchEngine:
    """Cache the search engine; lazy-load semantic embeddings/model only when needed."""
    engine = ModernSearchEngine(ROOT)
    if need_semantic:
        # Uses verified cached document embeddings (cache/doc_embeddings.npz).
        # The pretrained Sentence Transformers model encodes queries on demand
        # and is never retrained or fine-tuned here.
        engine.prepare_semantic(show_progress=False)
    return engine


def execute_search(query: str, method: str, k: int) -> list[dict]:
    need_sem = method in {"semantic", "hybrid"}
    spinner_msg = (
        "Menjalankan inferensi semantik… pemuatan pertama model Transformer membutuhkan unduhan bobot pretrained."
        if need_sem
        else "Mencari pada inverted index korpus keamanan siber…"
    )
    with st.spinner(spinner_msg):
        engine = get_engine(need_sem)
        return engine.search(query, method, k)


def render_section_heading(kicker: str, title: str, description: str = "", tight: bool = False) -> None:
    cls = "section-head tight" if tight else "section-head"
    st.markdown(
        f'<section class="{cls}"><div class="eyebrow"><span class="eyebrow-square"></span>'
        f"{esc(kicker)}</div><h2>{esc(title)}</h2><p>{esc(description)}</p></section>",
        unsafe_allow_html=True,
    )


def on_sample_query(sample: str) -> None:
    st.session_state["query_input"] = sample
    st.session_state["submitted_query"] = sample


def on_clear_search() -> None:
    st.session_state["query_input"] = ""
    st.session_state["submitted_query"] = ""


def on_sample_compare(sample: str) -> None:
    st.session_state["compare_input"] = sample
    st.session_state["submitted_compare"] = sample


# ─── Masthead & Navigation ────────────────────────────────────────────────────
st.markdown(
    '<header class="site-head">'
    '<div class="identity">'
    '<div class="identity-mark" aria-hidden="true">C<span>·</span></div>'
    '<div><span class="identity-name">CYBERFIELD</span>'
    '<span class="identity-caption">INTELLIGENCE SEARCH LAB</span></div>'
    "</div>"
    '<div class="head-meta"><span class="live-dot" aria-hidden="true"></span>'
    '<span>MODERN IR / TUGAS 03</span>'
    '<span class="head-divider">/</span>'
    '<span>UMM INFORMATIKA · 2026</span></div>'
    "</header>",
    unsafe_allow_html=True,
)

page = st.radio(
    "Navigasi halaman",
    ["Pencarian", "Bandingkan", "Evaluasi", "Metodologi"],
    horizontal=True,
    label_visibility="collapsed",
    key="page_nav",
)

# ─── Page 1: Pencarian ────────────────────────────────────────────────────────
if page == "Pencarian":
    st.markdown(
        '<section class="hero">'
        '<div class="eyebrow"><span class="eyebrow-square"></span>'
        "MODERN INFORMATION RETRIEVAL / 001</div>"
        '<h1>Lebih dari <em>kata.</em><br>Temukan <span class="outline">makna.</span></h1>'
        '<div class="hero-footer">'
        "<p>Laboratorium temu kembali informasi untuk korpus 148 artikel keamanan siber "
        "Wikipedia Bahasa Indonesia—menghubungkan pencocokan leksikal klasik, pencarian "
        "semantik berbasis Transformer, dan fusi peringkat Hybrid RRF.</p>"
        '<div class="hero-symbol" aria-hidden="true"><span>↗</span></div>'
        "</div>"
        "</section>",
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="stats-row">'
        "<div><b>148</b><span>ARTIKEL TERINDEKS</span></div>"
        "<div><b>04</b><span>METODE RETRIEVAL</span></div>"
        '<div><b>384<span class="dim">D</span></b><span>DIMENSI EMBEDDING</span></div>'
        "<div><b>15</b><span>QUERY EVALUASI</span></div>"
        "</div>",
        unsafe_allow_html=True,
    )

    render_section_heading(
        "01 / SEARCH WORKSPACE",
        "Mulai pencarian",
        "Masukkan istilah teknis, frasa, atau pertanyaan berbahasa Indonesia, lalu pilih metode pemeringkatan.",
    )

    with st.form("search_form", border=False):
        st.text_input(
            "Pertanyaan atau kata kunci",
            placeholder="Contoh: bagaimana cara mencegah phishing atau injeksi SQL?",
            key="query_input",
        )
        col_method, col_k = st.columns([3.2, 1], gap="medium")
        with col_method:
            st.radio(
                "Metode retrieval",
                list(METHODS.keys()),
                horizontal=True,
                key="selected_method",
            )
        with col_k:
            st.selectbox(
                "Jumlah hasil (Top-k)",
                [5, 10, 15],
                format_func=lambda n: f"Top-{n} dokumen",
                key="selected_k",
            )
        col_submit, col_reset = st.columns([4, 1], gap="small")
        with col_submit:
            submitted = st.form_submit_button(
                "Jelajahi dokumen   ↗",
                type="primary",
                use_container_width=True,
            )
        with col_reset:
            st.form_submit_button(
                "Reset",
                on_click=on_clear_search,
                use_container_width=True,
            )

    active_method_label = st.session_state.get("selected_method", "Semantic Search")
    active_method_key = METHODS.get(active_method_label, "semantic")
    active_meta = METHOD_META[active_method_key]

    st.markdown(
        f'<div class="method-strip">'
        f'<span><strong>{esc(active_meta["label"])}:</strong> {esc(active_meta["description"])}</span>'
        f'<span class="method-strip-tag">{esc(active_meta["tag"])}</span>'
        f"</div>",
        unsafe_allow_html=True,
    )

    if submitted:
        st.session_state["submitted_query"] = st.session_state.get("query_input", "").strip()

    st.markdown('<div class="samples-label">CONTOH QUERY PENELITIAN</div>', unsafe_allow_html=True)
    chip_cols = st.columns(4, gap="small")
    for col, sample in zip(chip_cols, SAMPLE_QUERIES):
        with col:
            st.button(
                f"{sample} ↗",
                on_click=on_sample_query,
                args=(sample,),
                use_container_width=True,
                key=f"sample_{sample}",
            )

    current_query = st.session_state.get("submitted_query", "").strip()
    if submitted and not current_query:
        st.warning("Masukkan kata kunci atau pertanyaan terlebih dahulu sebelum mencari.")
    elif current_query:
        limit = int(st.session_state.get("selected_k", 5))
        try:
            found = execute_search(current_query, active_method_key, limit)
            st.markdown('<div class="results-divider"></div>', unsafe_allow_html=True)
            st.markdown(
                f'<div class="results-heading">'
                f'<div><div class="eyebrow"><span class="eyebrow-square"></span>02 / SEARCH OUTPUT</div>'
                f'<h2>Hasil pencarian <span class="count-pill">{len(found):02d}</span></h2>'
                f'<p>“{esc(current_query)}” · {esc(active_meta["label"])} · Top-{limit}</p></div>'
                f'<div class="results-aside">SUMBER: WIKIPEDIA ID<br>{esc(active_meta["score_label"])}</div>'
                f"</div>",
                unsafe_allow_html=True,
            )
            if not found:
                st.markdown(
                    '<div class="empty-prompt">'
                    '<div class="empty-arrow" aria-hidden="true">∅</div>'
                    "<div><strong>Tidak ada dokumen yang cocok secara leksikal.</strong>"
                    "<p>Istilah pada query tidak ditemukan dalam inverted index korpus 148 artikel ini. "
                    "Coba kata kunci keamanan siber lain atau beralih ke <strong>Semantic Search</strong> "
                    "untuk mencocokkan makna kalimat.</p></div></div>",
                    unsafe_allow_html=True,
                )
            else:
                st.markdown(
                    render_results_list(found, method_key=active_method_key, compact=False),
                    unsafe_allow_html=True,
                )
                st.markdown(
                    f'<div class="caveat"><strong>Skala skor {esc(active_meta["label"])}.</strong> '
                    f'{esc(active_meta["scale_note"])} Bandingkan urutan dan relevansi dokumen, '
                    "bukan besaran numerik lintas metode.</div>",
                    unsafe_allow_html=True,
                )
        except Exception as exc:
            st.error(
                "Mesin pencari belum dapat memproses query ini. "
                "Untuk Semantic Search dan Hybrid RRF, pastikan dependensi terpasang dan koneksi internet "
                "tersedia saat unduhan pertama model pretrained."
            )
            with st.expander("Detail teknis kesalahan"):
                st.code(str(exc))
    else:
        st.markdown(
            '<div class="empty-prompt">'
            '<div class="empty-arrow" aria-hidden="true">↗</div>'
            "<div><strong>Siap untuk eksplorasi korpus.</strong>"
            "<p>Halaman awal tidak menjalankan inferensi otomatis. Masukkan kata kunci atau pilih salah "
            "satu contoh query di atas untuk melihat peringkat nyata dari 148 artikel keamanan siber.</p>"
            "</div></div>",
            unsafe_allow_html=True,
        )

# ─── Page 2: Bandingkan ───────────────────────────────────────────────────────
elif page == "Bandingkan":
    render_section_heading(
        "02 / RANKING COMPARISON",
        "Satu query. Tiga perspektif.",
        "Bandingkan peringkat BM25 (leksikal), Semantic Search (vektor padat), dan Hybrid RRF "
        "pada korpus dan query yang identik.",
        tight=True,
    )

    with st.form("comparison_form", border=False):
        col_q, col_k = st.columns([3.5, 1], gap="medium")
        with col_q:
            compare_q = st.text_input(
                "Query perbandingan",
                value=st.session_state.get("compare_input", "keamanan jaringan"),
                placeholder="Contoh: keamanan jaringan, cara mencegah phishing, injeksi SQL",
                key="compare_input",
            )
        with col_k:
            compare_k = st.selectbox(
                "Top-k",
                [5, 10],
                format_func=lambda n: f"Top-{n}",
                key="compare_k",
            )
        compare_submitted = st.form_submit_button(
            "Bandingkan peringkat   ↗",
            type="primary",
            use_container_width=False,
        )

    st.markdown('<div class="samples-label">COBA PERBANDINGAN CEPAT</div>', unsafe_allow_html=True)
    cmp_cols = st.columns(4, gap="small")
    for col, sample in zip(cmp_cols, SAMPLE_QUERIES):
        with col:
            st.button(
                f"{sample} ↗",
                on_click=on_sample_compare,
                args=(sample,),
                use_container_width=True,
                key=f"cmp_sample_{sample}",
            )

    if compare_submitted:
        st.session_state["submitted_compare"] = compare_q.strip()

    active_compare = st.session_state.get("submitted_compare", "").strip()
    if compare_submitted and not active_compare:
        st.warning("Masukkan query terlebih dahulu untuk membandingkan ketiga metode.")
    elif active_compare:
        k_val = int(st.session_state.get("compare_k", 5))
        try:
            with st.spinner("Menghitung peringkat BM25, Semantic Search, dan Hybrid RRF…"):
                engine = get_engine(True)
                output = {m: engine.search(active_compare, m, k_val) for m in ("bm25", "semantic", "hybrid")}

            stats = compute_comparison_stats(output)
            st.markdown(
                f'<div class="compare-summary">'
                f'<div><b>{stats["bm25_semantic"]}/{k_val}</b><span>IRISAN BM25 ∩ SEMANTIC</span></div>'
                f'<div><b>{stats["bm25_hybrid"]}/{k_val}</b><span>IRISAN BM25 ∩ HYBRID</span></div>'
                f'<div><b>{stats["semantic_hybrid"]}/{k_val}</b><span>IRISAN SEMANTIC ∩ HYBRID</span></div>'
                f'<div><b>{stats["all_three"]}/{k_val}</b><span>MUNCUL DI KETIGA METODE</span></div>'
                f"</div>",
                unsafe_allow_html=True,
            )
            st.markdown(
                f'<div class="compare-note"><strong>Query: “{esc(active_compare)}”</strong> · '
                f'Total <strong>{stats["unique_total"]} dokumen unik</strong> terambil pada Top-{k_val}. '
                "Skor BM25, cosine similarity, dan RRF memiliki skala numerik yang berbeda—gunakan urutan "
                "peringkat dan irisan <code>doc_id</code> sebagai dasar perbandingan, bukan besaran skornya.</div>",
                unsafe_allow_html=True,
            )

            columns_spec = [
                ("bm25", "BM25", "LEXICAL / 01", "Kecocokan istilah & panjang dokumen"),
                ("semantic", "Semantic Search", "DENSE / 02", "Cosine similarity embedding 384D"),
                ("hybrid", "Hybrid RRF", "FUSION / 03", "Reciprocal Rank Fusion (k=60)"),
            ]
            cols = st.columns(3, gap="medium")
            for col, (m_key, m_name, m_tag, m_sub) in zip(cols, columns_spec):
                with col:
                    st.markdown(
                        f'<div class="compare-col-head">'
                        f'<div class="eyebrow">{esc(m_tag)}</div>'
                        f"<h3>{esc(m_name)}</h3>"
                        f'<p class="compare-col-sub">{esc(m_sub)}</p>'
                        f"</div>",
                        unsafe_allow_html=True,
                    )
                    if not output[m_key]:
                        st.markdown(
                            '<div class="empty-prompt">'
                            '<div class="empty-arrow" aria-hidden="true">∅</div>'
                            "<div><strong>0 dokumen.</strong>"
                            "<p>Tidak ada kecocokan untuk metode ini pada query tersebut.</p></div></div>",
                            unsafe_allow_html=True,
                        )
                    else:
                        st.markdown(
                            render_results_list(
                                output[m_key],
                                method_key=m_key,
                                compact=True,
                                badge_map=stats["presence_map"],
                            ),
                            unsafe_allow_html=True,
                        )
        except Exception as exc:
            st.error("Perbandingan belum dapat dijalankan. Pastikan model Sentence Transformers tersedia.")
            with st.expander("Detail teknis kesalahan"):
                st.code(str(exc))
    else:
        st.markdown(
            '<div class="empty-prompt">'
            '<div class="empty-arrow" aria-hidden="true">≋</div>'
            "<div><strong>Eksplorasi perbedaan peringkat secara berdampingan.</strong>"
            "<p>Klik <em>Bandingkan peringkat</em> atau pilih salah satu contoh query di atas untuk "
            "melihat bagaimana BM25, Semantic Search, dan Hybrid RRF mengurutkan 148 artikel secara berbeda.</p>"
            "</div></div>",
            unsafe_allow_html=True,
        )

# ─── Page 3: Evaluasi ─────────────────────────────────────────────────────────
elif page == "Evaluasi":
    render_section_heading(
        "03 / EMPIRICAL EVALUATION",
        "Hasil yang dapat diuji.",
        "Seluruh metrik dibaca langsung dari berkas eksperimen aktual (results/summary_at5.csv "
        "dan results/metrics_at5.csv) pada 15 query tetap dan ground truth yang sama.",
        tight=True,
    )

    csv_path = ROOT / "results" / "summary_at5.csv"
    if not csv_path.exists():
        st.warning("Berkas evaluasi `results/summary_at5.csv` belum tersedia.")
    else:
        df = pd.read_csv(csv_path)
        label_map = {k: v["short"] for k, v in METHOD_META.items()}
        df["Label"] = df["method"].map(label_map).fillna(df["method"])

        leader_map = df.loc[df["MAP@5"].idxmax()]
        leader_recall = df.loc[df["Recall@5"].idxmax()]
        leader_prec = df.loc[df["Precision@5"].idxmax()]

        st.markdown(
            f'<div class="eval-feature">'
            f'<div><div class="eyebrow">HIGHEST OBSERVED MAP@5</div>'
            f'<div class="eval-feature-value">{float(leader_map["MAP@5"]):.4f}</div>'
            f'<div class="eval-feature-sub">{esc(leader_map["Label"])} · 15 QUERIES · K=5</div></div>'
            f'<div class="eval-feature-right">'
            f'<div class="eval-mini-grid">'
            f'<div><b>{float(leader_recall["Recall@5"]):.4f}</b><span>TERTINGGI RECALL@5 ({esc(leader_recall["Label"])})</span></div>'
            f'<div><b>{float(leader_prec["Precision@5"]):.4f}</b><span>TERTINGGI PRECISION@5 ({esc(leader_prec["Label"])})</span></div>'
            f"</div>"
            f'<p class="eval-feature-text">MAP@5 mengukur ketepatan sekaligus posisi urutan dokumen relevan. '
            "Angka ini mencerminkan performa terukur pada korpus 148 artikel dan 15 query evaluasi "
            "eksperimen ini—bukan klaim generalisasi pada seluruh domain.</p>"
            f"</div></div>",
            unsafe_allow_html=True,
        )

        st.markdown('<div class="eyebrow table-kicker">RINGKASAN METRIK / K=5</div>', unsafe_allow_html=True)
        table = (
            df[["Label", "Precision@5", "Recall@5", "MRR@5", "MAP@5"]]
            .sort_values("MAP@5", ascending=False)
            .rename(columns={"Label": "Metode"})
        )
        st.dataframe(
            table.style.format(
                {
                    "Precision@5": "{:.4f}",
                    "Recall@5": "{:.4f}",
                    "MRR@5": "{:.4f}",
                    "MAP@5": "{:.4f}",
                }
            ),
            hide_index=True,
            use_container_width=True,
        )

        st.markdown('<div class="eyebrow chart-kicker">PERBANDINGAN VISUAL / PER METRIK</div>', unsafe_allow_html=True)
        metric_choice = st.radio(
            "Pilih metrik untuk grafik",
            ["MAP@5", "Precision@5", "Recall@5", "MRR@5"],
            horizontal=True,
            label_visibility="collapsed",
            key="eval_metric_select",
        )
        st.markdown(render_metric_bars(df, metric_choice), unsafe_allow_html=True)

        st.markdown(
            '<div class="caveat"><strong>Catatan metodologis & batasan evaluasi.</strong> '
            "Label relevansi ground truth disusun berbasis topik/judul pada 148 artikel dan belum "
            "melalui adjudikasi multi-anotator independen. Evaluasi Precision@5, Recall@5, MRR@5, dan "
            "MAP@5 menggunakan 15 query identik dari <code>evaluation/queries.csv</code>.</div>",
            unsafe_allow_html=True,
        )

        metrics_path = ROOT / "results" / "metrics_at5.csv"
        if metrics_path.exists():
            with st.expander("Lihat detail evaluasi per query (15 query × 4 metode)"):
                per_query = pd.read_csv(metrics_path)
                per_query["method"] = per_query["method"].map(label_map).fillna(per_query["method"])
                method_filter = st.multiselect(
                    "Filter metode",
                    options=sorted(per_query["method"].unique().tolist()),
                    default=sorted(per_query["method"].unique().tolist()),
                    key="eval_method_filter",
                )
                filtered = per_query[per_query["method"].isin(method_filter)] if method_filter else per_query
                st.dataframe(
                    filtered.rename(
                        columns={
                            "query_id": "ID",
                            "query": "Query",
                            "method": "Metode",
                            "relevant_total": "Rel. Total",
                            "precision_at_k": "P@5",
                            "recall_at_k": "R@5",
                            "mrr_at_k": "MRR@5",
                            "ap_at_k": "AP@5",
                            "hits": "Hits@5",
                        }
                    ),
                    hide_index=True,
                    use_container_width=True,
                )

# ─── Page 4: Metodologi ───────────────────────────────────────────────────────
else:
    render_section_heading(
        "04 / RESEARCH ARCHITECTURE",
        "Di balik hasil pencarian.",
        "Alur eksperimen sistematis dari korpus Tugas 1, baseline klasik Tugas 2, hingga "
        "representasi semantik dan fusi Hybrid RRF pada Tugas 3.",
        tight=True,
    )

    manifest = load_manifest_summary(ROOT / "cache" / "manifest.json")

    st.markdown(
        '<div class="pipeline-strip">'
        '<div class="pipe-node"><span>TAHAP 01</span><strong>Korpus 148 Dok</strong>'
        "<small>Artikel keamanan siber Wikipedia ID</small></div>"
        '<div class="pipe-node"><span>TAHAP 02</span><strong>Index Klasik</strong>'
        "<small>Preprocessing, inverted index, BM25 & TF-IDF</small></div>"
        '<div class="pipe-node"><span>TAHAP 03</span><strong>Chunk & Embed</strong>'
        "<small>70 kata, overlap 14, maks. 12 chunk/dok</small></div>"
        '<div class="pipe-node"><span>TAHAP 04</span><strong>Cosine & RRF</strong>'
        "<small>Semantic 384D + Hybrid RRF (k=60)</small></div>"
        '<div class="pipe-node"><span>TAHAP 05</span><strong>Evaluasi @5</strong>'
        "<small>15 query tetap · P@5, R@5, MRR, MAP</small></div>"
        "</div>",
        unsafe_allow_html=True,
    )

    if manifest:
        sha_short = manifest["corpus_sha256"][:12] if manifest.get("corpus_sha256") else "—"
        st.markdown(
            '<div class="spec-grid">'
            f'<div><span>MODEL PRETRAINED</span><b>paraphrase-multilingual-MiniLM-L12-v2</b></div>'
            f'<div><span>EMBEDDING CACHE</span><b>{manifest["n_documents"]} dok · {manifest["n_chunks"]:,} chunk</b></div>'
            f'<div><span>CHUNKING & DIMENSI</span><b>{manifest["chunk_words"]}w / {manifest["chunk_overlap"]}ov · {manifest["dim"]}D</b></div>'
            f'<div><span>CORPUS SHA-256</span><b>{esc(sha_short)}…</b></div>'
            "</div>",
            unsafe_allow_html=True,
        )

    pipeline_rows = [
        (
            "01",
            "Korpus penelitian (Tugas 1)",
            "148 artikel keamanan siber hasil crawling Wikipedia Bahasa Indonesia dengan identitas "
            "doc_id (D1–D148), judul, teks isi, tanggal crawl, dan tautan sumber asli tetap dipertahankan.",
        ),
        (
            "02",
            "Baseline leksikal (Tugas 2)",
            "Prapemrosesan teks Bahasa Indonesia dan inverted index yang sama melayani dua model klasik: "
            "TF-IDF + Cosine Similarity serta BM25 dengan saturasi frekuensi dan normalisasi panjang dokumen.",
        ),
        (
            "03",
            "Chunking & embedding semantik",
            "Artikel panjang dipecah menjadi potongan 70 kata dengan overlap 14 kata (maksimal 12 chunk per "
            "dokumen, total 1.161 chunk). Setiap chunk di-encode memakai model pretrained Sentence Transformers "
            "384 dimensi, dirata-ratakan, lalu dinormalisasi L2.",
        ),
        (
            "04",
            "Inferensi pretrained (tanpa training ulang)",
            "Aplikasi web menggunakan cache embedding dokumen yang sudah terverifikasi dari eksperimen Colab "
            "(cache/doc_embeddings.npz). Saat pencarian Semantic/Hybrid dijalankan, hanya teks query yang "
            "di-encode secara real-time oleh model pretrained yang sama—tidak ada fine-tuning atau mock ranking.",
        ),
        (
            "05",
            "Penggabungan Hybrid RRF",
            "Reciprocal Rank Fusion (k=60) menggabungkan urutan hasil BM25 dan Semantic Search berdasarkan "
            "posisi peringkat (1/(60+rank)), sehingga tidak terpengaruh perbedaan skala skor kedua metode.",
        ),
        (
            "06",
            "Evaluasi & reproduktibilitas",
            "Keempat metode diuji pada 15 query tetap dan ground truth yang identik (evaluation/queries.csv) "
            "dengan metrik Precision@5, Recall@5, MRR@5, dan MAP@5 yang tersimpan di results/summary_at5.csv.",
        ),
    ]

    method_html = "".join(
        f'<div class="method-row"><span>{num}</span><h3>{esc(name)}</h3><p>{esc(desc)}</p></div>'
        for num, name, desc in pipeline_rows
    )
    st.markdown(f'<div class="method-list">{method_html}</div>', unsafe_allow_html=True)

    st.markdown(
        '<div class="caveat"><strong>Integritas penelitian & atribusi lisensi.</strong> '
        "Seluruh mesin pencarian memanggil langsung <code>ModernSearchEngine</code> pada <code>src/</code> "
        "tanpa memodifikasi bobot, formula, atau data evaluasi. Konten korpus bersumber dari Wikipedia Bahasa "
        "Indonesia di bawah lisensi CC BY-SA 4.0 dengan tautan artikel asli pada setiap hasil pencarian.</div>",
        unsafe_allow_html=True,
    )

# ─── Footer ───────────────────────────────────────────────────────────────────
st.markdown(
    '<footer class="site-footer">'
    "<div><strong>CYBERFIELD</strong><span>INTELLIGENCE SEARCH LAB · EXPLORE THE SIGNAL.</span></div>"
    "<div>MODERN INFORMATION RETRIEVAL / TUGAS 03<br>"
    "INFORMATIKA · UNIVERSITAS MUHAMMADIYAH MALANG · 2026<br>"
    "KORPUS: WIKIPEDIA BAHASA INDONESIA (CC BY-SA 4.0)</div>"
    "</footer>",
    unsafe_allow_html=True,
)
