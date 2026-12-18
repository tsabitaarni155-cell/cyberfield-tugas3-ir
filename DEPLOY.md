# Cyberfield — GitHub dan Streamlit Community Cloud

## A. Struktur folder
Root repository **adalah** folder yang berisi `app.py`, `requirements.txt`, `src/`, `data/`, `index/`, `cache/`, `results/`, `ui/`. Jangan push folder induk yang membuat entrypoint menjadi `Tugas_3_Modern_IR_Keamanan_Siber/app.py` kecuali mengubah pengaturan deploy.

## B. GitHub Tsabita
1. Pastikan masuk ke `https://github.com/tsabitaarni155-cell` dan punya izin membuat repository.
2. Buat repository baru misalnya **cyberfield-tugas3-ir**, dengan kondisi kosong (jangan auto README/.gitignore untuk menghindari konflik awal).
3. Buka terminal di **root proyek** dan jalankan:

```bash
git init
git branch -M main
git add .
git commit -m "feat: Cyberfield modern IR demo and verified task 3 artifacts"
git remote add origin https://github.com/tsabitaarni155-cell/cyberfield-tugas3-ir.git
git push -u origin main
```

4. Jika repository sudah punya commit atau izin ditolak, **jangan force push**. Periksa remote dan selesaikan konflik dengan aman.
5. Pastikan `.gitignore` mengecualikan cache Python, token, environment, dan file rahasia. **Jangan menghapus `cache/doc_embeddings.npz` maupun `cache/manifest.json`: kedua file ini dibutuhkan runtime.**

## C. Streamlit Community Cloud
1. Masuk ke `https://share.streamlit.io/`, gunakan GitHub yang memiliki akses repository.
2. `Create app` → `Deploy a public app from GitHub`.
3. Repository: `tsabitaarni155-cell/cyberfield-tugas3-ir` (setelah repository benar-benar dibuat).
4. Branch: `main`. Main file path: **`app.py`**.
5. Python 3.11 jika pilihan runtime tersedia.
6. Deploy. Pada kunjungan pertama aplikasi memakai cache embedding dokumen; untuk query Semantic/Hybrid model Transformer pretrained akan diunduh sekali oleh server.
7. Periksa logs dan uji `injeksi SQL` menggunakan BM25 lalu `cara mencegah phishing` menggunakan Semantic. Periksa semua metode, Top-k, perbandingan, dan halaman evaluasi.

## D. Catatan performa
- Inference 148 dokumen tidak memerlukan GPU di Streamlit Cloud, tetapi cold start model dapat lebih lambat; cache model/engine dengan `@st.cache_resource`.
- Cache file embedding dokumen bukan bobot model. Hugging Face harus dapat diakses ketika server pertama kali melakukan query Semantic/Hybrid.
- Jangan pakai path hardcoded `/content/drive/` pada aplikasi publik.
- Jika build kehabisan RAM, kurangi dependensi tidak perlu dan audit logs; jangan mengganti model atau menyembunyikan kegagalan model.

## E. Menjalankan lokal

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

Buka `http://localhost:8501`.

## F. Status yang sah
Paket ZIP ini **bukan** bukti bahwa GitHub sudah di-push atau website sudah live. Hanya sebut berhasil setelah memeriksa URL repository dan URL live yang nyata.
