"""Okapi BM25 with Robertson probabilistic IDF (stable and positive)."""
import math
from collections import Counter


def bm25_idf(n:int,df:int)->float:
    return math.log(1+(n-df+0.5)/(df+0.5)) if n>0 and df>0 else 0.0


def bm25_term_score(freq:int,df:int,n:int,length:int,avgdl:float,k1:float=1.2,b:float=0.75)->float:
    if freq<=0 or avgdl<=0:return 0.0
    norm=1-b+b*length/avgdl
    return bm25_idf(n,df) * (freq*(k1+1))/(freq+k1*norm)


class BM25Ranker:
    def __init__(self,index:dict,k1:float=1.2,b:float=0.75):
        if k1<=0 or not 0<=b<=1:raise ValueError('k1 > 0 dan 0 <= b <= 1')
        self.index=index;self.k1=k1;self.b=b

    def rank(self,query_tokens:list[str],candidates:set[str])->dict[str,float]:
        n=self.index['metadata']['N']; avgdl=self.index['metadata']['avgdl']
        lengths=self.index['document_lengths'];postings=self.index['postings'];dfs=self.index['df']
        out={}
        for did in candidates:
            score=0.0
            # Query terms unik agar pengulangan query tidak melipatgandakan skor.
            for term in dict.fromkeys(query_tokens):
                if did in postings.get(term,{}):
                    score+=bm25_term_score(postings[term][did],dfs[term],n,
                                           lengths[did],avgdl,self.k1,self.b)
            if score>0:out[did]=score
        return out
