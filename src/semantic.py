"""Semantic Search dengan Sentence Transformers sungguhan, bukan embedding kata acak.

Setiap artikel diwakili satu vektor dokumen: rata-rata L2-normalized
embedding dari sejumlah chunk tekstual, lalu normalisasi L2 ulang.
Query di-encode dengan model yang sama, cosine = hasil dot product dua unit vector.
"""
from __future__ import annotations
import hashlib
import importlib.metadata
import json
import re
from pathlib import Path
import numpy as np
import pandas as pd

MODEL_ID = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
CHUNK_WORDS = 70
CHUNK_OVERLAP = 14
MAX_CHUNKS = 12

def corpus_hash(df: pd.DataFrame) -> str:
    h=hashlib.sha256()
    for r in df.itertuples(index=False):
        for field in ('doc_id','title','content'):
            h.update(str(getattr(r,field)).encode('utf-8'))
            h.update(b'\0')
    return h.hexdigest()

def make_chunks(title: str, content: str, max_chunks: int=MAX_CHUNKS) -> list[str]:
    """Seluruh isi artikel dicakup secara sampling merata jika panjang > batas."""
    words=re.findall(r'\S+', re.sub(r'\s+', ' ', str(content)).strip())
    if not words: return [str(title)]
    step=CHUNK_WORDS-CHUNK_OVERLAP
    starts=list(range(0,len(words),step))
    if len(starts)>max_chunks:
        picks=np.linspace(0,len(starts)-1,max_chunks).round().astype(int)
        starts=[starts[i] for i in sorted(set(picks.tolist()))]
    return [f"Judul: {title}. Isi: {' '.join(words[i:i+CHUNK_WORDS])}" for i in starts]

def l2(v:np.ndarray)->np.ndarray:
    norm=np.linalg.norm(v,axis=-1,keepdims=True)
    return v/np.maximum(norm,1e-12)

class SemanticIndex:
    def __init__(self, df:pd.DataFrame, cache_dir:Path, model_id:str=MODEL_ID):
        self.df=df.reset_index(drop=True).copy()
        self.cache=Path(cache_dir); self.model_id=model_id;self.model=None
        self.ids=self.df['doc_id'].astype(str).tolist()
        self.embeddings=None;self.chunk_embs=None;self.chunk_doc=[];self.chunks=[];self.meta=None
        self._last_query=None;self._last_query_vec=None

    def load_model(self):
        if self.model is None:
            try:
                from sentence_transformers import SentenceTransformer
            except ImportError as exc:
                raise RuntimeError('sentence-transformers belum terinstal. Jalankan pip install -r requirements.txt') from exc
            try:
                self.model=SentenceTransformer(self.model_id)
            except Exception as exc:
                raise RuntimeError('Model Transformer tidak dapat diunduh/dimuat. Sambungkan internet untuk unduhan pertama, atau buka di Google Colab. Detail: '+str(exc)) from exc
        return self.model

    def build(self, force:bool=False, batch_size:int=32, show_progress:bool=True):
        self.cache.mkdir(parents=True,exist_ok=True)
        path=self.cache/'doc_embeddings.npz'; meta_path=self.cache/'manifest.json'
        h=corpus_hash(self.df)
        if not force and path.exists() and meta_path.exists():
            m=json.loads(meta_path.read_text('utf-8'))
            valid=m.get('model_id')==self.model_id and m.get('corpus_sha256')==h and m.get('chunk_words')==CHUNK_WORDS and m.get('max_chunks')==MAX_CHUNKS and m.get('n_documents')==len(self.df)
            if valid:
                z=np.load(path,allow_pickle=False)
                self.embeddings=z['documents'].astype('float32');self.chunk_embs=z['chunks'].astype('float32')
                self.chunk_doc=z['chunk_doc'].astype(int).tolist();self.chunks=m['chunk_texts'];self.meta=m
                if self.embeddings.shape[0]==len(self.df) and len(self.chunk_doc)==len(self.chunks)==len(self.chunk_embs):
                    return self
        all_chunks=[];chunk_doc=[]
        for j,r in self.df.iterrows():
            for t in make_chunks(str(r.title),str(r.content)):
                chunk_doc.append(j);all_chunks.append(t)
        model=self.load_model()
        embs=model.encode(all_chunks,batch_size=batch_size,convert_to_numpy=True,normalize_embeddings=True,show_progress_bar=show_progress)
        embs=l2(np.asarray(embs,dtype=np.float32))
        doc_em=np.zeros((len(self.df),embs.shape[1]),dtype=np.float32)
        for j,e in zip(chunk_doc,embs):doc_em[j]+=e
        doc_em=l2(doc_em)
        self.embeddings=doc_em;self.chunk_embs=embs;self.chunk_doc=chunk_doc;self.chunks=all_chunks
        try:ver=importlib.metadata.version('sentence-transformers')
        except Exception:ver='unavailable'
        self.meta=dict(model_id=self.model_id,model_library='sentence-transformers',library_version=ver,corpus_sha256=h,
                       n_documents=len(self.df),dim=int(doc_em.shape[1]),n_chunks=len(all_chunks),
                       chunk_words=CHUNK_WORDS,chunk_overlap=CHUNK_OVERLAP,max_chunks=MAX_CHUNKS,chunk_texts=all_chunks,
                       strategy='L2-normalized mean of normalized chunk embeddings; no model fine-tuning',cosine='dot product on L2-normalized embeddings')
        np.savez_compressed(path,documents=doc_em,chunks=embs,chunk_doc=np.asarray(chunk_doc,dtype=np.int16))
        meta_path.write_text(json.dumps(self.meta,ensure_ascii=False,indent=2),'utf-8')
        return self

    def _encode_query_cached(self, query: str) -> np.ndarray:
        if self._last_query == query and self._last_query_vec is not None:
            return self._last_query_vec
        emb=self.load_model().encode([query],convert_to_numpy=True,normalize_embeddings=True)[0]
        self._last_query=query
        self._last_query_vec=l2(np.asarray(emb,dtype=np.float32))
        return self._last_query_vec

    def search_scores(self, query:str) -> dict[str,float]:
        if self.embeddings is None:raise RuntimeError('Jalankan build() dulu')
        if not query.strip():return {}
        q=self._encode_query_cached(query)
        scores=self.embeddings@q
        return {did:float(s) for did,s in zip(self.ids,scores)}

    def best_chunk(self,query:str, doc_id:str) -> str:
        if not self.chunks:return ''
        idx=self.ids.index(doc_id)
        q=self._encode_query_cached(query)
        indexes=[j for j,k in enumerate(self.chunk_doc) if k==idx]
        if not indexes:return ''
        j=max(indexes,key=lambda i:float(self.chunk_embs[i]@q))
        return self.chunks[j].replace('Judul: ','').replace('. Isi: ', ' — ',1)[:420]
