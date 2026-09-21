"""Local preview server for the tearsheet.

The published artifact gets its <meta charset> from the Artifact skeleton, so
index.html deliberately carries no <head> of its own. Python's stock handler
sends `text/html` with no charset, which makes the browser guess Latin-1 and
turns every em dash and beta into mojibake. This adds the charset back.

    python serve.py [port]     ->  http://127.0.0.1:8791
"""
import sys, functools
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer


class Handler(SimpleHTTPRequestHandler):
    def guess_type(self, path):
        ctype = super().guess_type(path)
        if ctype in ("text/html", "text/css", "application/javascript", "text/javascript"):
            return ctype + "; charset=utf-8"
        return ctype

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def log_message(self, fmt, *args):
        pass


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8791
    import os
    handler = functools.partial(Handler, directory=os.path.dirname(os.path.abspath(__file__)))
    print("The Student as a Stock Idea -> http://127.0.0.1:%d" % port)
    ThreadingHTTPServer(("127.0.0.1", port), handler).serve_forever()
