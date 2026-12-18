"""Korpus, penanganan duplikat, dan inverted index dengan frekuensi term."""
from __future__ import annotations
import hashlib
import json
import math
from collections import Counter, defaultdict
from pathlib import Path
import pandas as pd
from .preprocessing import preprocess

REQUIRED = ('doc_id','title','url','content','crawl_date')

def load_and_clean(csv_path: str | Path) -> tuple[pd.DataFrame, dict]:
    df = pd.read_csv(csv_path, dtype=str, keep_default_na=False)
    missing = set(REQUIRED) - set(df.columns)
    if missing:
        raise ValueError(f'Kolom wajib tidak tersedia: {sorted(missing)}')
    before = len(df)
    df = df[list(REQUIRED)].copy()
    for col in REQUIRED:
        df[col] = df[col].astype(str).str.strip()
    blanks = df[['doc_id','title','url','content']].eq('').any(axis=1)
    blank_count = int(blanks.sum())
    df = df.loc[~blanks].copy()
    dupe_ids = int(df.duplicated('doc_id').sum())
    df = df.drop_duplicates(subset='doc_id',keep='first')
    dupe_urls = int(df.duplicated('url').sum())
    df = df.drop_duplicates(subset='url', keep='first')
    hashes = df.content.str.replace(r'\s+', ' ', regex=True).str.lower().apply(lambda v: hashlib.sha256(v.encode()).hexdigest())
    dupe_content = int(hashes.duplicated().sum())
    df = df.loc[~hashes.duplicated()].copy()
    df['tokens'] = df.apply(lambda r: preprocess(r['title'] + ' ' + r['content']),axis=1)
    zero_tokens = int(df.tokens.apply(len).eq(0).sum())
    df = df.loc[df.tokens.apply(len).gt(0)].copy().reset_index(drop=True)
    df['processed_text'] = df.tokens.apply(' '.join)
    df['doc_length'] = df.tokens.apply(len)
    return df, {'original':before,'empty_required':blank_count,'duplicate_doc_id':dupe_ids,
                'duplicate_url':dupe_urls,'duplicate_content':dupe_content,
                'empty_after_preprocessing':zero_tokens,'final':len(df)}


def build_index(df: pd.DataFrame) -> dict:
    postings: dict[str,dict[str,int]] = defaultdict(dict)
    lengths: dict[str,int] = {}
    for _, row in df.iterrows():
        did = str(row['doc_id'])
        tf = Counter(row['tokens'])
        lengths[did] = sum(tf.values())
        for term, freq in tf.items():
            postings[term][did] = int(freq)
    postings_sorted = {term: dict(sorted(docs.items(), key=lambda v: int(v[0][1:]) if v[0][1:].isdigit() else v[0])) for term,docs in sorted(postings.items())}
    n = len(df)
    return {'metadata': {'N':n,'avgdl':sum(lengths.values())/n if n else 0,
                         'vocabulary_size':len(postings_sorted),
                         'indexed_fields':['title','content']},
            'document_lengths':lengths,
            'postings':postings_sorted,
            'df':{term:len(v) for term,v in postings_sorted.items()}}


def save_index(index: dict, filename: str | Path) -> None:
    path=Path(filename);path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(index,ensure_ascii=False,indent=1),encoding='utf-8')


def load_index(filename: str | Path) -> dict:
    return json.loads(Path(filename).read_text(encoding='utf-8'))
