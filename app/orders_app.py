"""orders-app v0.3: a small bar ordering API. Fake data only."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HOST = "127.0.0.1"  # only this machine can connect; Nginx is the way in
PORT = 8080

MENU = [
    {"id": 1, "name": "Espresso", "price": 2.00},
    {"id": 2, "name": "Beer", "price": 4.50},
    {"id": 3, "name": "Club sandwich", "price": 7.00},
    {"id": 4, "name": "Lemonade", "price": 3.50},
]


class Handler(BaseHTTPRequestHandler):
    # The base class logs every request to the terminal (stderr).

    def do_GET(self):
        if self.path == "/health":
            self.send_json(200, {"status": "ok", "version": "0.3"})
        elif self.path == "/menu":
            self.send_json(200, MENU)
        else:
            self.send_json(404, {"error": "not found"})

    def send_json(self, status, data):
        body = json.dumps(data).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    server = ThreadingHTTPServer((HOST, PORT), Handler)
    print(f"orders-app v0.3 listening on {HOST}:{PORT}", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("orders-app stopped", flush=True)
