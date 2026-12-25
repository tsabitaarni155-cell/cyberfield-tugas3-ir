# CYBERFIELD — Intelligence Search Lab

Website demo Tugas 3 **Modern Information Retrieval**. UI editorial yang modern, clean dan responsif, memakai **kode penelitian asli** (BM25, TF-IDF + Cosine, Semantic Search dan Hybrid RRF).

## Ringkasan

| Komponen | Isi |
|---|---|
| Domain | Keamanan siber, Wikipedia Bahasa Indonesia |
| Dokumen | 148 hasil crawling Tugas 1 |
| Evaluasi | 15 query dan ground truth Tugas 2 |
| Dense model | `paraphrase-multilingual-MiniLM-L12-v2` |
| Embedding | 384 dimensi / 1.161 chunk, hasil Colab aktual |
| Hybrid | Reciprocal Rank Fusion (RRF, k=60) |
| UI | 4 bagian: Pencarian, Bandingkan, Evaluasi, Metodologi |

## Cara menjalankan

```bash
pip install -r requirements.txt
streamlit run app.py
```

Buka `http://localhost:8501`. Saat pertama menguji Semantic Search atau Hybrid, model Sentence Transformers pretrained diunduh jika belum ada di komputer/Cloud. Embedding dokumen di `cache/` sudah dihitung; **tidak perlu training ulang**.

## Struktur inti

```text
app.py                     # app Streamlit / frontend entrypoint
web/                       # antarmuka V7: index.html, style.css, app.js, story.js, motion.js, map.js, icons.js
ui/service.py              # validasi, cache, proyeksi PCA dan pencarian
tools/render-cards.html    # perender ilustrasi 148 kartu (WebGL2, tanpa pustaka)
classic.py                 # antarmuka lama untuk pengujian regresi
ui/components.py           # helper presentasi murni (HTML escaping, URL guard, overlap, bar metrik)
src/                       # retrieval & model asli (jangan ubah untuk redesign)
data/                      # dataset asli dan hasil preprocessing (148 dokumen)
index/                     # inverted index dari Tugas 2
cache/                     # embedding nyata (148×384, 1.161 chunk) + manifest model
results/                   # hasil evaluasi aktual (summary_at5.csv, metrics_at5.csv)
tests/                     # unit test backend (test_task3.py) & regresi UI/AppTest (test_ui_helpers.py)
notebooks/                 # eksperimen Google Colab
AGENTS.md                  # instruksi untuk coding agent
SKILL.md                   # workflow Antigravity
PROMPT_ANTIGRAVITY_CYBERFIELD.md
DEPLOY.md                  # push GitHub & Streamlit Cloud
```

## Angka evaluasi
Semua angka pada halaman Evaluasi diambil dari berkas summary dan metrics untuk Top-5 dan Top-10 di `results/` — tidak hardcode. Interpretasi memerlukan kehati-hatian karena label relevansi adalah penilaian berbasis topik, belum validasi multi-anotator.

## Batasan
- Repository tidak memuat bobot pretrained Sentence Transformers sehingga akses internet diperlukan saat model pertama kali diunduh di lingkungan baru.
- Hasil retrieval dan evaluasi memiliki batasan korpus kecil (148 dokumen).
- Skala skor BM25, cosine dan RRF berbeda; jangan membandingkan besaran skornya secara langsung.
- Video panduan lama tidak sama dengan demonstrasi web aktual. Lakukan rekaman demo live setelah deploy.

## Pengujian

```bash
pip install -r requirements-dev.txt
python -m pytest -q tests
python -m py_compile app.py ui/styles.py
```

`AGENTS.md` mendefinisikan batas perubahan sumber penelitian; `SKILL.md` dan prompt membantu Antigravity memoles desain tanpa mengubah perhitungan model.

## Deployment
Lihat [DEPLOY.md](DEPLOY.md). Target GitHub yang direncanakan adalah `tsabitaarni155-cell`, tetapi tidak ada push atau deployment publik yang dilakukan hanya dengan membuat paket ini.

## Referensi visual (inspirasi, bukan salinan)
- https://www.copyhaste.app/
- https://www.identia.com/
- https://pechschwarz.com/

Seluruh elemen UI dan copy Cyberfield disusun secara independen.


## Panduan penggunaan

1. Ketik topik atau pilih contoh di hero, pilih metode, lalu tekan **Cari artikel**. Setelah pencarian pertama, mengganti metode atau jumlah hasil langsung memperbarui hasil kueri yang sama.
2. Tekan ikon penanda untuk menyimpan artikel selama tab terbuka. Klik judul untuk membuka sumber Wikipedia. **Unduh CSV** menyimpan peringkat.
3. **Bandingkan** menampilkan empat daftar berdampingan. Sorot satu artikel untuk melihat posisinya di kolom lain. Jika model gagal dimuat, hasil BM25 dan TF-IDF tetap tersedia dengan keterangan.
4. **Evaluasi** menyediakan batas 5 atau 10, empat metrik, dan pilihan kueri. Top 10 hanya mencakup BM25 dan TF-IDF sesuai CSV.
5. **Metodologi** merangkum lima tahap penelitian dan parameternya. Di peta, tiga artikel terkait dihitung dari vektor asli 384 dimensi, sedangkan proyeksi PCA hanya untuk tampilan.

## Studio V7

### Alur beranda

Hero dan pencarian, hasil, pernyataan singkat, **alur proyek** (Korpus, Indeks, Vektor, Peringkat, Evaluasi), empat metode, ringkasan evaluasi, lalu peta artikel.

Alur proyek digerakkan oleh guliran. Satu kartu mewakili satu artikel, dan semua posisi berasal dari data penelitian:

| Tahap | Sumber |
|---|---|
| Korpus | 148 dokumen di `data/dataset_preprocessed.csv` |
| Indeks | `doc_length` tiap dokumen, `vocabulary_size` di `index/inverted_index.json` |
| Vektor | PCA dari `cache/doc_embeddings.npz` |
| Peringkat dan Evaluasi | Kueri Q01 di `results/rankings_at5.csv` |

Data ini disiapkan oleh `pipeline()` di `ui/service.py` dan diuji di `tests/test_studio.py`. Diagram empat metode dihitung dari angka yang sama.

### Tampilan dan gerak

- Hitam `#0B0B0C`, putih `#FAFAFA`, dan satu aksen oranye `#FF5A1F`. Huruf Manrope. Wadah bersudut 20 px, kontrol 12 px.
- Ikon berasal dari satu keluarga di `web/icons.js`.
- Animasi memakai Canvas, CSS, Web Animations, dan View Transitions bawaan browser. Tidak ada pustaka JavaScript tambahan.
- Gulir tetap milik browser di `#viewport`. Roda mouse dan sentuhan tidak dicegat.
- Preferensi pengurangan gerak dihormati: animasi hilang dan alur proyek berpindah langsung antar tahap.

### Ilustrasi kartu

`hero.webp`, `hero-m.webp`, `macro.webp`, dan 30 frame di `web/film/` dirender dengan `tools/render-cards.html`. Deretannya berisi tepat 148 kartu. Kartu yang terangkat berada di urutan D12, D25, D51, dan D57, yaitu ground truth kueri Q01. Halaman tersebut menyediakan fungsi `render({w, h, spp, lift, ro, ta, zoom, focus})` yang menghasilkan gambar WebP.

Lisensi font ada di `web/vendor`.

### Jika server lokal tersendat

Gunakan versi di `requirements.txt`. Pada transformers 5, pemantau berkas Streamlit memindai ribuan modul setelah model dimuat. Jika memakai versi itu, jalankan:

```bash
streamlit run app.py --server.fileWatcherType none
```
