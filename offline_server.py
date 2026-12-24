import os, http.server, socketserver, urllib.parse, mimetypes

ROOT = os.path.dirname(os.path.abspath(__file__))
PORT = 8765
BASE = '/vr_offline'
FIX = {
    '/config/app': '_api/config_app.json',
    '/api/main/album/info': '_api/album_info.json',
    '/api/main/baidu/token': '_api/baidu_token.json',
}
TEXT_EXT = ('.js', '.css', '.xml', '.html', '.json', '.svg', '.txt')
mimetypes.add_type('application/javascript', '.js')
mimetypes.add_type('text/css', '.css')
mimetypes.add_type('audio/mpeg', '.mp3')
mimetypes.add_type('application/xml', '.xml')

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=ROOT, **kwargs)

    def log_message(self, fmt, *args):
        pass

    def do_POST(self):
        n = int(self.headers.get('Content-Length', 0))
        if n:
            self.rfile.read(n)
        path = urllib.parse.urlparse(self.path).path
        if path.startswith(BASE):
            path = path[len(BASE):]
        rel = FIX.get(path)
        if not rel or not os.path.isfile(os.path.join(ROOT, rel)):
            self.send_error(404, 'API fixture missing: ' + path)
            return
        txt = open(os.path.join(ROOT, rel), encoding='utf-8').read()
        txt = txt.replace(BASE, 'http://127.0.0.1:%d' % PORT)
        body = txt.encode('utf-8')
        self.send_response(200)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        u = urllib.parse.urlparse(self.path)
        path = u.path
        if path.startswith(BASE):
            path = path[len(BASE):] or '/'
        if path.rstrip('/') == '/h5/app/cgc53hz27ncy/preview':
            path = '/h5/app/cgc53hz27ncy/preview.html'
        elif os.path.isdir(os.path.join(ROOT, path.lstrip('/'))):
            path = path.rstrip('/') + '/index.html'
        self.path = path + (('?' + u.query) if u.query else '')
        super().do_GET()

    def send_head(self):
        path = self.translate_path(self.path)
        if os.path.isfile(path):
            ct = self.guess_type(path)
            if (path.lower().endswith(TEXT_EXT) or path.endswith('/preview')) and not self.path.startswith('/_api/'):
                data = open(path, 'rb').read().replace(BASE.encode(), b'')
                self.send_response(200)
                self.send_header('Content-Type', 'text/html; charset=utf-8' if path.endswith('/preview') else ct)
                self.send_header('Content-Length', str(len(data)))
                self.send_header('Cache-Control', 'no-cache')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                import io
                self._buf = io.BytesIO(data)
                return self._buf
        return super().send_head()

    def copyfile(self, source, outputfile):
        buf = getattr(self, '_buf', None)
        if buf is not None:
            outputfile.write(buf.getvalue())
            self._buf = None
            return
        return super().copyfile(source, outputfile)

class Server(socketserver.ThreadingTCPServer):
    allow_reuse_address = True

if __name__ == '__main__':
    print('OFFLINE VR SERVER: http://127.0.0.1:%d/h5/app/cgc53hz27ncy/preview' % PORT)
    with Server(('127.0.0.1', PORT), Handler) as httpd:
        httpd.serve_forever()
