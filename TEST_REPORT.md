# Uji lokal Cyberfield Terakota — versi awal

- Python 3.12, Streamlit 1.69.0, sentence-transformers 3.4.1, transformers 4.48.3, PyTorch 2.6 CPU. Bobot MiniLM diunduh terpisah. Pengujian browser menggunakan cache model lokal.
- 23 tes lulus, termasuk pengujian lama terhadap classic.py dan pengujian jembatan data baru. Satu peringatan deprekasi dari plugin pengujian.
- Chromium pada 1440, 768, dan 390 piksel untuk halaman pencarian. Di desktop diuji contoh injeksi SQL, simpan D32, perbandingan empat metode, evaluasi, dan peta.
- Kueri keamanan jaringan menghasilkan 5, 10 dan 15 hasil per metode. Urutan Top-5 cocok dengan CSV untuk empat metode. Urutan Top-10 cocok untuk dua metode yang tersedia di CSV. Tidak ada acuan CSV Top-15.
- Belum menguji deploy di Streamlit Community Cloud. Isi folder penelitian dipertahankan dari arsip asli.

## Terakota V2
23 tes lulus. Chromium lokal dengan iframe scrolling=no diuji pada 390×844, 768×900, 1440×930, dan 1920×870. Gulir roda mouse pada desktop dan tablet, simulasi usap pada ponsel termasuk di atas peta, End, kembali ke atas, pencarian BM25 D32 dan gulir evaluasi berhasil. Lebar 768 memakai pengurangan gerakan. Model tidak diubah. Pengujian inferensi semantik pada laporan di atas berasal dari versi awal. Belum dipasang ke situs publik.

## Espresso V3
23 tes lulus. Chromium lokal diuji pada 390, 768, 1440 dan 1920 piksel. Uji mencakup roda mouse, tombol End, sentuhan simulasi di atas peta, mode pengurangan gerakan pada 768 px, pencarian BM25, dan guliran evaluasi. Memilih injeksi SQL dari daftar Semua kueri memunculkan D32. Berkas mesin pencarian dan penelitian tetap sama dengan V2. Model MiniLM tidak diuji ulang di V3. Belum dipasang di Streamlit Cloud.

## Archive V4
23 tes lokal lulus. Pemeriksaan Chromium mencakup navigasi dan beranda pada lebar 320, 390, 540, 768, 1024, 1366, 1440 dan 1920 piksel. Scroll, tombol End, sentuhan simulasi, posisi hasil pencarian BM25 dan perpindahan menu diperiksa secara lokal. Kode dan data penelitian sama dengan V3. Model semantik tidak diuji ulang atau diubah. Belum diterapkan ke situs publik.
