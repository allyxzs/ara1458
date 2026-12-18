import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from .core import analyze_event, demo
from .web import PAGE
PORT=14580
class Handler(BaseHTTPRequestHandler):
    def log_message(self,*args): pass
    def _send(self,code,body,ctype="application/json"):
        data=body.encode() if isinstance(body,str) else body
        self.send_response(code); self.send_header("Content-Type",ctype)
        self.send_header("Content-Length",str(len(data))); self.end_headers(); self.wfile.write(data)
    def do_GET(self):
        if self.path=="/": self._send(200,PAGE,"text/html; charset=utf-8")
        elif self.path=="/api/health": self._send(200,json.dumps({"ok":True,"agente":"ara1458","porta":PORT}))
        elif self.path=="/api/demo": self._send(200,json.dumps(demo()))
        else: self._send(404,json.dumps({"error":"not found"}))
    def do_POST(self):
        if self.path!="/api/classify": return self._send(404,json.dumps({"error":"not found"}))
        try:
            body=json.loads(self.rfile.read(int(self.headers.get("Content-Length",0))) or b"{}")
            if "flux" not in body and "a" in body:
                body={"flux":10**float(body["a"]),"duration_min":body.get("b",0),"longitude":body.get("c",0)}
            self._send(200,json.dumps(analyze_event(body)))
        except Exception as e: self._send(400,json.dumps({"error":str(e)}))
def serve(port=PORT):
    print(f"ARA 1458 Solar Flare Watch at http://127.0.0.1:{port}")
    ThreadingHTTPServer(("127.0.0.1",port),Handler).serve_forever()
