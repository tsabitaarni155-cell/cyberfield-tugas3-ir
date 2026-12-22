# Memperbarui Cyberfield di Streamlit

1. Ekstrak ZIP baru ke folder sementara. Salin isi Cyberfield_Tugas3 ke salinan lokal repositori tsabitaarni155-cell/cyberfield-tugas3-ir yang sudah diperbarui. Pertahankan folder .git milik repositori. Jika ada perubahan lokal, cadangkan lebih dulu.
2. Pastikan app.py, requirements.txt, web/, ui/, src/, data/, index/, cache/, evaluation/ dan results/ berada di tingkat utama. Sertakan .streamlit/config.toml.
3. Gunakan Python 3.11 atau 3.12 dan lingkungan virtual bersih. Jalankan `python -m pip install -r requirements.txt`, kemudian `python -m streamlit run app.py`.
4. Periksa perubahan dengan git status dan git diff, lalu commit dan push pembaruan ke cabang main. Aplikasi Streamlit yang sudah terhubung dapat menggunakan repositori dan alamat lama. Pastikan berkas utama tetap app.py.
5. Coba injeksi SQL dengan BM25, lalu keamanan jaringan di Bandingkan. Koneksi internet dan memori server diperlukan untuk pemuatan awal MiniLM dari Hugging Face. Jika gagal, periksa log aplikasi. Jangan mengganti model atau menghapus cache penelitian.

Versi lama dapat dibuka secara lokal dengan `python -m streamlit run classic.py`.
