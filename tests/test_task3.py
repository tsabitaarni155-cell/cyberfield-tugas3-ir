from pathlib import Path
import pandas as pd
import numpy as np
from src.semantic import make_chunks,l2,corpus_hash
from src.metrics import evaluate_ranking
from src.modern_engine import rrf_fuse,ModernSearchEngine

ROOT=Path(__file__).resolve().parents[1]
def test_dataset_identik_with_task2():
    df=pd.read_csv(ROOT/'data/dataset_crawling_ir.csv')
    assert len(df)==148 and df.doc_id.is_unique
    assert df[['doc_id','title','url','content','crawl_date']].notna().all().all()

def test_qrels_valid():
    df=pd.read_csv(ROOT/'data/dataset_crawling_ir.csv');qs=pd.read_csv(ROOT/'evaluation/queries.csv')
    docs=set(df.doc_id);assert len(qs)>=10
    for val in qs.ground_truth_doc_ids:assert set(val.split(';'))<=docs

def test_metrics_known():
    v=evaluate_ranking(['D1','D2','D3','D4','D5'],{'D2','D4','D6'},5)
    assert np.isclose(v['precision_at_k'],.4)
    assert np.isclose(v['recall_at_k'],2/3)
    assert np.isclose(v['mrr_at_k'],.5)
    assert np.isclose(v['ap_at_k'],(.5+.5)/3)

def test_rrf_known():
    s=rrf_fuse({'a':['D1','D2'],'b':['D2','D1']},k=60)
    assert np.isclose(s['D1'],s['D2'])
    assert s['D1']>0

def test_rrf_unique_no_duplicates():
    s=rrf_fuse({'a':['D1','D2'],'b':['D2','D3']},k=60)
    assert len(s)==3 and s['D2']>s['D1']

def test_chunks_cover_multiple_positions():
    txt=' '.join(str(i) for i in range(850))
    chunks=make_chunks('Uji',txt,max_chunks=10)
    assert len(chunks)==10 and '0 ' in chunks[0] and '849' in chunks[-1]

def test_l2():
    mat=np.array([[3.,4.],[0.,0.]])
    v=l2(mat);assert np.isclose(np.linalg.norm(v[0]),1) and np.all(np.isfinite(v))

def test_cache_hash_changes():
    a=pd.DataFrame([{'doc_id':'D1','title':'x','content':'a'}]);b=a.copy();b.loc[0,'content']='b'
    assert corpus_hash(a)!=corpus_hash(b)

def test_bm25_engine_real():
    e=ModernSearchEngine(ROOT)
    r=e.search('injeksi SQL','bm25',5)
    assert r[0]['doc_id']=='D32' and len(r)>=1

def test_bm25_uses_same_index():
    e=ModernSearchEngine(ROOT)
    assert len(e.df)==e.classical.index['metadata']['N']==148

def test_semantic_end_to_end_with_fake_encoder_only(tmp_path):
    """Uji integrasi tanpa berpura-pura bahwa mock adalah pretrained Transformer."""
    from src.semantic import SemanticIndex
    class FakeEncoder:
        def encode(self,texts,**kwargs):
            vecs=[]
            for txt in texts:
                s=str(txt).lower()
                vecs.append([s.count('enkripsi')+1.,s.count('phishing')+1.,s.count('jaringan')+1.])
            return np.asarray(vecs,dtype=np.float32)
    df=pd.DataFrame([
       {'doc_id':'D1','title':'Enkripsi','content':'Metode enkripsi melindungi data.'},
       {'doc_id':'D2','title':'Phishing','content':'Phishing melalui email.'},
       {'doc_id':'D3','title':'Jaringan','content':'Keamanan jaringan.'},
    ])
    ind=SemanticIndex(df,tmp_path)
    ind.model=FakeEncoder()
    ind.build(show_progress=False)
    assert ind.embeddings.shape==(3,3)
    assert ind.search_scores('enkripsi')['D1'] > ind.search_scores('enkripsi')['D2']
    assert 'Enkripsi' in ind.best_chunk('enkripsi','D1')
    ind2=SemanticIndex(df,tmp_path)
    ind2.model=FakeEncoder()
    ind2.build(show_progress=False)
    assert np.allclose(ind.embeddings,ind2.embeddings)
