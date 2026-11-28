from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse,parse_qs
from pathlib import Path
import json
from motor import experiment,SCENARIOS
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        u=urlparse(self.path)
        try:
            if u.path=='/api/run':
                p=parse_qs(u.query); q=float(p.get('q',['1'])[0]); tol=float(p.get('tol',['1e-10'])[0]); n=int(p.get('n',['1000'])[0]); data=json.dumps(experiment(q,tol,n),ensure_ascii=False,allow_nan=False).encode(); typ='application/json; charset=utf-8'
            elif u.path=='/': data=Path(__file__).with_name('index.html').read_bytes(); typ='text/html; charset=utf-8'
            elif u.path=='/motor-web.js': data=Path(__file__).with_name('motor-web.js').read_bytes(); typ='application/javascript; charset=utf-8'
            elif u.path in ('/detencion_ref.png','/oscilacion_ref.png','/sensores_ref.png','/calibracion.png','/der.png','/escudo_umsa.png'):
                data=Path(__file__).with_name(u.path[1:]).read_bytes(); typ='image/png'
            else: self.send_error(404); return
            self.send_response(200); self.send_header('Content-Type',typ); self.end_headers(); self.wfile.write(data)
        except (ValueError,ArithmeticError, __import__('numpy').linalg.LinAlgError) as e:
            self.send_response(400); self.send_header('Content-Type','application/json'); self.end_headers(); self.wfile.write(json.dumps({'error':str(e)}).encode())
if __name__=='__main__':
    print('SIMTELE-RISK: http://127.0.0.1:8000'); ThreadingHTTPServer(('127.0.0.1',8000),Handler).serve_forever()
