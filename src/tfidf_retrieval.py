"""Implementasi TF-IDF, representasi sparse VSM, dan cosine secara eksplisit."""
from __future__ import annotations
from collections import Counter
import math


def tf(freq:int, length:int) -> float:
    return freq/length if length else 0.0


def idf(n:int, df:int) -> float:
    return math.log(n/df) if n>0 and df>0 else 0.0


def tfidf_vector(tokens: list[str], index:dict) -> dict[str,float]:
    n=index['metadata']['N']; counts=Counter(tokens);L=len(tokens)
    return {term:tf(freq,L)*idf(n,index['df'].get(term,0))
            for term,freq in counts.items() if index['df'].get(term,0)>0}


def cosine_similarity(vector_a: dict[str,float], vector_b: dict[str,float]) -> float:
    norm_a = math.sqrt(sum(x*x for x in vector_a.values()))
    norm_b = math.sqrt(sum(x*x for x in vector_b.values()))
    if norm_a==0 or norm_b==0:return 0.0
    return sum(w*vector_b.get(t,0.0) for t,w in vector_a.items())/(norm_a*norm_b)


class TfidfRanker:
    def __init__(self, token_by_doc:dict[str,list[str]],index:dict):
        self.index=index
        self.doc_vectors = {did:tfidf_vector(tokens,index) for did,tokens in token_by_doc.items()}

    def rank(self,query_tokens:list[str],candidates:set[str]) -> dict[str,float]:
        query_vec=tfidf_vector(query_tokens,self.index)
        return {did:score for did in candidates
                if (score := cosine_similarity(query_vec,self.doc_vectors[did])) > 0.0}
