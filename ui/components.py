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


SMOOTH_SCROLL_BRIDGE_HTML: str = """
<script>
(function() {
  try {
    const parentWin = window.parent;
    const doc = parentWin.document;
    if (!doc || parentWin.__cfSmoothMotionBound) return;
    parentWin.__cfSmoothMotionBound = true;

    const prefersReduced = () =>
      parentWin.matchMedia && parentWin.matchMedia('(prefers-reduced-motion: reduce)').matches;

    function getScroller() {
      const candidates = [
        doc.querySelector('section[data-testid="stMain"]'),
        doc.querySelector('[data-testid="stAppViewContainer"]'),
        doc.scrollingElement,
        doc.documentElement
      ];
      for (const el of candidates) {
        if (el && el.scrollHeight > el.clientHeight + 4) return el;
      }
      return doc.scrollingElement || doc.documentElement;
    }

    function easeOutQuart(t) {
      return 1 - Math.pow(1 - t, 4);
    }

    function smoothScrollTo(scroller, targetTop, duration, onDone) {
      const startTop = scroller.scrollTop;
      const delta = targetTop - startTop;
      if (Math.abs(delta) < 2 || prefersReduced()) {
        scroller.scrollTop = targetTop;
        if (onDone) onDone();
        return;
      }
      const startTime = performance.now();
      function step(now) {
        const elapsed = now - startTime;
        const progress = Math.min(1, elapsed / duration);
        scroller.scrollTop = startTop + delta * easeOutQuart(progress);
        if (progress < 1) {
          parentWin.requestAnimationFrame(step);
        } else if (onDone) {
          onDone();
        }
      }
      parentWin.requestAnimationFrame(step);
    }

    doc.addEventListener('click', function(ev) {
      const cta = ev.target.closest && ev.target.closest('a.hero-cta[href="#search-workspace"]');
      if (cta) {
        ev.preventDefault();
        const anchor = doc.getElementById('search-workspace');
        if (!anchor) return;
        const scroller = getScroller();
        const scrollerRect = scroller.getBoundingClientRect ? scroller.getBoundingClientRect() : { top: 0 };
        const anchorRect = anchor.getBoundingClientRect();
        const targetTop = Math.max(0, scroller.scrollTop + (anchorRect.top - scrollerRect.top) - 24);
        smoothScrollTo(scroller, targetTop, 760, function() {
          const form = doc.querySelector('[data-testid="stForm"]');
          if (form) {
            form.classList.remove('search-arrived');
            void form.offsetWidth;
            form.classList.add('search-arrived');
            setTimeout(() => form.classList.remove('search-arrived'), 1100);
          }
          const inp = doc.querySelector('input[aria-label="Pertanyaan atau kata kunci"]');
          if (inp && inp.focus) {
            try { inp.focus({ preventScroll: true }); } catch (_) {}
          }
        });
        return;
      }

      const navLabel = ev.target.closest && ev.target.closest('[data-testid="stHorizontalBlock"] [data-testid="stRadio"] label');
      if (navLabel && navLabel.closest('[data-testid="stHorizontalBlock"]')?.querySelector('.nav-brand')) {
        const scroller = getScroller();
        if (scroller && scroller.scrollTop > 100) {
          smoothScrollTo(scroller, 0, 420);
        }
      }
    }, true);
  } catch (_) {}
})();
</script>
"""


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
    """Render an airy, modern architectural SVG visualization of the IR pipeline.

    Light studio aesthetic with subtle geometric grid, corner crop-marks,
    smooth cubic Bezier signal curves, hexagonal Semantic/RRF fusion core,
    and Top-k ranked document previews. Pure SVG + CSS motion (disabled under
    prefers-reduced-motion). Zero copied assets; reflects real Tugas 3 specs.
    """
    return (
        '<div class="hero-diagram-card" aria-label="Visualisasi interaktif arsitektur retrieval Cyberfield">'
        '<div class="diagram-head">'
        '<span class="diagram-title"><span class="diagram-dot"></span>RETRIEVAL ARCHITECTURE</span>'
        '<span class="diagram-spec">384D · RRF K=60</span>'
        "</div>"
        '<svg class="pipeline-svg" viewBox="0 0 460 258" fill="none" xmlns="http://www.w3.org/2000/svg" role="img">'
        "<defs>"
        '<pattern id="cfGrid" width="20" height="20" patternUnits="userSpaceOnUse">'
        '<path d="M 20 0 L 0 0 0 20" fill="none" stroke="#EAEBE5" stroke-width="0.75"/>'
        "</pattern>"
        '<filter id="softNodeShadow" x="-12%" y="-12%" width="124%" height="130%">'
        '<feDropShadow dx="0" dy="3" stdDeviation="4" flood-color="#141414" flood-opacity="0.05"/>'
        "</filter>"
        "</defs>"
        # Subtle architectural dot/grid background + editorial corner crop marks
        '<rect x="6" y="6" width="448" height="246" rx="8" fill="url(#cfGrid)"/>'
        '<path d="M12 22 V12 H22 M438 12 H448 V22 M12 236 V246 H22 M438 246 H448 V236" stroke="#C8C9C2" stroke-width="1.2" stroke-linecap="round"/>'
        # Smooth cubic Bezier connector curves (left inputs -> center hex core)
        '<path d="M124 56 C168 56, 166 124, 198 128" stroke="#D5D6D0" stroke-width="1.35"/>'
        '<path d="M124 128 C158 128, 172 128, 198 128" stroke="#D5D6D0" stroke-width="1.35"/>'
        '<path d="M124 200 C168 200, 166 132, 198 128" stroke="#D5D6D0" stroke-width="1.35"/>'
        # Smooth cubic Bezier connector curves (center hex core -> right ranked outputs)
        '<path d="M262 128 C294 124, 294 56, 332 56" stroke="#D5D6D0" stroke-width="1.35"/>'
        '<path d="M262 128 C292 128, 304 128, 332 128" stroke="#D5D6D0" stroke-width="1.35"/>'
        '<path d="M262 128 C294 132, 294 200, 332 200" stroke="#D5D6D0" stroke-width="1.35"/>'
        # Flowing Copper Signal Pulses along Bezier curves
        '<path class="svg-signal s1" d="M124 56 C168 56, 166 124, 198 128" stroke="#C65D24" stroke-width="1.8" stroke-linecap="round"/>'
        '<path class="svg-signal s2" d="M124 128 C158 128, 172 128, 198 128" stroke="#C65D24" stroke-width="1.8" stroke-linecap="round"/>'
        '<path class="svg-signal s3" d="M124 200 C168 200, 166 132, 198 128" stroke="#171918" stroke-width="1.6" stroke-linecap="round"/>'
        '<path class="svg-signal s4" d="M262 128 C294 124, 294 56, 332 56" stroke="#C65D24" stroke-width="1.9" stroke-linecap="round"/>'
        '<path class="svg-signal s5" d="M262 128 C292 128, 304 128, 332 128" stroke="#171918" stroke-width="1.5" stroke-linecap="round"/>'
        '<path class="svg-signal s6" d="M262 128 C294 132, 294 200, 332 200" stroke="#898A85" stroke-width="1.4" stroke-linecap="round"/>'
        # Left Input Node 1: Query ID
        '<g class="svg-float f1" filter="url(#softNodeShadow)">'
        '<rect x="20" y="34" width="104" height="44" rx="7" fill="#FFFFFF" stroke="#DDDED9" stroke-width="1.1"/>'
        '<rect x="30" y="45" width="22" height="22" rx="5" fill="#FBF1EB"/>'
        '<circle cx="40" cy="55" r="4.5" stroke="#C65D24" stroke-width="1.5"/>'
        '<line x1="43.5" y1="58.5" x2="46.5" y2="61.5" stroke="#C65D24" stroke-width="1.5" stroke-linecap="round"/>'
        '<text x="60" y="53" fill="#898A85" font-family="IBM Plex Mono, monospace" font-size="7.5" letter-spacing="0.08em">INPUT</text>'
        '<text x="60" y="65" fill="#141414" font-family="Manrope, sans-serif" font-size="10.5" font-weight="700">Query ID</text>'
        "</g>"
        # Left Input Node 2: MiniLM 384D
        '<g class="svg-float f2" filter="url(#softNodeShadow)">'
        '<rect x="20" y="106" width="104" height="44" rx="7" fill="#FFFFFF" stroke="#C65D24" stroke-opacity="0.55" stroke-width="1.15"/>'
        '<rect x="30" y="117" width="22" height="22" rx="5" fill="#171918"/>'
        '<circle cx="41" cy="128" r="3.5" fill="#C65D24" class="svg-pulse"/>'
        '<text x="60" y="125" fill="#C65D24" font-family="IBM Plex Mono, monospace" font-size="7.5" letter-spacing="0.08em">DENSE</text>'
        '<text x="60" y="137" fill="#141414" font-family="Manrope, sans-serif" font-size="10.5" font-weight="700">384D Vec</text>'
        "</g>"
        # Left Input Node 3: Lexical BM25
        '<g class="svg-float f3" filter="url(#softNodeShadow)">'
        '<rect x="20" y="178" width="104" height="44" rx="7" fill="#FFFFFF" stroke="#DDDED9" stroke-width="1.1"/>'
        '<rect x="30" y="189" width="22" height="22" rx="5" fill="#F2F2EE"/>'
        '<line x1="35" y1="196" x2="47" y2="196" stroke="#141414" stroke-width="1.5" stroke-linecap="round"/>'
        '<line x1="35" y1="200" x2="44" y2="200" stroke="#62635F" stroke-width="1.5" stroke-linecap="round"/>'
        '<line x1="35" y1="204" x2="46" y2="204" stroke="#898A85" stroke-width="1.5" stroke-linecap="round"/>'
        '<text x="60" y="197" fill="#898A85" font-family="IBM Plex Mono, monospace" font-size="7.5" letter-spacing="0.08em">LEXICAL</text>'
        '<text x="60" y="209" fill="#141414" font-family="Manrope, sans-serif" font-size="10.5" font-weight="700">BM25/IDF</text>'
        "</g>"
        # Central Hexagonal Semantic / RRF Fusion Core
        '<g class="svg-core">'
        '<circle cx="230" cy="128" r="40" stroke="#C65D24" stroke-opacity="0.18" stroke-width="1" stroke-dasharray="4 5" class="svg-orbit"/>'
        '<polygon points="230,94 259,111 259,145 230,162 201,145 201,111" fill="#FFFFFF" stroke="#C65D24" stroke-width="1.6" filter="url(#softNodeShadow)"/>'
        '<polygon points="230,104 251,116 251,140 230,152 209,140 209,116" fill="#FBF1EB" stroke="#C65D24" stroke-opacity="0.35" stroke-width="1"/>'
        '<circle cx="230" cy="128" r="5" fill="#C65D24" class="svg-pulse"/>'
        '<text x="230" y="180" text-anchor="middle" fill="#62635F" font-family="IBM Plex Mono, monospace" font-size="8" font-weight="600" letter-spacing="0.09em">COSINE × RRF</text>'
        "</g>"
        # Right Output 1 (Top-1 Highlighted Rank)
        '<g class="svg-float f2" filter="url(#softNodeShadow)">'
        '<rect x="332" y="34" width="108" height="44" rx="7" fill="#FFFFFF" stroke="#C65D24" stroke-width="1.35"/>'
        '<rect x="342" y="45" width="20" height="20" rx="4" fill="#C65D24"/>'
        '<text x="352" y="58.5" text-anchor="middle" fill="#FFFFFF" font-family="IBM Plex Mono, monospace" font-size="9" font-weight="600">01</text>'
        '<rect x="370" y="48" width="58" height="5" rx="2.5" fill="#171918"/>'
        '<rect x="370" y="58" width="42" height="4" rx="2" fill="#C65D24" fill-opacity="0.55"/>'
        "</g>"
        # Right Output 2 (Rank 02)
        '<g class="svg-float f3" filter="url(#softNodeShadow)">'
        '<rect x="332" y="106" width="108" height="44" rx="7" fill="#FFFFFF" stroke="#DDDED9" stroke-width="1.1"/>'
        '<rect x="342" y="117" width="20" height="20" rx="4" fill="#F2F2EE"/>'
        '<text x="352" y="130.5" text-anchor="middle" fill="#62635F" font-family="IBM Plex Mono, monospace" font-size="9" font-weight="600">02</text>'
        '<rect x="370" y="120" width="50" height="5" rx="2.5" fill="#62635F" fill-opacity="0.55"/>'
        '<rect x="370" y="130" width="34" height="4" rx="2" fill="#DDDED9"/>'
        "</g>"
        # Right Output 3 (Rank 03)
        '<g class="svg-float f1" filter="url(#softNodeShadow)">'
        '<rect x="332" y="178" width="108" height="44" rx="7" fill="#FFFFFF" stroke="#DDDED9" stroke-width="1.1"/>'
        '<rect x="342" y="189" width="20" height="20" rx="4" fill="#F2F2EE"/>'
        '<text x="352" y="202.5" text-anchor="middle" fill="#898A85" font-family="IBM Plex Mono, monospace" font-size="9" font-weight="600">03</text>'
        '<rect x="370" y="192" width="44" height="5" rx="2.5" fill="#898A85" fill-opacity="0.45"/>'
        '<rect x="370" y="202" width="28" height="4" rx="2" fill="#EAEBE5"/>'
        "</g>"
        "</svg>"
        '<div class="diagram-foot">'
        '<span><em>Query</em> → <em>BM25 / TF-IDF</em> × <em>MiniLM 384D</em> → <em>Top-k</em></span>'
        "<span>148 DOCS</span>"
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
