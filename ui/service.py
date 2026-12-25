"""Read-only bridge between the web component and the research engine."""
import csv
import json
import logging
from pathlib import Path
from threading import Lock

import numpy as np
import streamlit as st
from sklearn.decomposition import PCA
from src.modern_engine import ModernSearchEngine
from ui.components import safe_url

ROOT = Path(__file__).resolve().parents[1]
METHODS = ("bm25", "tfidf", "semantic", "hybrid")


def rows(path):
    with (ROOT / path).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def pipeline(docs):
    """Angka tahap penelitian untuk cerita bergulir. Semua dibaca dari berkas riset."""
    index = json.loads((ROOT / "index/inverted_index.json").read_text("utf8"))["metadata"]
    first = rows("evaluation/queries.csv")[0]
    ranked = {m: [] for m in METHODS}
    for r in rows("results/rankings_at5.csv"):
        if r["query_id"] == first["query_id"]:
            ranked[r["method"]].append(dict(id=r["doc_id"], title=r["title"], rank=int(r["rank"]),
                                            score=float(r["score"]), relevant=r["relevant"] == "1"))
    lengths = [int(d["doc_length"]) for d in docs]
    return dict(lengths=lengths, tokens=sum(lengths), vocabulary=index["vocabulary_size"],
                query=first["query"], relevant=first["ground_truth_doc_ids"].split(";"),
                rankings=ranked)


@st.cache_data(show_spinner=False)
def catalog():
    meta = json.loads((ROOT / "cache/manifest.json").read_text("utf8"))
    docs = rows("data/dataset_preprocessed.csv")
    with np.load(ROOT / "cache/doc_embeddings.npz", allow_pickle=False) as z:
        xyz = PCA(3, svd_solver="full").fit_transform(z["documents"])
        vectors = z["documents"]
        sim = vectors @ vectors.T
        np.fill_diagonal(sim, -np.inf)
        neighbors = np.argsort(-sim, axis=1)[:, :3].tolist()
    assert len(xyz) == len(docs) == meta["n_documents"]
    return dict(
        pipeline=pipeline(docs), neighbors=neighbors, papers=[dict(title=d["title"], url=safe_url(d["url"]), id=d["doc_id"], xyz=p.tolist())
                for d, p in zip(docs, xyz)],
        queries=[d["query"] for d in rows("evaluation/queries.csv")],
        metrics={str(k): dict(summary=rows(f"results/summary_at{k}.csv"),
                              detail=rows(f"results/metrics_at{k}.csv")) for k in (5, 10)},
        meta={k: meta[k] for k in ("model_id", "dim", "n_chunks", "chunk_words",
                                    "chunk_overlap", "corpus_sha256")})


@st.cache_resource(show_spinner=False)
def engine(dense):
    obj = ModernSearchEngine(ROOT)
    if dense:
        obj.prepare_semantic(show_progress=False)
    return obj, Lock()


def search(req):
    result = dict(id=req["id"], lists={}, failures=[])
    query = str(req.get("q", "")).strip()
    k, method = req.get("k"), req.get("method")
    if not 0 < len(query) <= 300 or k not in (5, 10, 15) or method not in (*METHODS, "all"):
        return dict(result, error="Periksa kueri, metode, dan jumlah hasil.")
    for name in METHODS if method == "all" else (method,):
        dense = name in ("semantic", "hybrid")
        if dense and "semantic" in result["failures"]:
            result["failures"].append(name)
            continue
        try:
            obj, lock = engine(dense)
            # SemanticIndex caches the last query vector. Keep concurrent sessions isolated.
            with lock:
                hits = obj.search(query, name, k)
            result["lists"][name] = [dict(h, url=safe_url(h["url"])) for h in hits]
        except Exception:
            logging.exception("Pencarian gagal untuk %s", name)
            result["failures"].append(name)
    return result
