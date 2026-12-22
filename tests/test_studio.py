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
