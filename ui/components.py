"""Presentation-only HTML/formatting helpers for CYBERFIELD.

All search rankings, scores, and evaluation numbers come directly from
src/modern_engine.py, cache/manifest.json, and results/*.csv. Nothing in
this module alters retrieval algorithms or fabricates data.
"""
from __future__ import annotations

import html
import json
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

import pandas as pd

METHOD_ORDER: list[tuple[str, str]] = [
    ("Semantic Search", "semantic"),
    ("Hybrid RRF", "hybrid"),
    ("BM25", "bm25"),
    ("TF-IDF + Cosine", "tfidf"),
]

METHODS: dict[str, str] = dict(METHOD_ORDER)

METHOD_META: dict[str, dict[str, str]] = {
    "semantic": {
        "label": "Semantic Search",
        "short": "Semantic",
        "tag": "DENSE / 384D",
        "score_label": "COSINE SIM.",
        "scale_note": "Skala cosine similarity (rentang mendekati 0–1 pada vektor L2-normalized).",
        "description": (
            "Pencarian berdasarkan kedekatan makna kalimat menggunakan Sentence Transformers "
            "multilingual MiniLM (384 dimensi) dan cosine similarity."
        ),
    },
    "hybrid": {
        "label": "Hybrid RRF",
        "short": "Hybrid RRF",
        "tag": "FUSION / K=60",
        "score_label": "RRF SCORE",
        "scale_note": "Skala Reciprocal Rank Fusion: Σ 1/(60 + rank), tidak sebanding langsung dengan BM25/cosine.",
        "description": (
            "Penggabungan peringkat BM25 dan Semantic Search melalui Reciprocal Rank Fusion (k=60) "
            "untuk menyeimbangkan kecocokan istilah dan makna."
        ),
    },
    "bm25": {
        "label": "BM25",
        "short": "BM25",
        "tag": "LEXICAL / BM25",
        "score_label": "BM25 SCORE",
        "scale_note": "Skala probabilistik BM25 (tidak dibatasi 0–1, bergantung panjang dokumen & IDF).",
        "description": (
            "Pemeringkatan leksikal dengan saturasi frekuensi kata dan normalisasi panjang dokumen "
            "di atas inverted index Tugas 2."
        ),
    },
    "tfidf": {
        "label": "TF-IDF + Cosine",
        "short": "TF-IDF",
        "tag": "VSM / TF-IDF",
        "score_label": "TF-IDF COSINE",
        "scale_note": "Skala cosine similarity pada vektor bobot TF-IDF (0–1).",
        "description": (
            "Model ruang vektor klasik yang membandingkan bobot TF-IDF kueri terhadap dokumen "
            "menggunakan cosine similarity."
        ),
    },
}

SAMPLE_QUERIES: list[str] = [
    "injeksi SQL",
    "cara mencegah phishing",
    "keamanan jaringan",
    "autentikasi dua faktor",
]


def esc(value: object) -> str:
    """HTML-escape any dynamic text before injecting into markup."""
    return html.escape(str(value), quote=True)


def safe_url(value: object) -> str:
    """Allow only HTTPS source links to Wikipedia Bahasa Indonesia."""
    url = str(value or "").strip()
    parsed = urlparse(url)
    if parsed.scheme == "https" and parsed.hostname in {"id.wikipedia.org", "wikipedia.org"}:
        return html.escape(url, quote=True)
    return "#"


def format_crawl_date(value: object) -> str:
    """Format crawl date cleanly without inventing missing dates."""
    raw = str(value or "").strip()
    if not raw or raw.lower() == "nan":
        return ""
    return raw[:10]


def result_card_html(
    doc: dict[str, Any],
    method_key: str = "semantic",
    compact: bool = False,
    badge: tuple[str, str] | None = None,
) -> str:
    """Render a single ranked search result card from real engine output."""
    number = f"{int(doc['rank']):02d}"
    raw_url = str(doc.get("url", ""))
    href = safe_url(raw_url)
    title = esc(doc.get("title", "Dokumen tanpa judul"))
    doc_id = esc(doc.get("doc_id", ""))
    snippet = esc(doc.get("snippet", ""))
    score = float(doc.get("score", 0.0))
    domain = esc(urlparse(raw_url).hostname or "id.wikipedia.org")
    crawl_date = format_crawl_date(doc.get("crawl_date", ""))
    score_label = METHOD_META.get(method_key, {}).get("score_label", "SKOR")

    cls = "result-card compact" if compact else "result-card"
    badge_html = ""
    if badge:
        badge_text, badge_variant = badge
        badge_html = f'<span class="overlap-badge {esc(badge_variant)}">{esc(badge_text)}</span>'

    if href != "#":
        title_html = (
            f'<a href="{href}" target="_blank" rel="noopener noreferrer">'
            f'{title}<span aria-hidden="true" class="link-arrow">↗</span></a>'
        )
    else:
        title_html = f"<span>{title}</span>"

    source_meta = f"{domain} · {esc(crawl_date)}" if (crawl_date and not compact) else domain

    return (
        f'<article class="{cls}">'
        f'<div class="result-top">'
        f'<div class="result-top-left"><span class="result-rank">{number} / RANK</span>{badge_html}</div>'
        f'<span class="result-id">{doc_id}</span>'
        f"</div>"
        f"<h3>{title_html}</h3>"
        f'<p class="result-snippet">{snippet}</p>'
        f'<div class="result-bottom">'
        f'<span class="result-source">{source_meta}</span>'
        f'<span class="result-score">{esc(score_label)}&nbsp; {score:.5f}</span>'
        f"</div>"
        f"</article>"
    )


def render_results_list(
    results: list[dict[str, Any]],
    method_key: str = "semantic",
    compact: bool = False,
    badge_map: dict[str, tuple[str, str]] | None = None,
) -> str:
    """Render all ranked results in a single list wrapper to avoid duplicate borders."""
    list_cls = "results-list compact-list" if compact else "results-list"
    cards = [
        result_card_html(
            doc,
            method_key=method_key,
            compact=compact,
            badge=(badge_map or {}).get(str(doc.get("doc_id", ""))),
        )
        for doc in results
    ]
    return f'<div class="{list_cls}">{"".join(cards)}</div>'


def compute_comparison_stats(output: dict[str, list[dict[str, Any]]]) -> dict[str, Any]:
    """Compute real doc_id overlap counts across BM25, Semantic, and Hybrid outputs."""
    bm25_ids = {str(d["doc_id"]) for d in output.get("bm25", [])}
    sem_ids = {str(d["doc_id"]) for d in output.get("semantic", [])}
    hyb_ids = {str(d["doc_id"]) for d in output.get("hybrid", [])}

    all_ids = bm25_ids | sem_ids | hyb_ids
    presence_map: dict[str, tuple[str, str]] = {}
    for did in all_ids:
        count = int(did in bm25_ids) + int(did in sem_ids) + int(did in hyb_ids)
        if count == 3:
            presence_map[did] = ("3/3 METODE", "badge-all")
        elif count == 2:
            presence_map[did] = ("2/3 METODE", "badge-shared")
        else:
            presence_map[did] = ("UNIK", "badge-unique")

    return {
        "bm25_semantic": len(bm25_ids & sem_ids),
        "bm25_hybrid": len(bm25_ids & hyb_ids),
        "semantic_hybrid": len(sem_ids & hyb_ids),
        "all_three": len(bm25_ids & sem_ids & hyb_ids),
        "unique_total": len(all_ids),
        "presence_map": presence_map,
    }


def render_metric_bars(df: pd.DataFrame, metric_col: str, label_col: str = "Label") -> str:
    """Render editorial horizontal metric bars from actual CSV values."""
    ordered = df.sort_values(metric_col, ascending=False).reset_index(drop=True)
    max_val = float(ordered[metric_col].max()) if not ordered.empty else 0.0
    rows: list[str] = []
    for idx, row in ordered.iterrows():
        val = float(row[metric_col])
        width_pct = max(0.0, min(100.0, val * 100.0))
        is_top = idx == 0 or (max_val > 0 and abs(val - max_val) < 1e-9)
        fill_cls = "bar-fill bar-lead" if is_top else "bar-fill"
        rows.append(
            f'<div class="bar-row">'
            f'<span class="bar-label">{esc(row[label_col])}</span>'
            f'<div class="bar-track" role="img" aria-label="{esc(row[label_col])} {metric_col}: {val:.4f}">'
            f'<div class="{fill_cls}" style="width:{width_pct:.2f}%"></div>'
            f"</div>"
            f'<b class="bar-val">{val:.4f}</b>'
            f"</div>"
        )
    return f'<div class="eval-bars">{"".join(rows)}</div>'


def load_manifest_summary(manifest_path: Path) -> dict[str, Any]:
    """Read verified embedding cache metadata from cache/manifest.json."""
    if not manifest_path.exists():
        return {}
    try:
        raw = json.loads(manifest_path.read_text(encoding="utf-8"))
    except Exception:
        return {}
    return {
        "model_id": str(raw.get("model_id", "")),
        "n_documents": int(raw.get("n_documents", 0)),
        "dim": int(raw.get("dim", 0)),
        "n_chunks": int(raw.get("n_chunks", 0)),
        "chunk_words": int(raw.get("chunk_words", 0)),
        "chunk_overlap": int(raw.get("chunk_overlap", 0)),
        "max_chunks": int(raw.get("max_chunks", 0)),
        "corpus_sha256": str(raw.get("corpus_sha256", "")),
        "strategy": str(raw.get("strategy", "")),
    }
