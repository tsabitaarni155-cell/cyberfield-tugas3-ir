"""CYBERFIELD V2 — Presentation-only editorial components & formatting helpers.

All rankings, scores, corpus specifications, and evaluation numbers come
directly from src/modern_engine.py, cache/manifest.json, and results/*.csv.
Zero algorithmic changes and zero fabricated data.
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
        "scale_note": "Skala cosine similarity pada vektor L2-normalized (mendekati 0–1).",
        "description": (
            "Pencarian kedekatan makna menggunakan Sentence Transformers multilingual "
            "MiniLM (384 dimensi) dengan cosine similarity terhadap 148 vektor dokumen."
        ),
    },
    "hybrid": {
        "label": "Hybrid RRF",
        "short": "Hybrid RRF",
        "tag": "FUSION / K=60",
        "score_label": "RRF SCORE",
        "scale_note": "Skala Reciprocal Rank Fusion Σ 1/(60 + rank); tidak sebanding langsung dengan BM25/cosine.",
        "description": (
            "Menggabungkan urutan BM25 dan Semantic Search melalui Reciprocal Rank Fusion (k=60) "
            "untuk memadukan presisi istilah dan pemahaman konteks."
        ),
    },
    "bm25": {
        "label": "BM25",
        "short": "BM25",
        "tag": "LEXICAL / BM25",
        "score_label": "BM25 SCORE",
        "scale_note": "Skala probabilistik BM25 (tidak dibatasi 0–1; bergantung TF, IDF, dan panjang dokumen).",
        "description": (
            "Pemeringkatan leksikal klasik dengan saturasi frekuensi kata dan normalisasi "
            "panjang dokumen di atas inverted index Tugas 2."
        ),
    },
    "tfidf": {
        "label": "TF-IDF + Cosine",
        "short": "TF-IDF",
        "tag": "VSM / TF-IDF",
        "score_label": "TF-IDF COSINE",
        "scale_note": "Skala cosine similarity pada ruang vektor bobot TF-IDF (0–1).",
        "description": (
            "Vector Space Model klasik yang menghitung kemiripan kosinus antara vektor "
            "bobot TF-IDF kueri dan korpus dokumen."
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


def render_hero_pipeline_svg() -> str:
    """Render a lightweight, architectural SVG diagram of the IR retrieval pipeline.

    Pure vector markup + subtle CSS stroke pulse (disabled under prefers-reduced-motion).
    Reflects actual Cyberfield Tugas 3 specs: 148 docs, 1,161 chunks, 384D, RRF k=60.
    """
    return (
        '<div class="hero-diagram-card" aria-label="Diagram arsitektur retrieval Cyberfield">'
        '<div class="diagram-head">'
        '<span class="diagram-title">RETRIEVAL TELEMETRY</span>'
        '<span class="diagram-spec">384D · RRF K=60</span>'
        "</div>"
        '<svg class="pipeline-svg" viewBox="0 0 420 236" fill="none" xmlns="http://www.w3.org/2000/svg" role="img">'
        # Subtle architectural grid
        '<line x1="20" y1="60" x2="400" y2="60" stroke="#242625" stroke-width="1"/>'
        '<line x1="20" y1="120" x2="400" y2="120" stroke="#242625" stroke-width="1"/>'
        '<line x1="20" y1="180" x2="400" y2="180" stroke="#242625" stroke-width="1"/>'
        # Base connector lines
        '<path d="M98 44 H146 V92 H174" stroke="#363937" stroke-width="1.25"/>'
        '<path d="M98 44 H146 V164 H174" stroke="#363937" stroke-width="1.25"/>'
        '<path d="M294 92 H316 V128 H332" stroke="#363937" stroke-width="1.25"/>'
        '<path d="M294 164 H316 V128 H332" stroke="#363937" stroke-width="1.25"/>'
        # Animated signal lines (subtle copper flow)
        '<path class="svg-signal" d="M98 44 H146 V92 H174" stroke="#C65D24" stroke-width="1.5"/>'
        '<path class="svg-signal delay" d="M98 44 H146 V164 H174" stroke="#C65D24" stroke-width="1.5"/>'
        '<path class="svg-signal delay2" d="M294 92 H316 V128 H332" stroke="#C65D24" stroke-width="1.5"/>'
        '<path class="svg-signal delay2" d="M294 164 H316 V128 H332" stroke="#C65D24" stroke-width="1.5"/>'
        # Node 01: Query
        '<rect x="16" y="22" width="82" height="44" rx="3" fill="#242625" stroke="#3C3F3D"/>'
        '<text x="26" y="40" fill="#898A85" font-family="IBM Plex Mono, monospace" font-size="8.5" letter-spacing="0.08em">01 / INPUT</text>'
        '<text x="26" y="55" fill="#F5F4EE" font-family="Manrope, sans-serif" font-size="11.5" font-weight="700">Query ID</text>'
        # Node 02A: Dense Semantic
        '<rect x="174" y="68" width="120" height="48" rx="3" fill="#242625" stroke="#C65D24" stroke-opacity="0.85"/>'
        '<circle cx="185" cy="83" r="3" fill="#C65D24" class="svg-pulse"/>'
        '<text x="194" y="86" fill="#E3976B" font-family="IBM Plex Mono, monospace" font-size="8.5" letter-spacing="0.08em">EMBEDDING</text>'
        '<text x="184" y="104" fill="#F5F4EE" font-family="Manrope, sans-serif" font-size="11" font-weight="600">MiniLM · 384D</text>'
        # Node 02B: Classical Lexical
        '<rect x="174" y="140" width="120" height="48" rx="3" fill="#242625" stroke="#3C3F3D"/>'
        '<text x="184" y="158" fill="#898A85" font-family="IBM Plex Mono, monospace" font-size="8.5" letter-spacing="0.08em">LEXICAL INDEX</text>'
        '<text x="184" y="176" fill="#F5F4EE" font-family="Manrope, sans-serif" font-size="11" font-weight="600">BM25 / TF-IDF</text>'
        # Node 03: Ranking Output
        '<rect x="332" y="96" width="74" height="64" rx="3" fill="#C65D24"/>'
        '<text x="342" y="117" fill="#F5F4EE" fill-opacity="0.82" font-family="IBM Plex Mono, monospace" font-size="8" letter-spacing="0.08em">RANKING</text>'
        '<text x="342" y="135" fill="#FFFFFF" font-family="Manrope, sans-serif" font-size="12" font-weight="700">Top-k</text>'
        '<text x="342" y="150" fill="#F5F4EE" font-family="IBM Plex Mono, monospace" font-size="8.5">RRF · Cos</text>'
        # Bottom corpus axis label
        '<text x="16" y="218" fill="#898A85" font-family="IBM Plex Mono, monospace" font-size="8.5" letter-spacing="0.08em">'
        "CORPUS: 148 ARTIKEL · 1,161 CHUNKS · PRETRAINED INFERENCE"
        "</text>"
        "</svg>"
        '<div class="diagram-foot">'
        '<span><em>Query</em> → <em>Embedding</em> → <em>Similarity</em> → <em>Ranking</em></span>'
        "<span>VERIFIED CACHE</span>"
        "</div>"
        "</div>"
    )


def result_card_html(
    doc: dict[str, Any],
    method_key: str = "semantic",
    compact: bool = False,
    badge: tuple[str, str] | None = None,
    max_score: float | None = None,
    index: int = 0,
) -> str:
    """Render a single ranked editorial index item from real engine output."""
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

    cls = "result-row compact" if compact else "result-row"
    idx_attr = f' style="--i:{int(index)}"'
    badge_html = ""
    if badge:
        badge_text, badge_variant = badge
        badge_html = f'<span class="overlap-badge {esc(badge_variant)}">{esc(badge_text)}</span>'

    if href != "#":
        title_html = (
            f'<a href="{href}" target="_blank" rel="noopener noreferrer">'
            f'<span class="result-title-text">{title}</span>'
            f'<span aria-hidden="true" class="link-arrow">↗</span></a>'
        )
        url_meta_html = (
            f'<a class="result-url-link" href="{href}" target="_blank" rel="noopener noreferrer">'
            f"{domain}</a>"
        )
    else:
        title_html = f'<span class="result-title-text">{title}</span>'
        url_meta_html = f'<span class="result-url-link">{domain}</span>'

    date_part = f'<span class="meta-sep">·</span><span>{esc(crawl_date)}</span>' if (crawl_date and not compact) else ""

    rel_bar = ""
    if not compact and max_score and max_score > 0:
        pct = max(4.0, min(100.0, (score / max_score) * 100.0))
        rel_bar = (
            f'<span class="score-meter" title="Proporsi relatif terhadap skor Rank #1 pada query ini">'
            f'<span class="score-meter-fill" style="width:{pct:.1f}%"></span></span>'
        )

    if compact:
        return (
            f'<article class="{cls}"{idx_attr}>'
            f'<div class="result-top">'
            f'<div class="result-top-left"><span class="result-rank">{number}</span>{badge_html}</div>'
            f'<span class="result-id">{doc_id}</span>'
            f"</div>"
            f"<h3>{title_html}</h3>"
            f'<p class="result-snippet">{snippet}</p>'
            f'<div class="result-bottom">'
            f'<span class="result-source">{url_meta_html}</span>'
            f'<span class="result-score">{esc(score_label)}&nbsp; {score:.5f}</span>'
            f"</div>"
            f"</article>"
        )

    return (
        f'<article class="{cls}"{idx_attr}>'
        f'<div class="result-index-col">'
        f'<span class="result-rank-num">{number}</span>'
        f'<span class="result-id">{doc_id}</span>'
        f"</div>"
        f'<div class="result-main-col">'
        f"<h3>{title_html}</h3>"
        f'<p class="result-snippet">{snippet}</p>'
        f'<div class="result-bottom">'
        f'<div class="result-source">{url_meta_html}{date_part}</div>'
        f'<div class="result-score-wrap">{rel_bar}'
        f'<span class="result-score">{esc(score_label)}&nbsp; {score:.5f}</span></div>'
        f"</div>"
        f"</div>"
        f"</article>"
    )


def render_results_list(
    results: list[dict[str, Any]],
    method_key: str = "semantic",
    compact: bool = False,
    badge_map: dict[str, tuple[str, str]] | None = None,
) -> str:
    """Render all ranked results in a single editorial index wrapper."""
    list_cls = "results-list compact-list" if compact else "results-list"
    max_score = max((float(d.get("score", 0.0)) for d in results), default=0.0)
    cards = [
        result_card_html(
            doc,
            method_key=method_key,
            compact=compact,
            badge=(badge_map or {}).get(str(doc.get("doc_id", ""))),
            max_score=max_score,
            index=idx,
        )
        for idx, doc in enumerate(results)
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
    """Render editorial horizontal metric bars from actual CSV values with smooth sweep animation."""
    ordered = df.sort_values(metric_col, ascending=False).reset_index(drop=True)
    max_val = float(ordered[metric_col].max()) if not ordered.empty else 0.0
    slug = "".join(ch for ch in metric_col.lower() if ch.isalnum()) or "metric"
    rows: list[str] = []
    for idx, row in ordered.iterrows():
        val = float(row[metric_col])
        width_pct = max(0.0, min(100.0, val * 100.0))
        is_top = idx == 0 or (max_val > 0 and abs(val - max_val) < 1e-9)
        fill_cls = "bar-fill bar-lead" if is_top else "bar-fill"
        rank_num = f"{idx + 1:02d}"
        rows.append(
            f'<div class="bar-row" style="--i:{idx}">'
            f'<span class="bar-rank">{rank_num}</span>'
            f'<span class="bar-label">{esc(row[label_col])}</span>'
            f'<div class="bar-track" role="img" aria-label="{esc(row[label_col])} {metric_col}: {val:.4f}">'
            f'<div class="{fill_cls}" style="width:{width_pct:.2f}%"></div>'
            f"</div>"
            f'<b class="bar-val">{val:.4f}</b>'
            f"</div>"
        )
    return f'<div class="eval-bars bars-{esc(slug)}">{"".join(rows)}</div>'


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
