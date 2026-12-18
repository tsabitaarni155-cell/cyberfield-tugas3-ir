"""Orkestrasi: Query -> preprocessing -> index -> score -> ranking -> hasil."""
from __future__ import annotations
import html
import re
from pathlib import Path
import pandas as pd
from .indexing import load_index
from .preprocessing import preprocess
from .boolean_retrieval import retrieve_candidates
from .tfidf_retrieval import TfidfRanker
from .bm25 import BM25Ranker

ROOT = Path(__file__).resolve().parents[1]


def make_snippet(content:str,query:str,max_chars:int=220) -> str:
    clean = re.sub(r'\s+', ' ', str(content)).strip()
    terms=[x.lower() for x in re.findall(r'[a-zA-Z0-9]+',query) if len(x)>2]
    low=clean.lower();positions=[low.find(t) for t in terms if low.find(t)>=0]
    start=max(0,min(positions)-55) if positions else 0
    if start>0:
        sp=clean.find(' ',start)
        if sp>=0:start=sp+1
    snippet=clean[start:start+max_chars].strip()
    return ('…' if start else '')+snippet+('…' if start+max_chars<len(clean) else '')


class SearchEngine:
    def __init__(self, data_csv: str|Path=ROOT/'data'/'dataset_preprocessed.csv',
                 index_json:str|Path=ROOT/'index'/'inverted_index.json'):
        self.df=pd.read_csv(data_csv,dtype={'doc_id':str},keep_default_na=False)
        self.docs={str(r['doc_id']):r for _,r in self.df.iterrows()}
        self.index=load_index(index_json)
        token_by_doc={str(r['doc_id']):str(r['processed_text']).split() for _,r in self.df.iterrows()}
        if len(self.docs)!=self.index['metadata']['N']:
            raise ValueError('Dataset dan index berbeda. Jalankan: python build_index.py')
        self.tfidf=TfidfRanker(token_by_doc,self.index)
        self.bm25=BM25Ranker(self.index)

    def search(self,query:str,method:str='bm25',top_k:int=5,operator:str='OR')->list[dict]:
        if method not in ('bm25','tfidf'):
            raise ValueError('method harus bm25 atau tfidf')
        if not 1<=int(top_k)<=100:raise ValueError('top_k harus 1..100')
        tokens=preprocess(query)
        candidates=retrieve_candidates(tokens,self.index,operator=operator)
        scores=self.bm25.rank(tokens,candidates) if method=='bm25' else self.tfidf.rank(tokens,candidates)
        ranked=sorted(scores.items(),key=lambda e:(-e[1],int(e[0][1:]) if e[0][1:].isdigit() else 999999,e[0]))
        results=[]
        for rank,(did,score) in enumerate(ranked[:int(top_k)],1):
            d=self.docs[did]
            results.append({'rank':rank,'doc_id':did,'title':str(d['title']),
                            'url':str(d['url']),'score':float(score),
                            'snippet':make_snippet(str(d['content']),query),
                            'doc_length':int(d['doc_length'])})
        return results

    def describe_query(self,query:str) -> dict:
        tokens=preprocess(query)
        return {'tokens':tokens,'out_of_vocabulary':[t for t in tokens if t not in self.index['postings']],
                'candidate_count':len(retrieve_candidates(tokens,self.index))}
