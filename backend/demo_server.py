from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from pathlib import Path
import json
from core import dispatch
class H(SimpleHTTPRequestHandler):
 def __init__(self,*a,**k):super().__init__(*a,directory=str(Path(__file__).resolve().parents[1]/'frontend'),**k)
 def api(self):
  b=json.loads(self.rfile.read(int(self.headers.get('Content-Length','0'))) or '{}');s,v=dispatch(self.command,self.path[5:],b,self.headers.get('Authorization','').removeprefix('Bearer '));out=json.dumps(v).encode();self.send_response(s);self.send_header('Content-Type','application/json');self.end_headers();self.wfile.write(out)
 def do_GET(self):
  if self.path.startswith('/api/'):self.api()
  else:super().do_GET()
 do_POST=do_PATCH=do_DELETE=api
ThreadingHTTPServer(('127.0.0.1',8000),H).serve_forever()
