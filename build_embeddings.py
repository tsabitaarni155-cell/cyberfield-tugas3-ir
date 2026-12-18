"""Bangun embedding vektor dokumen sungguhan dari model Sentence Transformers."""
import argparse,json
from src.modern_engine import ModernSearchEngine

def main():
    p=argparse.ArgumentParser();p.add_argument('--force',action='store_true');p.add_argument('--batch-size',type=int,default=32)
    a=p.parse_args();engine=ModernSearchEngine()
    engine.semantic.build(force=a.force,batch_size=a.batch_size)
    print(json.dumps({k:v for k,v in engine.semantic.meta.items() if k!='chunk_texts'},indent=2,ensure_ascii=False))
    print('Cache embedding siap dalam cache/doc_embeddings.npz')
if __name__=='__main__':main()
