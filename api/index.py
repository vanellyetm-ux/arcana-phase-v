from http.server import BaseHTTPRequestHandler
import json, secrets, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from fixture import verify,DIGEST
class handler(BaseHTTPRequestHandler):
 def do_GET(self):
  try:
   cards=verify(); path=self.path.split('?')[0]
   if path=='/api/health': data={'status':'ok','count':len(cards),'sha256':DIGEST}
   elif path=='/api/registry': data={'cards':cards,'sha256':DIGEST}
   elif path=='/api/draw': data=dict(zip(['past','present','emerging'],secrets.SystemRandom().sample(cards,3)))
   else: return self.send_error(404)
   body=json.dumps(data).encode(); self.send_response(200); self.send_header('Content-Type','application/json'); self.send_header('Cache-Control','no-store'); self.end_headers(); self.wfile.write(body)
  except Exception: self.send_error(500,'Registry validation failed')
