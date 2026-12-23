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
web/                       # antarmuka terakota, visual, animasi, font dan pustaka lokal
ui/service.py              # validasi, cache, proyeksi PCA dan pencarian
tools/map.js               # sumber peta Three.js sebelum dibundel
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

Seluruh elemen UI dan copy Cyberfield disusun secara independen.


## Panduan Cyberfield Terakota

1. Pilih BM25 untuk kata kunci atau Semantic Search untuk mencari berdasarkan makna. Klik contoh untuk langsung mencari. Mengganti metode atau jumlah hasil akan menjalankan ulang kueri yang terisi.
2. Tekan ikon penanda untuk menyimpan artikel selama tab terbuka. Muat ulang akan menghapus daftar. Klik judul untuk membuka sumber Wikipedia. Tombol CSV menyimpan peringkat.
3. Pilih Bandingkan untuk melihat empat daftar dan dokumen yang muncul di semuanya. Jika unduhan model gagal, hasil metode leksikal tetap tersedia dengan keterangan.
4. Di Evaluasi pilih batas 5 atau 10, metrik, dan kueri. Top-10 hanya mencakup BM25 dan TF-IDF sesuai CSV. Top-15 tersedia untuk pencarian. Bagian bawah menyediakan rincian dan unduhan CSV.
5. Di peta, seret titik atau pilih artikel dari daftar. Tiga artikel terkait berasal dari produk titik vektor dokumen ternormalisasi 384 dimensi. Proyeksi PCA tiga dimensi hanya digunakan untuk tampilan.

GSAP menangani animasi dan Three.js menangani rotasi serta proyeksi titik yang digambar dengan Canvas. Aset tersedia lokal. JavaScript menggunakan komponen Streamlit sehingga tidak perlu layanan Node tambahan. Untuk membangun ulang peta setelah mengubah tools/map.js, pasang three@0.188.0 dan esbuild@0.28.2 melalui npm, lalu jalankan `npx esbuild tools/map.js --bundle --minify --outfile=web/map.js`. Jangan unggah node_modules.

Ilustrasi gembok dibuat khusus dengan AI. Dokumentasi, laporan dan pratinjau statis versi lama disimpan untuk riwayat eksperimen. Gunakan app.py untuk tampilan terbaru. Lisensi font dan Three.js ada di web/vendor. Ketentuan GSAP tersedia di https://gsap.com/standard-license.

## Pembaruan gulir Terakota V2

Streamlit menampilkan komponen di dalam iframe dengan scrolling=no. Elemen #viewport memegang guliran vertikal, termasuk pada halaman Evaluasi, Metodologi dan Bandingkan. CSS touch-action pada peta membiarkan usapan vertikal menggulir halaman. Seret mendatar untuk memutar peta. Mode pengurangan gerakan mengikuti sistem operasi.

Untuk memperbarui versi terakota pertama, salin app.py, web/index.html, web/app.js, web/style.css dan web/archive.webp sesuai susunan folder. Pertahankan berkas lain. Pindahkan kelimanya dalam satu commit agar Streamlit memuat paket yang konsisten. Uji setelah aplikasi selesai dimuat dengan menggulir ke Panduan pencarian, Peta artikel, lalu Kembali ke atas.

## Cyberfield Espresso V3

Gunakan app.py seperti sebelumnya. File web/espresso.css mengatur tema dan web/motion.js mengatur transisi tombol, tampilan daftar kueri dan animasi berbasis posisi gulir. GSAP dan aset visual disajikan dari folder web. Buka Semua kueri untuk mencoba salah satu dari 15 pencarian dengan metode yang sedang aktif. Pengguna yang memilih pengurangan gerakan tetap bisa menelusuri seluruh konten. Jika ingin melihat perubahan preferensi gerakan, muat ulang aplikasi. Ilustrasi gembok kayu dibuat dengan AI.

## Cyberfield Archive V4

Gunakan app.py untuk Streamlit. Tema baru berada di web/archive.css. Gambar hero merupakan ilustrasi yang dibuat dengan AI. Untuk memperbarui Espresso V3 cukup gabungkan enam file dari ZIP pembaruan ke direktori utama tanpa menghapus file lainnya. Commit dan push perubahan secara bersamaan. Jika aplikasi masih menampilkan desain lama, muat ulang setelah Streamlit selesai menjalankan ulang aplikasi.
