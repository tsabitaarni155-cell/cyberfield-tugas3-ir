"""Prapemrosesan teks Indonesia; deterministik dan tidak butuh data unduhan tambahan.

Metode stemming: aturan ringan yang dijelaskan di README, bukan Sastrawi.
Tidak ada stemming agresif kata asing/istilah keamanan informasi.
"""
from __future__ import annotations
from dataclasses import dataclass
import re
import unicodedata
from collections import Counter

STOPWORDS = frozenset('''
ada adalah agar akan akibat antara apabila atas atau bagi bahwa bahwa beliau berbagai berdasarkan
begitu belum benar berapa berikut berupa bisa bukan cuma dalam dan dari daripada dapat dekat demi
dengan di dia dilakukan digunakan oleh sebagai sejak serta sehingga setelah sesudah sedang
seorang setiap sudah ialah ini itu jadi juga jika kalau kami kamu karena ke kepada ketika
kini kita lagi lalu lebih maka masih masing memang memangnya merupakan mereka milik
misal namun oleh pada para paling perlu pula pun saja salah satu sama sampai sangat
sebagai sedangkan sementara seperti sejak sekitar selalu seluruh semua sendiri seseorang
sering serta siapa sudah suatu supaya tanpa telah tentang terhadap tersebut tetapi tiap
untuk walau walaupun waktu yaitu yakni yang nya sebuah sebuahnya dalamnya hal suatu
tahun bulan hari lalu berikutnya juga berikut dapat bisa melalui antara dalam untuk
'''.split())
# Pemetaan sempit untuk bentuk morfologi domain yang sering dijumpai.
DOMAIN_STEMS = {
    'keamanan':'aman', 'mengamankan':'aman', 'pengamanan':'aman', 'pengaman':'aman',
    'perlindungan':'lindung', 'melindungi':'lindung', 'dilindungi':'lindung',
    'serangan':'serang', 'menyerang':'serang', 'penyerang':'serang', 'diserang':'serang',
    'pengelabuan':'kelabui', 'pengelabui':'kelabui',
    'jaringan':'jaring', 'berjaringan':'jaring',
    'kebocoran':'bocor', 'membocorkan':'bocor',
    'pencurian':'curi', 'mencuri':'curi',
    'penyaringan':'saring', 'menyaring':'saring',
    'pemindaian':'pindai', 'memindai':'pindai',
    'perekam':'rekam', 'perekaman':'rekam', 'merekam':'rekam',
    'penipuan':'tipu', 'menipu':'tipu',
    'pencarian':'cari', 'mencari':'cari',
    'penyimpanan':'simpan', 'menyimpan':'simpan',
    'pengenalan':'kenal', 'mengenali':'kenal',
    'penggunaan':'guna', 'menggunakan':'guna',
    'pendeteksian':'deteksi', 'mendeteksi':'deteksi',
    'pembelajaran':'belajar', 'mempelajari':'belajar',
    'pengaturan':'atur', 'mengatur':'atur',
    'penerapan':'terap', 'menerapkan':'terap',
    'pembajakan':'bajak', 'membajak':'bajak',
    'pengidentifikasi':'identifikasi', 'pengidentifikasian':'identifikasi',
    'peretas':'retas', 'peretasan':'retas', 'meretas':'retas',
    'penyeraman':'seram', 'pengawasan':'awas',
}
# Unicode alphabet incl Latin accented characters and CVE IDs as a single term.
TOKEN_PATTERN = re.compile(r'cve-\d{4}-\d+|[a-z]+[a-z0-9]*|\d+', flags=re.IGNORECASE)


def normalize(text: object) -> str:
    """Case folding dan normalisasi Unicode; buang URL agar indeks tidak didominasi alamat."""
    if text is None:
        return ''
    s = unicodedata.normalize('NFKD', str(text).lower())
    s = ''.join(ch for ch in s if not unicodedata.combining(ch))
    s = re.sub(r'https?://\S+|www\.\S+', ' ', s)
    s = re.sub(r'\s+', ' ', s).strip()
    return s


def light_stem(token: str) -> str:
    """Stemming konservatif: hanya pasangan terverifikasi domain + penghilangan partikel."""
    if token in DOMAIN_STEMS:
        return DOMAIN_STEMS[token]
    if len(token) >= 7:
        for suffix in ('lah', 'kah', 'pun'):
            if token.endswith(suffix) and len(token) - len(suffix) >= 4:
                return token[:-len(suffix)]
    return token


def preprocess(text: object) -> list[str]:
    tokens = TOKEN_PATTERN.findall(normalize(text))
    return [light_stem(t) for t in tokens if len(t) > 1 and t not in STOPWORDS]


def preprocess_demo(text: str) -> dict:
    normalized = normalize(text)
    tokens = TOKEN_PATTERN.findall(normalized)
    filtered = [t for t in tokens if len(t)>1 and t not in STOPWORDS]
    return {'original': text, 'casefold_normalize': normalized,
            'tokenization': tokens, 'stopword_removed': filtered,
            'stemmed': [light_stem(t) for t in filtered]}
