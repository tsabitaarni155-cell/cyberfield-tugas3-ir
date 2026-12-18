"""Eksperimen adil: BM25, TF-IDF, Semantic, Hybrid, qrels sama (15 query)."""
from __future__ import annotations
import argparse,json
from pathlib import Path
import numpy as np
import pandas as pd
from src.modern_engine import ModernSearchEngine
from src.metrics import evaluate_ranking

ROOT=Path(__file__).resolve().parent
METHODS=('bm25','tfidf','semantic','hybrid')

def run(k:int=5,include_semantic:bool=True):
    qrels=pd.read_csv(ROOT/'evaluation'/'queries.csv',keep_default_na=False)
    engine=ModernSearchEngine()
    methods=METHODS if include_semantic else ('bm25','tfidf')
    if include_semantic:engine.prepare_semantic()
    metrics=[];rankings=[];result_sets={}
    for q in qrels.itertuples():
        gt=set(str(q.ground_truth_doc_ids).split(';'))
        for method in methods:
            res=engine.search(q.query,method,k)
            scores=evaluate_ranking([r['doc_id'] for r in res],gt,k)
            metrics.append(dict(query_id=q.query_id,query=q.query,method=method,k=k,relevant_total=len(gt),**scores))
            result_sets[(q.query_id,method)]=[r['doc_id'] for r in res]
            for r in res:
                rankings.append(dict(query_id=q.query_id,query=q.query,method=method,rank=r['rank'],doc_id=r['doc_id'],
                                title=r['title'],score=r['score'],relevant=int(r['doc_id'] in gt),url=r['url']))
    dst=ROOT/'results';dst.mkdir(parents=True,exist_ok=True)
    df=pd.DataFrame(metrics);ranking_df=pd.DataFrame(rankings)
    df.to_csv(dst/f'metrics_at{k}.csv',index=False);ranking_df.to_csv(dst/f'rankings_at{k}.csv',index=False)
    keys=['precision_at_k','recall_at_k','mrr_at_k','ap_at_k']
    summary=df.groupby('method')[keys].mean().reset_index().rename(columns={'ap_at_k':f'MAP@{k}','mrr_at_k':f'MRR@{k}',
                                                       'precision_at_k':f'Precision@{k}','recall_at_k':f'Recall@{k}'})
    summary.to_csv(dst/f'summary_at{k}.csv',index=False)
    pairs=[]
    if include_semantic:
        for q in qrels.itertuples():
            a=result_sets[(q.query_id,'bm25')];b=result_sets[(q.query_id,'semantic')];c=result_sets[(q.query_id,'hybrid')]
            pairs.append(dict(query_id=q.query_id,query=q.query,bm25_top1=a[0] if a else '',semantic_top1=b[0] if b else '',
              hybrid_top1=c[0] if c else '',bm25_topk=';'.join(a),semantic_topk=';'.join(b),hybrid_topk=';'.join(c),
              common_docs=len(set(a)&set(b)),different_docs=len(set(a)^set(b)),same_order=a==b))
        pd.DataFrame(pairs).sort_values(['different_docs','same_order'],ascending=[False,True]).to_csv(dst/f'ranking_comparison_at{k}.csv',index=False)
    print('\nHASIL REAL TERHITUNG dari kode dan model yang berjalan:')
    print(summary.to_string(index=False,float_format=lambda n:f'{n:.5f}'))
    return summary

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--k',type=int,default=5);p.add_argument('--baseline-only',action='store_true',help='Hanya untuk menguji BM25/TFIDF tanpa mengaku model semantic telah dijalankan')
    a=p.parse_args();run(k=a.k,include_semantic=not a.baseline_only)
