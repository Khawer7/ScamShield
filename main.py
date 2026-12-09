from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from pathlib import Path
import json, os
from engine import analyze, History
ROOT=Path(__file__).parent
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        files={'/':('index.html','text/html'),'/style.css':('style.css','text/css'),'/app.js':('app.js','application/javascript')}
        if self.path not in files: self.send_error(404); return
        name,mime=files[self.path]; data=(ROOT/'static'/name).read_bytes(); self.send_response(200); self.send_header('Content-Type',mime+'; charset=utf-8'); self.end_headers(); self.wfile.write(data)
    def do_POST(self):
        try:
            n=int(self.headers.get('Content-Length','0'))
            if not 0<n<=1000000: raise ValueError('Invalid request size')
            body=json.loads(self.rfile.read(n)); history=History()
            entries=body.get('history',[])
            if not isinstance(entries,list) or len(entries)>30 or any(not isinstance(x,str) or len(x)>5000 for x in entries): raise ValueError('Invalid history')
            for x in reversed(entries): history.add(x)
            if self.path=='/analyze':
                msg=body.get('message'); result=analyze(msg); history.add(msg)
            elif self.path=='/undo': history.undo(); result=None
            else: self.send_error(404); return
            self.reply(200,{'result':result,'history':history.items()[:30]})
        except (ValueError,TypeError,AttributeError) as e: self.reply(400,{'error':str(e)})
    def reply(self,status,obj):
        data=json.dumps(obj,ensure_ascii=False).encode(); self.send_response(status); self.send_header('Content-Type','application/json; charset=utf-8'); self.send_header('Cache-Control','no-store'); self.end_headers(); self.wfile.write(data)
if __name__=='__main__':
    port=int(os.environ.get('PORT',8000)); print(f'ScamShield: http://localhost:{port}',flush=True); ThreadingHTTPServer(('0.0.0.0',port),Handler).serve_forever()
