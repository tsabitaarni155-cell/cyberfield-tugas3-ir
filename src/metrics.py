"""Metrik @k eksplisit, satu ground truth untuk semua metode."""
from __future__ import annotations

def evaluate_ranking(ids:list[str], relevant:set[str],k:int=5)->dict[str,float]:
    ids=ids[:k];hits=0;ap_sum=0.;rr=0.
    for rank,did in enumerate(ids,1):
        if did in relevant:
            hits+=1;ap_sum+=hits/rank
            if not rr:rr=1/rank
    precision=hits/k
    recall=hits/len(relevant) if relevant else 0.
    # AP@k dibagi min(|Rel|,k) konsisten dengan definisi truncated AP.
    ap=ap_sum/min(k,len(relevant)) if relevant else 0.
    return {'precision_at_k':precision,'recall_at_k':recall,'mrr_at_k':rr,'ap_at_k':ap,'hits':hits}
