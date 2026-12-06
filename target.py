"""
target.py - небольшой сервер для нагрузочного тестирования
"""
import json
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

WORKERS = 4
WORK_SECONDS = 0.08

gate = threading.Semaphore(WORKERS)


class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def do_GET(self):
        with gate:
            time.sleep(WORK_SECONDS)
            body = json.dumps({"ok": True, "path": self.path}).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    capacity = int(WORKERS / WORK_SECONDS)
    print("listening on http://127.0.0.1:8000")
    print(f"capacity: {WORKERS} / {WORK_SECONDS} s = {capacity} requests per second")
    ThreadingHTTPServer(("127.0.0.1", 8000), Handler).serve_forever()