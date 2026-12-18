"""Retrieval kandidat berdasarkan postings list; OR (default) atau AND."""

def retrieve_candidates(query_tokens: list[str], index:dict, operator:str='OR') -> set[str]:
    terms = list(dict.fromkeys(query_tokens))
    if not terms:
        return set()
    postings = index['postings']
    if operator.upper() == 'AND':
        sets=[set(postings.get(term,{})) for term in terms]
        return set.intersection(*sets) if sets else set()
    if operator.upper() == 'OR':
        result=set()
        for term in terms:result.update(postings.get(term,{}))
        return result
    raise ValueError('operator harus AND atau OR')
