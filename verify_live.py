import sys,json,urllib.request,hashlib
from fixture import DIGEST,verify
base=sys.argv[1].rstrip('/')
if not base.startswith('https://'): raise ValueError('HTTPS required')
def get(path):
 with urllib.request.urlopen(base+path,timeout=20) as r: return json.load(r)
h=get('/api/health'); assert h=={'status':'ok','count':84,'sha256':DIGEST}
r=get('/api/registry'); assert r['cards']==verify() and r['sha256']==DIGEST
d=get('/api/draw'); assert len({c['id'] for c in d.values()})==3 and all(c in r['cards'] for c in d.values())
print('LIVE REST VERIFIED',base)
