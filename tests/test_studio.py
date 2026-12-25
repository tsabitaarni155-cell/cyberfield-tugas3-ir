"""Checks for the new component and ranking bridge."""
from ui.service import catalog, search, engine


def test_catalog():
    data = catalog()
    assert len(data["papers"]) == len(data["neighbors"]) == 148
    assert all(i not in near and len(set(near)) == 3 for i, near in enumerate(data["neighbors"]))
    for k in ["5", "10"]:
        assert len(data["metrics"][k]["detail"]) == (60 if k=="5" else 30)
        assert len(data["metrics"][k]["summary"]) == (4 if k=="5" else 2)


def test_bridge():
    for method in ["bm25", "tfidf"]:
        for k in [5, 10, 15]:
            req = dict(id="test", q="keamanan jaringan", method=method, k=k)
            assert search(req)["lists"][method] == engine(False)[0].search(req["q"], method, k)
    assert search(dict(id="empty", q=" ", method="bm25", k=5))["error"]


def test_pipeline_matches_research_files():
    flow = catalog()["pipeline"]
    assert len(flow["lengths"]) == 148 and flow["tokens"] == sum(flow["lengths"])
    assert set(flow["rankings"]) == {"bm25", "tfidf", "semantic", "hybrid"}
    for method in ("bm25", "tfidf"):
        live = engine(False)[0].search(flow["query"], method, 5)
        assert [h["doc_id"] for h in live] == [h["id"] for h in flow["rankings"][method]]
    for hits in flow["rankings"].values():
        assert [h["rank"] for h in hits] == [1, 2, 3, 4, 5]
        assert all(h["relevant"] == (h["id"] in flow["relevant"]) for h in hits)
