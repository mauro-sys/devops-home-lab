"""orders-app v0.4: a small bar ordering API. Fake data only."""
import json
import os
from contextlib import closing
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import psycopg2

HOST = "127.0.0.1"  # only this machine can connect; Nginx is the way in
PORT = 8080

# Database settings come from the environment, so the password is never in the code.
DB = {
    "host": os.environ.get("DB_HOST", "127.0.0.1"),
    "dbname": os.environ.get("DB_NAME", "orders"),
    "user": os.environ.get("DB_USER", "orders_app"),
    "password": os.environ["DB_PASSWORD"],  # required: the app won't start without it
    "connect_timeout": 3,
}


def get_menu():
    """Read the menu from the database on every request."""
    with closing(psycopg2.connect(**DB)) as conn, conn.cursor() as cur:
        cur.execute("SELECT id, name, price FROM menu ORDER BY id")
        return [{"id": i, "name": n, "price": float(p)} for i, n, p in cur.fetchall()]


class Handler(BaseHTTPRequestHandler):
    # The base class logs every request to the terminal (stderr).

    def do_GET(self):
        if self.path == "/health":
            self.send_json(200, {"status": "ok", "version": "0.4"})
        elif self.path == "/menu":
            try:
                menu = get_menu()
            except psycopg2.Error as err:
                print(f"database error: {err}", flush=True)
                self.send_json(503, {"error": "menu unavailable"})
                return
            self.send_json(200, menu)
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
    print(f"orders-app v0.4 listening on {HOST}:{PORT}", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("orders-app stopped", flush=True)
