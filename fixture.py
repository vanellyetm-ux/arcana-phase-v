import hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parent
DIGEST='e9cbe81b3a5412a8fbbfbf1ebe8921a3b42b5c4aabf261cd1d4ed06e9a240249'
def verify():
 raw=(ROOT/'registry.json').read_bytes(); cards=json.loads(raw); ids={c['id'] for c in cards}
 if hashlib.sha256(raw).hexdigest()!=DIGEST or len(cards)!=84 or len(ids)!=84 or any(not set(c['parents'])<=ids for c in cards): raise ValueError('Registry integrity failure')
 return cards
if __name__=='__main__': print('PASS',len(verify()),DIGEST)
