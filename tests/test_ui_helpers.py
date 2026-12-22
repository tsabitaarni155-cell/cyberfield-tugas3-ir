"""UI helper, security escaping, and research-integrity regression tests."""
from __future__ import annotations

from pathlib import Path

import pandas as pd

from src.modern_engine import ModernSearchEngine
from ui.components import (
    METHOD_META,
    compute_comparison_stats,
    esc,
    load_manifest_summary,
    render_hero_pipeline_svg,
    render_metric_bars,
    render_results_list,
    safe_url,
)

ROOT = Path(__file__).resolve().parents[1]


def test_html_escaping_prevents_injection():
    raw = '<script>alert("xss")</script> & "test"'
    escaped = esc(raw)
    assert "<script>" not in escaped
    assert "&lt;script&gt;" in escaped
    assert "&quot;" in escaped


def test_safe_url_allows_only_https_wikipedia():
    assert safe_url("https://id.wikipedia.org/wiki/Injeksi_SQL") == "https://id.wikipedia.org/wiki/Injeksi_SQL"
    assert safe_url("https://wikipedia.org/wiki/Cybersecurity") == "https://wikipedia.org/wiki/Cybersecurity"
    assert safe_url("http://id.wikipedia.org/wiki/Injeksi_SQL") == "#"
    assert safe_url("javascript:alert(1)") == "#"
    assert safe_url("data:text/html,<h1>x</h1>") == "#"
    assert safe_url("https://example.com/phish") == "#"


def test_all_corpus_urls_pass_safe_url():
    df = pd.read_csv(ROOT / "data" / "dataset_crawling_ir.csv")
    assert len(df) == 148
    for url in df["url"]:
        assert safe_url(url) != "#"


def test_render_results_list_escapes_and_formats_scores():
    sample = [
        {
            "rank": 1,
            "doc_id": "D32",
            "title": 'Injeksi SQL <img src=x onerror=alert(1)>',
            "url": "https://id.wikipedia.org/wiki/Injeksi_SQL",
            "score": 9.123456,
            "snippet": "Serangan <b>SQL</b> pada basis data.",
            "crawl_date": "2026-03-01",
        }
    ]
    markup = render_results_list(sample, method_key="bm25")
    assert '<div class="results-list">' in markup
    assert 'rel="noopener noreferrer"' in markup
    assert "BM25 SCORE&nbsp; 9.12346" in markup
    assert "<img" not in markup
    assert "<b>SQL</b>" not in markup


def test_comparison_stats_real_intersections():
    output = {
        "bm25": [{"doc_id": "D12"}, {"doc_id": "D1"}, {"doc_id": "D51"}],
        "semantic": [{"doc_id": "D12"}, {"doc_id": "D1"}, {"doc_id": "D11"}],
        "hybrid": [{"doc_id": "D12"}, {"doc_id": "D11"}, {"doc_id": "D51"}],
    }
    stats = compute_comparison_stats(output)
    assert stats["bm25_semantic"] == 2
    assert stats["bm25_hybrid"] == 2
    assert stats["semantic_hybrid"] == 2
    assert stats["all_three"] == 1
    assert stats["unique_total"] == 4
    assert stats["presence_map"]["D12"] == ("3/3 METODE", "badge-all")
    assert stats["presence_map"]["D1"] == ("2/3 METODE", "badge-shared")


def test_evaluation_bars_match_actual_csv():
    df = pd.read_csv(ROOT / "results" / "summary_at5.csv")
    label_map = {k: v["short"] for k, v in METHOD_META.items()}
    df["Label"] = df["method"].map(label_map).fillna(df["method"])
    html_out = render_metric_bars(df, "MAP@5")
    for val in df["MAP@5"]:
        assert f"{float(val):.4f}" in html_out


def test_manifest_summary_matches_verified_embeddings():
    summary = load_manifest_summary(ROOT / "cache" / "manifest.json")
    assert summary["model_id"] == "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
    assert summary["n_documents"] == 148
    assert summary["dim"] == 384
    assert summary["n_chunks"] == 1161
    assert summary["chunk_words"] == 70
    assert summary["chunk_overlap"] == 14
    assert summary["max_chunks"] == 12


def test_classical_search_edge_cases():
    engine = ModernSearchEngine(ROOT)
    assert engine.search("", "bm25", 5) == []
    assert engine.search("   ", "tfidf", 5) == []
    assert engine.search("xyzqwerty987654321", "bm25", 5) == []
    top5 = engine.search("keamanan jaringan", "bm25", 5)
    top10 = engine.search("keamanan jaringan", "bm25", 10)
    assert len(top5) == 5
    assert len(top10) == 10
    assert [d["doc_id"] for d in top5] == [d["doc_id"] for d in top10[:5]]


def test_hero_pipeline_svg_renders_clean_architecture():
    svg = render_hero_pipeline_svg()
    assert "<svg" in svg
    assert "MiniLM" in svg
    assert "BM25 / TF-IDF" in svg
    assert "384D" in svg


def test_streamlit_app_pages_and_classical_search():
    """End-to-end UI flow check using Streamlit's official AppTest harness."""
    import pytest

    apptest_mod = pytest.importorskip("streamlit.testing.v1")
    AppTest = apptest_mod.AppTest

    at = AppTest.from_file(str(ROOT / "classic.py"), default_timeout=20).run()
    assert not at.exception
    assert not at.error
    landing_html = "\n".join(m.value for m in at.markdown)
    assert "Siap untuk eksplorasi korpus." in landing_html
    assert "148" in landing_html

    # Empty submission shows warning
    at.button[0].click().run()
    assert not at.exception
    assert len(at.warning) >= 1

    # BM25 search for "injeksi SQL" returns D32 at rank 1
    at.text_input(key="query_input").set_value("injeksi SQL")
    at.radio(key="selected_method").set_value("BM25")
    at.selectbox(key="selected_k").set_value(5)
    at.button[0].click().run()
    assert not at.exception
    assert not at.error
    bm25_html = "\n".join(m.value for m in at.markdown)
    assert "D32" in bm25_html
    assert "result-rank-num" in bm25_html
    assert "id.wikipedia.org" in bm25_html

    # TF-IDF Top-10 for "keamanan jaringan" returns 10 results
    at.text_input(key="query_input").set_value("keamanan jaringan")
    at.radio(key="selected_method").set_value("TF-IDF + Cosine")
    at.selectbox(key="selected_k").set_value(10)
    at.button[0].click().run()
    assert not at.exception
    tfidf_html = "\n".join(m.value for m in at.markdown)
    assert '<span class="count-pill">10</span>' in tfidf_html

    # Unknown lexical query renders clean empty state
    at.text_input(key="query_input").set_value("xyzqwerty987654321")
    at.radio(key="selected_method").set_value("BM25")
    at.button[0].click().run()
    assert not at.exception
    empty_html = "\n".join(m.value for m in at.markdown)
    assert "Tidak ada dokumen yang cocok secara leksikal." in empty_html

    # Navigate to Evaluasi and verify real CSV figures
    at.radio(key="page_nav").set_value("Evaluasi").run()
    assert not at.exception
    eval_html = "\n".join(m.value for m in at.markdown)
    assert "0.6944" in eval_html
    assert "0.7400" in eval_html
    assert "0.3867" in eval_html
    at.radio(key="eval_metric_select").set_value("Recall@5").run()
    assert not at.exception
    eval_recall_html = "\n".join(m.value for m in at.markdown)
    assert "0.7400" in eval_recall_html

    # Navigate to Metodologi and verify manifest metadata
    at.radio(key="page_nav").set_value("Metodologi").run()
    assert not at.exception
    meth_html = "\n".join(m.value for m in at.markdown)
    assert "1,161 chunk" in meth_html
    assert "70w / 14ov" in meth_html
    assert "384D" in meth_html

    # Navigate to Bandingkan and verify clean landing (no auto semantic load)
    at.radio(key="page_nav").set_value("Bandingkan").run()
    assert not at.exception
    cmp_html = "\n".join(m.value for m in at.markdown)
    assert "Eksplorasi perbedaan peringkat secara berdampingan." in cmp_html

