"""Laporan BAB I-VI dari angka aktual; tidak memalsukan semantic scores.
Dijalankan ulang setelah `python run_experiments.py --k 5` untuk melengkapi hasil final.
"""
from __future__ import annotations
import json,shutil,os
from pathlib import Path
from docx import Document
from docx.shared import Pt,Cm,Inches,RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT,WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from reportlab.platypus import SimpleDocTemplate,Paragraph,Table,TableStyle,PageBreak,Spacer,Image,KeepTogether
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER,TA_JUSTIFY,TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import pandas as pd
from xml.sax.saxutils import escape

ROOT=Path(__file__).resolve().parent
OUTDOC=ROOT/'Laporan_Tugas_3_Modern_IR.docx';OUTPDF=ROOT/'Laporan_Tugas_3_Modern_IR.pdf'
raw=pd.read_csv(ROOT/'data'/'dataset_crawling_ir.csv',keep_default_na=False)
queries=pd.read_csv(ROOT/'evaluation'/'queries.csv',keep_default_na=False)
summary=pd.read_csv(ROOT/'results'/'summary_at5.csv')
metrics=pd.read_csv(ROOT/'results'/'metrics_at5.csv')
rankings=pd.read_csv(ROOT/'results'/'rankings_at5.csv')
full= {'bm25','semantic','hybrid'}<=set(summary['method'])
differences= pd.read_csv(ROOT/'results'/'ranking_comparison_at5.csv') if full and (ROOT/'results'/'ranking_comparison_at5.csv').exists() else None

def num(m,c):
    z=summary[summary.method==m]
    return '—' if z.empty else f'{float(z.iloc[0][c]):.4f}'

# all body items built once, rendered to DOCX and PDF with distinct implementations
B=[]
def H(s,lv=1):B.append(('h'+str(lv),s))
def P(s):B.append(('p',s))
def T(headers, rows):B.append(('table',([str(v) for v in headers],[[str(v) for v in row] for row in rows])))
def F(path,caption,width=14.7):B.append(('fig',(str(path),caption,width)))
def PAGE():B.append(('page',None))

H('BAB I  PENDAHULUAN')
H('1.1 Latar Belakang',2)
P('Tugas 1 mengumpulkan dokumen keamanan siber melalui crawling, sedangkan Tugas 2 mengembangkan korpus yang sama menjadi sistem pencarian leksikal menggunakan TF-IDF, Vector Space Model, cosine similarity, dan Okapi BM25. Meskipun kuat untuk pencocokan istilah secara eksplisit, metode klasik tidak selalu memperoleh dokumen yang menggunakan sinonim atau parafrasa. Tugas 3 mengembangkan pendekatan berbasis representasi vektor yang dihitung oleh model Transformer, sehingga kedekatan query dan dokumen dapat dibandingkan menggunakan cosine similarity. Pendekatan ini tidak berarti model memahami makna layaknya manusia, melainkan mempelajari pola statistik dalam representasi vektor.')
H('1.2 Rumusan Masalah',2)
P('Penelitian berfokus pada tiga pertanyaan: (1) bagaimana membangun embedding untuk 148 artikel dan query menggunakan model Sentence Transformers yang sama; (2) bagaimana ranking Semantic Search dibandingkan BM25/TF-IDF dari Tugas 2 pada query dan label relevansi yang identik; dan (3) apakah penggabungan BM25 dan Semantic Search dengan Reciprocal Rank Fusion (RRF) dapat menghasilkan peringkat yang lebih baik pada evaluasi yang sama.')
H('1.3 Tujuan dan Ruang Lingkup',2)
P('Tujuannya adalah menghasilkan sistem pencarian semantik Top-5 lengkap dengan skor, judul, URL, cuplikan teks, prototipe antarmuka, dan evaluasi minimal dua metrik. Ruang lingkup dibatasi pada 148 artikel Wikipedia Bahasa Indonesia hasil Tugas 1, 15 query evaluasi yang diwarisi dari Tugas 2, penggunaan model Transformer siap pakai tanpa fine-tuning, dan pengayaan Hybrid Search RRF. Pencarian RAG/generatif tidak dipilih karena ketentuan hanya mewajibkan salah satu pengayaan.')

PAGE();H('BAB II  DATASET DAN PERSIAPAN DATA')
H('2.1 Asal dan Konsistensi Dataset',2)
P('Sumber data adalah korpus Tugas 1 yang juga digunakan pada Tugas 2, dengan topik keamanan siber dan sumber Wikipedia Bahasa Indonesia. File data/dataset_crawling_ir.csv dipertahankan tanpa crawling ulang. Lima kolom utama berikut wajib tersedia:')
T(['Kolom','Deskripsi'], [('doc_id','ID unik artikel (D1–D148)'),('title','Judul artikel'),('url','Alamat sumber Wikipedia Bahasa Indonesia'),('content','Isi teks artikel'),('crawl_date','Tanggal pengambilan artikel')])
P(f'Audit dataset menunjukkan {len(raw)} baris, {raw.doc_id.nunique()} ID dokumen unik, {raw.url.nunique()} URL unik dan {len(queries)} query evaluasi. Kode memvalidasi kolom wajib, membuang baris tanpa identitas/isi yang diperlukan, dan melakukan deduplikasi berdasarkan ID, URL, serta hash teks. Baseline BM25 tetap memakai file hasil preprocessing dan inverted index yang sama seperti Tugas 2.')
H('2.2 Persiapan Teks untuk Embedding',2)
P('Berbeda dari BM25 yang menggunakan stopword removal dan stemming, teks Semantic Search mempertahankan urutan kata asli. Setiap dokumen disegmentasi menjadi potongan 70 kata dengan overlap 14 kata. Jika sebuah dokumen menghasilkan lebih dari 12 potongan, 12 posisi dipilih merata dari awal hingga akhir, bukan hanya bagian awal. Judul dokumen disertakan pada tiap potongan. Setiap potongan dihitung embedding-nya, kemudian rata-rata vektor potongan yang sudah ternormalisasi dijadikan satu embedding dokumen. Representasi dokumen lalu dinormalisasi kembali.')
H('2.3 Query dan Ground Truth',2)
P('Seluruh 15 query dan ground truth berasal dari Tugas 2 dan tidak dibuat berdasarkan ranking Semantic Search yang dievaluasi. Kriteria relevansi pada evaluation/queries.csv menggunakan keterkaitan topik/judul dokumen. Daftar ID relevan diuji agar seluruhnya terdapat pada korpus:')
T(['ID','Query','Dokumen relevan'],[(r.query_id,r.query,r.ground_truth_doc_ids) for r in queries.itertuples()])
P('Batasan relevansi: label disusun berdasarkan topik/judul, bukan anotasi multi-penilai. Dokumen relevan yang belum masuk label dapat menurunkan nilai precision secara semu. Seluruh model tetap memakai ground truth ini untuk menjaga fairness.')

PAGE();H('BAB III  METODE DAN RANCANGAN SISTEM')
H('3.1 Arsitektur dan Alur',2)
P('Alur sistem: Dataset Tugas 1 → validasi/deduplikasi → jalur klasik BM25/TF-IDF dan jalur dense embedding → query processing → cosine similarity → ranking Top-5 → evaluasi bersama → pengayaan Hybrid RRF → tampilan pengguna. Tidak digunakan data pelatihan tambahan atau pengubahan ground truth.')
F(ROOT/'assets'/'alur_tugas3.png','Gambar 3.1. Alur rancangan sistem Tugas 3.')
H('3.2 Model Embedding',2)
P('Model yang dipilih adalah sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 dari Hugging Face. Alasan: mendukung bahasa multilingual termasuk Bahasa Indonesia, relatif ringan, dan menghasilkan embedding dense 384 dimensi. Model berarsitektur Transformer dengan max sequence length 128 token serta mean pooling. Nama dan versi pustaka saat eksekusi direkam secara otomatis dalam cache/manifest.json. Inference dilakukan dengan SentenceTransformer.encode, normalize_embeddings=True dan batch size default 32. Tidak ada pelatihan ulang.')
H('3.3 Cosine Similarity dan Pemeringkatan',2)
P('Semua embedding dinormalisasi ke panjang satu. Kemiripan query dan dokumen dihitung sebagai cos(q,d) = (q·d)/(||q||||d||), atau perkalian titik setelah normalisasi. Skor diurutkan menurun; lima dokumen teratas ditampilkan bersama doc_id, judul, skor, URL, dan potongan konten paling dekat dengan query. Semantic Search membandingkan query dengan seluruh dokumen, berbeda dari BM25 yang mengambil kandidat lewat inverted index.')
H('3.4 Pembanding Klasik dari Tugas 2',2)
P('BM25 memakai implementasi asli Tugas 2, dengan k1=1,2, b=0,75 serta formula probabilistic IDF. TF-IDF menggunakan vector space model berbasis bobot term dan cosine similarity. Kedua metode membaca preprocessed dataset dan inverted index dari Tugas 2. Skor BM25 tidak dapat dibandingkan secara langsung dengan nilai cosine karena skalanya berbeda; perbandingan dilakukan berdasarkan ranking dan metrik evaluasi.')
H('3.5 Pengayaan Hybrid Search dengan RRF',2)
P('Pengayaan yang dipilih adalah Hybrid Search sesuai opsi 1 pada instruksi. Formula RRF(d) = Σ 1/(60 + rank_m(d)), dengan m mencakup daftar ranking BM25 dan Semantic Search. Dokumen yang tidak muncul pada salah satu daftar tidak mendapat kontribusi dari metode tersebut. RRF tidak menyatukan skor mentah, melainkan posisi ranking, sehingga kompatibel ketika kedua metode menggunakan skala skor berlainan.')
H('3.6 Metrik Evaluasi',2)
P('Evaluasi menggunakan K=5 yang sama untuk semua metode dan 15 query yang sama. Precision@5 = hits/5; Recall@5 = hits/|Rel|; MRR@5 = rata-rata kebalikan peringkat dokumen relevan pertama (nol jika tidak ditemukan pada Top-5). AP@5 = jumlah precision pada posisi hit dibagi min(5,|Rel|); MAP@5 adalah rata-rata AP@5 antarkueri. Selain dua metrik minimum, keempat metrik dihitung dan disimpan per query.')

PAGE();H('BAB IV  IMPLEMENTASI DAN HASIL EKSPERIMEN')
H('4.1 Konfigurasi Eksperimen',2)
T(['Komponen','Konfigurasi'], [('Dokumen','148 artikel keamanan siber'),('Query uji','15; sama dengan Tugas 2'),('Nilai K','5 untuk semua model'),('Model','paraphrase-multilingual-MiniLM-L12-v2'),('Embeddings','384 dimensi; mean chunk embedding; L2 normalisasi'),('Segmen teks','70 kata, overlap 14, maksimum 12 chunk/dokumen'),('BM25','k1=1,2; b=0,75'),('Hybrid','RRF k=60'),('Library','Sentence Transformers (versi aktual terekam di manifest)')])
P('Keseluruhan kode terstruktur pada src/. Notebook dapat menjalankan instalasi, audit dataset, pengindeksan embedding, cosine similarity, evaluasi, perbandingan ranking, dan pembuatan laporan terotomasi. Berkas output disimpan pada results/ dan cache/.')
H('4.2 Hasil Evaluasi Top-5',2)
T(['Metode','Precision@5','Recall@5','MRR@5','MAP@5'],[(name,num(code,'Precision@5'),num(code,'Recall@5'),num(code,'MRR@5'),num(code,'MAP@5')) for code,name in [('bm25','BM25'),('tfidf','TF-IDF + Cosine'),('semantic','Semantic Search'),('hybrid','Hybrid RRF')]])
F(ROOT/'assets'/'hasil_baseline_at5.png','Gambar 4.1. Evaluasi BM25 dan TF-IDF yang telah diuji pada 15 query.')
if full:
    scores=[(name,float(summary[summary.method==code].iloc[0]['MAP@5'])) for code,name in [('bm25','BM25'),('semantic','Semantic Search'),('hybrid','Hybrid RRF')]]
    high=max(scores,key=lambda x:x[1])
    P(f'Pada 15 query, metode dengan MAP@5 tertinggi dalam perbandingan BM25, Semantic Search, dan Hybrid Search adalah {high[0]} dengan nilai {high[1]:.4f}. Keunggulan tersebut hanya berlaku pada koleksi, query, dan label relevansi yang digunakan pada eksperimen ini.')
else:
    P('STATUS EKSPERIMEN: Nilai BM25 dan TF-IDF di atas telah dihitung dari data nyata. Nilai Semantic Search dan Hybrid RRF belum dapat dipastikan karena unduhan model Transformer tidak tersedia dalam lingkungan penyusunan dokumen. Angka pada dua baris tersebut sengaja tidak diisi agar tidak menciptakan hasil eksperimen fiktif. Jalankan notebook di Google Colab (dengan internet), lalu sel `generate_report.py` mengganti tabel ini dengan hasil asli secara otomatis.')
H('4.3 Contoh Hasil Pencarian Top-5',2)
for qid in ['Q02','Q07']:
    q=queries[queries.query_id==qid].iloc[0]
    z=rankings[(rankings.query_id==qid)&(rankings.method=='bm25')].sort_values('rank').head(5)
    P(f'Query {qid}: “{q["query"]}”. Label relevan: {q["ground_truth_doc_ids"]}. Berikut hasil nyata BM25 yang dihitung ulang dari Tugas 2:')
    T(['Peringkat','ID','Judul','Skor BM25'],[(str(row['rank']),row['doc_id'],row['title'][:65],f"{row['score']:.4f}") for _,row in z.iterrows()])
H('4.4 Perbandingan Dua Query yang Berbeda Ranking',2)
if full and differences is not None and len(differences):
    selected=differences.sort_values('different_docs',ascending=False).head(2)
    for row in selected.itertuples():
        P(f'Query {row.query_id}: “{row.query}”. BM25 Top-5 = {row.bm25_topk}. Semantic Top-5 = {row.semantic_topk}. Hybrid Top-5 = {row.hybrid_topk}. Terdapat {row.different_docs} dokumen dalam selisih simetris antara dua set Top-5, dengan {row.common_docs} dokumen bersama. Perbedaan dapat terjadi karena BM25 menghitung kecocokan istilah langsung, sedangkan Transformer memetakan konteks potongan dokumen ke embedding. Perbedaan spesifik perlu ditafsirkan berdasarkan isi artikel yang muncul.')
else:
    P('Perbandingan ranking BM25 dan Semantic Search untuk minimal dua query akan dihasilkan secara otomatis sebagai results/ranking_comparison_at5.csv sesudah embedding Transformer selesai dihitung. Contoh query analisis: Q02 “serangan kegagalan layanan” (konsep serangan DoS) dan Q07 “injeksi SQL” (istilah khusus). Prediksi tentang perbedaan ranking tidak diperlakukan sebagai hasil penelitian sebelum model dijalankan.')
H('4.5 Prototipe Sistem Pencarian',2)
P('Prototipe dibuat memakai Streamlit: input query, pilihan BM25, TF-IDF, Semantic dan Hybrid; jumlah Top-5/Top-10/Top-15; hasil berisi judul, tautan, ID, skor dan cuplikan. Model dan embedding cache dimuat satu kali menggunakan st.cache_resource. Jika model belum tersedia, aplikasi menampilkan pesan langkah instalasi tanpa mengarang hasil.')
F(ROOT/'assets'/'rancangan_antarmuka.png','Gambar 4.2. Rancangan antarmuka untuk panduan; bukan screenshot hasil eksekusi Semantic Search.')

PAGE();H('BAB V  PEMBAHASAN')
H('5.1 Interpretasi Hasil',2)
P('Pada perbandingan klasik yang benar-benar telah dijalankan, Precision@5 BM25 sebesar '+num('bm25','Precision@5')+' dan TF-IDF sebesar '+num('tfidf','Precision@5')+'. Rata-rata Recall@5 untuk BM25 sebesar '+num('bm25','Recall@5')+'. MRR@5 memberikan gambaran posisi hit pertama, sedangkan MAP@5 memberi bobot pada semua hit sesuai urutan ranking. Nilai MRR tinggi dapat terjadi ketika sebagian besar query menempatkan satu dokumen relevan pada peringkat awal walaupun hasil berikutnya tidak seluruhnya relevan.')
if full:
    P('Hasil Semantic Search dan Hybrid RRF telah dihitung menggunakan embeddings model yang sama untuk query dan dokumen. Skala cosine, BM25, dan RRF tidak dibandingkan secara nominal. Analisis signifikansi statistik tidak dilakukan karena tugas tidak mewajibkannya dan jumlah query hanya 15.')
else:
    P('Kinerja Semantic Search dan Hybrid Search belum boleh disimpulkan dari nama algoritmanya. Model multilingual dapat mendekatkan kalimat semakna, tetapi embedding dokumen yang dirata-ratakan dapat juga kehilangan detail istilah khusus (misalnya CVE) yang biasanya unggul pada BM25. Proses final pada Colab akan menentukan apakah hybrid mampu menyeimbangkan kedua karakteristik tersebut.')
H('5.2 Kelebihan dan Keterbatasan',2)
P('Kelebihan: korpus dan label relevansi identik dengan Tugas 2, model multilingual berparameter siap pakai, pipeline embedding eksplisit dan tercatat, skor diperoleh dari komputasi sebenarnya, serta pembanding klasik dan Hybrid RRF tersedia. Keterbatasan: hanya 148 artikel dari Wikipedia Bahasa Indonesia; label relevansi belum dianotasi independen; model umum tidak disesuaikan dengan terminologi keamanan siber; maksimum 12 chunk/dokumen merupakan sampling yang dapat melewatkan detail; mean pooling chunk berpotensi mengaburkan informasi spesifik; dan eksekusi penuh memerlukan unduhan model pada sesi awal.')
H('5.3 Ancaman Validitas dan Pengembangan',2)
P('Potensi bias muncul dari kriteria relevance yang dibuat berdasar judul/topik, bukan pooling multi-penilai. Perbandingan adil karena semua metode memakai korpus, query, ground truth dan K yang sama, tetapi hasil tidak bisa digeneralisasikan ke koleksi lain. Pengembangan yang disarankan: menambah query parafrasa, validasi label oleh dua penilai, tuning chunking, menguji model multilingual lain, menerapkan semantic reranking, serta mengukur waktu pencarian dan jejak memori.')

PAGE();H('BAB VI  KESIMPULAN DAN SARAN')
P('Tugas 3 dikembangkan sebagai kelanjutan Tugas 1 dan 2 dengan 148 artikel keamanan siber, 15 query dan ground truth sama. Arsitektur mencakup pemrosesan dokumen, embedding Sentence Transformers multilingual, cosine similarity, Top-5, baseline klasik BM25/TF-IDF, Hybrid RRF, evaluasi Precision/Recall/MRR/MAP, serta antarmuka pencarian Streamlit.')
if full:
    vals={m: num(m,'MAP@5') for m in ['bm25','semantic','hybrid']}
    P(f'Dari eksperimen yang telah dijalankan, MAP@5 BM25 = {vals["bm25"]}, Semantic Search = {vals["semantic"]}, dan Hybrid RRF = {vals["hybrid"]}. Kesimpulan metodologis dibatasi pada dataset dan 15 query tersebut. Hasil terperinci per query serta ranking disimpan sebagai CSV yang dapat diaudit.')
else:
    P('Bagian semantic dan hybrid memerlukan eksekusi model Transformer sebelum kesimpulan perbandingan performa dibuat. Versi laporan ini merupakan dokumen kerja yang akan diperbarui otomatis setelah notebook dijalankan. Tidak disajikan skor Semantic/Hybrid yang belum diverifikasi.')
P('Saran pelaksanaan: jalankan seluruh notebook di Google Colab, pastikan hasil evaluasi lengkap dan 11 uji kode lulus, ambil screenshot antarmuka Streamlit yang berjalan, lalu rekam demonstrasi nyata 5–7 menit. Jangan mengklaim hasil model sebelum proses inference dan evaluasinya selesai.')

H('DAFTAR PUSTAKA')
for item in [
 '[1] Nur Hayatin. Bagian IV: Semantic / Neural Retrieval. Materi Temu Kembali Informasi, Program Studi Informatika, UMM, 2026–2027.',
 '[2] Dokumen Tugas 3 — Modern Information Retrieval: Semantic Search dan Pengembangan Sistem Pencarian. Mata Kuliah Temu Kembali Informasi, UMM.',
 '[3] Dataset Tugas 1: Artikel Keamanan Siber Wikipedia Bahasa Indonesia (diambil 14 Oktober 2026), 148 dokumen.',
 '[4] Proyek Tugas 2: TF-IDF/VSM, Cosine Similarity, dan Okapi BM25 pada 148 dokumen keamanan siber.',
 '[5] Sentence Transformers. Semantic Search. https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html',
 '[6] Hugging Face. sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2. https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2',
 '[7] Cormack, G., Clarke, C., & Buettcher, S. (2009). Reciprocal Rank Fusion Outperforms Condorcet and Individual Rank Learning Methods. SIGIR.',
 '[8] Robertson, S., & Zaragoza, H. (2009). The Probabilistic Relevance Framework: BM25 and Beyond. Foundations and Trends in Information Retrieval.',
 '[9] Reimers, N., & Gurevych, I. (2019). Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks. EMNLP.',
]:P(item)
H('LAMPIRAN — STRUKTUR DAN REPRODUKSI')
P('Susunan proyek: data/ berisi dataset asli dan olahan, src/ berisi preprocessing dan retrieval, evaluation/queries.csv menyimpan 15 query dan ground truth, cache/ menyimpan embedding asli setelah inference, results/ berisi tabel evaluasi, notebooks/ berisi notebook Colab, tests/ memuat uji otomatis, assets/ untuk gambar dan logo.')
P('Perintah PC yang terkoneksi internet: pip install -r requirements.txt; python build_embeddings.py; python run_experiments.py --k 5; python generate_report.py; streamlit run app.py. Kode dan antarmuka tidak membutuhkan kunci API berbayar. Model diunduh dari Hugging Face saat penggunaan pertama.')
P('Pemeriksaan keluaran: hasil lengkap harus memuat empat metode pada results/summary_at5.csv, dua contoh query pada results/ranking_comparison_at5.csv, cache/doc_embeddings.npz dengan 148 vektor dokumen, dan screenshot aplikasi nyata untuk dokumentasi pengumpulan.')

# Word styling
word=Document();sec=word.sections[0];sec.top_margin=Cm(2.6);sec.bottom_margin=Cm(2.5);sec.left_margin=Cm(3.0);sec.right_margin=Cm(2.7)
styles=word.styles;norm=styles['Normal'];norm.font.name='Times New Roman';norm.font.size=Pt(12);norm.font.color.rgb=RGBColor(0,0,0)
norm.paragraph_format.line_spacing=1.5;norm.paragraph_format.space_after=Pt(4)
for style_name,size in [('Title',16),('Heading 1',13),('Heading 2',12)]:
 st=styles[style_name];st.font.name='Times New Roman';st.font.size=Pt(size);st.font.bold=True;st.font.color.rgb=RGBColor(0,0,0);st.paragraph_format.space_before=Pt(10);st.paragraph_format.space_after=Pt(6)

def wc(text,size=12,bold=False,after=10):
 pp=word.add_paragraph();pp.alignment=WD_ALIGN_PARAGRAPH.CENTER;pp.paragraph_format.space_after=Pt(after)
 r=pp.add_run(text);r.font.name='Times New Roman';r.font.size=Pt(size);r.bold=bold;return pp
for val,sz,bo,after in [('LAPORAN',18,True,17),('TUGAS 3',16,True,16),('MODERN INFORMATION RETRIEVAL:',14,True,3),('SEMANTIC SEARCH DAN PENGEMBANGAN SISTEM PENCARIAN',13,True,24),('Mata Kuliah: Temu Kembali Informasi',12,True,9),('Lanjutan Tugas 1 (Crawling Data) dan Tugas 2 (Classical Retrieval)',11,False,18)]:wc(val,sz,bo,after)
logo=ROOT/'assets/logo_umm_bersih.png'
if logo.exists():
 p=word.add_paragraph();p.alignment=1;p.add_run().add_picture(str(logo),width=Cm(4.7));p.paragraph_format.space_after=Pt(20)
wc('Disusun oleh:',12,False,10)
for s in ['Tsabita Arni Safitri Azzila (202310370311155)','Asa Saila Rahma (202310370311201)']:wc(s,12,True,6)
# intentional no extra blank paragraph on cover
for val in ['PROGRAM STUDI INFORMATIKA','FAKULTAS TEKNIK','UNIVERSITAS MUHAMMADIYAH MALANG','2026']:
 wc(val,12,True,4)
word.add_page_break()

def add_word_table(headers,rows):
 table=word.add_table(rows=1,cols=len(headers));table.style='Table Grid';table.alignment=WD_TABLE_ALIGNMENT.CENTER
 for col,head in enumerate(headers):table.rows[0].cells[col].text=str(head)
 for vals in rows:
  cells=table.add_row().cells
  for j,v in enumerate(vals):cells[j].text=str(v)
 for row in table.rows:
  for c in row.cells:
   c.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
   for p in c.paragraphs:
    p.paragraph_format.space_after=Pt(1);p.paragraph_format.line_spacing=1.0
    for rr in p.runs:rr.font.name='Times New Roman';rr.font.size=Pt(9);rr.font.color.rgb=RGBColor(0,0,0)
 for c in table.rows[0].cells:
  for p in c.paragraphs:
   for rr in p.runs:rr.bold=True
 word.add_paragraph()
for kind,content in B:
 if kind=='p':
  p=word.add_paragraph(content);p.alignment=WD_ALIGN_PARAGRAPH.JUSTIFY;p.paragraph_format.first_line_indent=Cm(.9)
 elif kind=='h1':
  p=word.add_paragraph(content,style='Heading 1');p.alignment=WD_ALIGN_PARAGRAPH.CENTER
 elif kind=='h2':word.add_paragraph(content,style='Heading 2')
 elif kind=='table':add_word_table(*content)
 elif kind=='fig':
  path,caption,w=content
  if Path(path).exists():
   p=word.add_paragraph();p.alignment=1;p.add_run().add_picture(path,width=Cm(min(w,15.2)))
  wc(caption,10,False,8)
 elif kind=='page':word.add_page_break()
# Footer page
f=sec.footer.paragraphs[0];f.alignment=1
run=f.add_run();run.font.name='Times New Roman';run.font.size=Pt(10)
b=OxmlElement('w:fldChar');b.set(qn('w:fldCharType'),'begin');run._r.append(b)
r2=f.add_run();t=OxmlElement('w:instrText');t.set(qn('xml:space'),'preserve');t.text=' PAGE ';r2._r.append(t)
r3=f.add_run();b=OxmlElement('w:fldChar');b.set(qn('w:fldCharType'),'end');r3._r.append(b)
word.save(OUTDOC)
# ReportLab PDF composed from same content, use installed serif font
regular='/usr/share/fonts/truetype/liberation2/LiberationSerif-Regular.ttf'
bold='/usr/share/fonts/truetype/liberation2/LiberationSerif-Bold.ttf'
if not Path(regular).exists():regular='/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf';bold='/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf'
pdfmetrics.registerFont(TTFont('ReportSerif',regular));pdfmetrics.registerFont(TTFont('ReportSerifBold',bold));pdfmetrics.registerFontFamily('ReportSerif',normal='ReportSerif',bold='ReportSerifBold')
style_base=ParagraphStyle('body',fontName='ReportSerif',fontSize=12,leading=18,spaceAfter=7,alignment=TA_JUSTIFY,textColor=colors.black,firstLineIndent=18)
style_h1=ParagraphStyle('h1',fontName='ReportSerifBold',fontSize=13,leading=17,spaceBefore=10,spaceAfter=12,alignment=TA_CENTER)
style_h2=ParagraphStyle('h2',fontName='ReportSerifBold',fontSize=12,leading=17,spaceBefore=10,spaceAfter=5,alignment=TA_LEFT)
style_table=ParagraphStyle('table',fontName='ReportSerif',fontSize=9.25,leading=11,spaceAfter=0)
style_caption=ParagraphStyle('cap',fontName='ReportSerif',fontSize=10,leading=13,alignment=TA_CENTER,spaceAfter=10)
style_center=ParagraphStyle('center',fontName='ReportSerif',fontSize=12,leading=18,alignment=TA_CENTER)
style_bold=ParagraphStyle('bold',parent=style_center,fontName='ReportSerifBold')
flow=[]
for line,fs,sp in [('LAPORAN',21,22),('TUGAS 3',18,25),('MODERN INFORMATION RETRIEVAL',14,12),('SEMANTIC SEARCH DAN PENGEMBANGAN SISTEM PENCARIAN',14,30),('Mata Kuliah: Temu Kembali Informasi',12,14),('Lanjutan Tugas 1 dan Tugas 2',11,24)]:
 sty=ParagraphStyle('c'+str(len(flow)),parent=style_bold,fontSize=fs,leading=fs+4,spaceAfter=sp)
 flow.append(Paragraph(escape(line),sty))
if logo.exists():
 img=Image(str(logo),width=175,height=173,hAlign='CENTER');flow.append(img);flow.append(Spacer(1,24))
for line in ['Disusun oleh:','Tsabita Arni Safitri Azzila (202310370311155)','Asa Saila Rahma (202310370311201)']:
 flow.append(Paragraph(escape(line),style_bold));flow.append(Spacer(1,5))
flow.append(Spacer(1,48))
for line in ['PROGRAM STUDI INFORMATIKA','FAKULTAS TEKNIK','UNIVERSITAS MUHAMMADIYAH MALANG','2026']:flow.append(Paragraph(escape(line),style_bold))
flow.append(PageBreak())
for kind,content in B:
 if kind=='p':flow.append(Paragraph(escape(content),style_base))
 elif kind=='h1':flow.append(Paragraph(escape(content),style_h1))
 elif kind=='h2':flow.append(Paragraph(escape(content),style_h2))
 elif kind=='page':flow.append(PageBreak())
 elif kind=='table':
  heads,rows=content
  # equal unless 3cols with one long query needs 2nd wider
  width=460; sizes= [width/len(heads)]*len(heads)
  if len(heads)==3: sizes=[58,235,167]
  if len(heads)==4:sizes=[65,105,200,90]
  data=[[Paragraph(escape(str(v)),style_table) for v in heads]]+[[Paragraph(escape(str(v)),style_table) for v in row] for row in rows]
  table=Table(data,colWidths=sizes,repeatRows=1,hAlign='CENTER')
  table.setStyle(TableStyle([('GRID',(0,0),(-1,-1),.4,colors.HexColor('#9aa7b6')),('BACKGROUND',(0,0),(-1,0),colors.HexColor('#eef1f4')),('FONTNAME',(0,0),(-1,0),'ReportSerifBold'),('VALIGN',(0,0),(-1,-1),'TOP'),('BOTTOMPADDING',(0,0),(-1,-1),4),('TOPPADDING',(0,0),(-1,-1),4)]))
  flow.append(table);flow.append(Spacer(1,9))
 elif kind=='fig':
  path,caption,w=content
  if Path(path).exists():
   from PIL import Image as PILImage
   pic=PILImage.open(path);width=min(w*28.35,455);height=width*pic.height/pic.width
   flow.append(Image(path,width,height,hAlign='CENTER'))
  flow.append(Paragraph(escape(caption),style_caption))

def onpage(canvas,doc):
    canvas.saveState();canvas.setFont('ReportSerif',9);canvas.setFillColor(colors.HexColor('#565e6b'))
    canvas.drawCentredString(A4[0]/2,32,str(doc.page));canvas.restoreState()
pdf=SimpleDocTemplate(str(OUTPDF),pagesize=A4,leftMargin=76,rightMargin=66,topMargin=62,bottomMargin=58,title='Laporan Tugas 3 Modern IR',author='Kelompok Tugas 3 TKI')
pdf.build(flow,onFirstPage=onpage,onLaterPages=onpage)
print('LAPORAN DIPERBARUI:',OUTDOC,OUTPDF, 'status:', 'FULL_ACTUAL' if full else 'BASELINE_ONLY_SEMANTIC_PENDING')
