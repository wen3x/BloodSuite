"""A separate test server and client for the loopback Proxy integration tests."""
from contextlib import contextmanager
import http.client
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import re
import subprocess as sub
import threading
import time
from urllib.parse import urlsplit

from x11_support import Window, require


class DevelopmentAPI(BaseHTTPRequestHandler):
    def log_message(self, *_):
        pass

    def serve(self):
        size = int(self.headers.get('Content-Length', 0))
        data = self.rfile.read(size)
        self.server.receipts.append((self.command, self.path, data, dict(self.headers)))
        query = urlsplit(self.path).query
        if query == 'case=slow':
            time.sleep(3.2)
        status = 200 if self.command == 'GET' else 201
        payload = {'data': json.loads(data) if data else None, 'bytes': size}
        if query == 'case=large':
            payload['text'] = 'm' * 70000
        raw = json.dumps(payload, ensure_ascii=False).encode()
        if query == 'case=redirect':
            status = 302
        if query == 'case=empty':
            status, raw = 204, b''
        if query == 'case=invalid':
            raw = b'invalid'
        self.send_response(status)
        if status == 302:
            self.send_header('Location', f'http://127.0.0.1:{self.server.server_port}/other')
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Content-Length', str(len(raw)))
        self.send_header('Set-Cookie', 'fixture=ignored')
        self.end_headers()
        try:
            self.wfile.write(raw)
        except (BrokenPipeError, ConnectionResetError):
            pass

    do_GET = serve
    do_POST = serve


@contextmanager
def local_api():
    with ThreadingHTTPServer(('127.0.0.1', 0), DevelopmentAPI) as server:
        server.receipts = []
        worker = threading.Thread(target=server.serve_forever, daemon=True)
        worker.start()
        try:
            yield server
        finally:
            server.shutdown()
            worker.join(timeout=3)


class ProxyWindow(Window):
    def start_proxy(self, upstream_port):
        self.key('ctrl+4')
        self.click(668, 466)
        self.key('ctrl+a')
        self.type_text(str(upstream_port))
        self.key('Return')
        return self.listener(upstream_port)

    def start_manual(self, upstream_port):
        self.key('ctrl+4')
        self.click(414, 330)  # POST
        self.click(478, 375)
        self.type_text('/notes')
        self.key('Return')  # Move to the port field
        self.type_text(str(upstream_port))
        self.key('Return')
        return self.listener(upstream_port)

    def listener(self, upstream_port):
        time.sleep(0.65)
        address = self.copy(400, 82)
        if not re.fullmatch(r'http://127\.0\.0\.1:[1-9][0-9]{0,4}/notes', address):
            raise AssertionError('Expected the address of the loopback listener')
        if urlsplit(address).port == upstream_port:
            raise AssertionError('The proxy must have its own port')
        return address

    def edit_body(self, text):
        self.click(215, 380)
        self.key('ctrl+a')
        self.paste_text(text)

    def paste_text(self, text):
        sub.run(['xclip', '-selection', 'clipboard', '-i'], input=text, text=True,
                stdout=sub.DEVNULL, stderr=sub.DEVNULL, check=True, timeout=4)
        self.key('ctrl+v')

    def draft(self):
        return self.copy(560, 205)

    def changes_only(self):
        self.click(214, 132)

    def off(self):
        self.click(290, 132)

    def stop(self):
        self.click(1175, 82)
        time.sleep(0.45)


def request(address, method='GET', path='/notes', data=None, headers=None, marked=True):
    url = urlsplit(address)
    require(url.hostname, '127.0.0.1')
    conn = http.client.HTTPConnection('127.0.0.1', url.port, timeout=12)
    fields = {'X-BloodSuite-Local': '1'} if marked else {}
    if data is not None:
        fields['Content-Type'] = 'application/json'
    fields.update(headers or {})
    try:
        conn.request(method, path, body=data, headers=fields)
        result = conn.getresponse()
        return result.status, result.read(), {k.lower(): v for k, v in result.getheaders()}
    finally:
        conn.close()
