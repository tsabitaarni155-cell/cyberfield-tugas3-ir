"""Integrasi korpus Tugas 1, BM25 klasik Tugas 2, dense retrieval, hybrid RRF."""
from __future__ import annotations
from pathlib import Path
from .search_engine import SearchEngine,make_snippet
from .preprocessing import preprocess
from .boolean_retrieval import retrieve_candidates
from .semantic import SemanticIndex

ROOT=Path(__file__).resolve().parents[1]

def rrf_fuse(rankings:dict[str,list[str]],k:int=60)->dict[str,float]:
    if k<=0:raise ValueError('rrf_k harus positif')
    scores={}
    for docs in rankings.values():
        for rank,did in enumerate(docs,1):
            scores[did]=scores.get(did,0.0)+1.0/(k+rank)
    return scores

class ModernSearchEngine:
    def __init__(self,root:Path=ROOT,load_semantic:bool=False):
        self.root=Path(root)
        self.classical=SearchEngine(self.root/'data'/'dataset_preprocessed.csv', self.root/'index'/'inverted_index.json')
        self.df=self.classical.df
        self.docs=self.classical.docs
        self.semantic=SemanticIndex(self.df, self.root/'cache')
        if load_semantic:self.prepare_semantic()

    def prepare_semantic(self,force:bool=False,show_progress:bool=True):
        self.semantic.build(force=force,show_progress=show_progress)
        return self

    @staticmethod
    def _sorted(scores:dict[str,float])->list[tuple[str,float]]:
        return sorted(scores.items(),key=lambda p:(-p[1],int(p[0][1:]) if p[0][1:].isdigit() else 999999,p[0]))

    def all_scores(self,query:str,method:str)->dict[str,float]:
        if not query.strip():return {}
        if method=='bm25':
            tokens=preprocess(query)
            candidates=retrieve_candidates(tokens,self.classical.index,operator='OR')
            return self.classical.bm25.rank(tokens,candidates)
        if method=='tfidf':
            tokens=preprocess(query)
            candidates=retrieve_candidates(tokens,self.classical.index,operator='OR')
            return self.classical.tfidf.rank(tokens,candidates)
        if method=='semantic':return self.semantic.search_scores(query)
        if method=='hybrid':
            a=self._sorted(self.all_scores(query,'bm25'));b=self._sorted(self.all_scores(query,'semantic'))
            return rrf_fuse({'bm25':[x[0] for x in a], 'semantic':[x[0] for x in b]},60)
        raise ValueError('Metode: bm25, tfidf, semantic, atau hybrid')

    def search(self,query:str,method:str='semantic',k:int=5)->list[dict]:
        if not 1<=int(k)<=100:raise ValueError('k di luar rentang 1-100')
        results=[]
        for rank,(did,score) in enumerate(self._sorted(self.all_scores(query,method))[:k],1):
            d=self.docs[did]
            snippet=self.semantic.best_chunk(query,did) if method in ('semantic','hybrid') and self.semantic.embeddings is not None else make_snippet(str(d['content']),query,300)
            results.append({'rank':rank,'doc_id':did,'title':str(d['title']),'url':str(d['url']),
               'score':float(score),'snippet':snippet,'crawl_date':str(d.get('crawl_date',''))})
        return results
