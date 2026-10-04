"""Local preview for the WARRANT site. index.html is an Artifact page (no doctype/head, the
publisher adds the skeleton), so this wraps it the same way; other files are served as-is."""
import http.server, os, sys
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 3050
HERE = os.path.dirname(os.path.abspath(__file__))
SKELETON = ('<!doctype html><html lang="en"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">'
            '<style>:root{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}'
            'img{max-width:100%}[hidden]{display:none!important}</style></head><body>{}</body></html>')
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k): super().__init__(*a, directory=HERE, **k)
    def do_GET(self):
        if self.path.split('?')[0] in ('/', '/index.html'):
            body = SKELETON.replace('{}', open(os.path.join(HERE, 'index.html'), encoding='utf-8').read()).encode('utf-8')
            self.send_response(200); self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.send_header('Content-Length', str(len(body))); self.end_headers(); self.wfile.write(body); return
        super().do_GET()
http.server.ThreadingHTTPServer(('127.0.0.1', PORT), H).serve_forever()
