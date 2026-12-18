# Checklist Tugas 3 sesuai instruksi dosen

| Ketentuan | File / bukti | Status saat paket dibuat |
|---|---|---|
| Dataset Tugas 1 ≥100; kualitas dan ID valid | `data/`, `src/indexing.py` | **Selesai, 148 dokumen** |
| ≥10 query + ground truth / kriteria | `evaluation/queries.csv` | **Selesai, 15 query** |
| Model Sentence Transformers dan alasan | `src/semantic.py`, BAB III | **Kode ada, unduh model menunggu Colab** |
| Embedding dokumen dan query dengan model sama | `src/semantic.py`, notebook | **Kode ada; hasil nyata menunggu Colab** |
| Cosine similarity dan Semantic Top-5 | `src/semantic.py`, notebook, `app.py` | **Kode ada; hasil nyata menunggu Colab** |
| Pembanding klasik Tugas 2, korpus/query sama | `src/bm25.py`, `src/tfidf_retrieval.py` | **Diuji** |
| Minimal 2 contoh perbedaan ranking | `run_experiments.py` → `results/ranking_comparison_at5.csv` | **Otomatis setelah Semantic berjalan** |
| ≥2 metrik K konsisten | `src/metrics.py`, `run_experiments.py` | **4 metrik @5, klasik diuji** |
| Tabel evaluasi SEMANTIC vs BM25 | `results/summary_at5.csv` dan laporan | **Belum ada hasil asli Semantic** |
| Pengayaan pilih satu: Hybrid RRF | `src/modern_engine.py` | **Kode dan tes RRF siap, inference menunggu model** |
| Antarmuka query, Top-5, skor, judul, teks | `app.py` Streamlit | **Kode ada, perlu demo nyata** |
| Laporan PDF BAB I–VI dan referensi | `Laporan_Tugas_3_Modern_IR.pdf` | **Draf terstruktur, diperbarui otomatis setelah inference** |
| Notebook runnable | `notebooks/Tugas_3_Semantic_Hybrid_Colab.ipynb` | **Kode valid; Run All harus di Colab berinternet** |
| Video demonstrasi 5–7 menit | `video/Video_Panduan_Presentasi_Tugas_3_6_Menit.mp4` | **Video panduan 6 menit; masih perlu screen recording output Semantic aktual** |
| Library/model/parameter dicantumkan | `requirements.txt`, `cache/manifest.json` | **Model dan parameter dicatat; versi dicatat otomatis saat run** |

**Jangan mengumpulkan sebagai hasil eksperimen final sebelum notebook menghasilkan 4 baris metode (BM25, TF-IDF, Semantic, Hybrid), membentuk file embeddings, dan ada rekaman demo Semantic Search yang benar-benar berjalan.**
