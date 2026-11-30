"""DeployHub demo app (2.0-fails-in-production). Standard library only, so it builds fast."""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer

VERSION = "2.0-fails-in-production"
HEALTH_MODE = "trial-only"
EXTRA_ROUTES = False
ITEMS = [{"id": 1, "name": "notebook"}, {"id": 2, "name": "pen"}]


def healthy(handler):
    if HEALTH_MODE == "always":
        return True
    if HEALTH_MODE == "never":
        return False
    # "trial-only": healthy when reached on DeployHub's random trial port,
    # unhealthy on a real application port (8000-8999). This makes the
    # trial container pass and the promoted production container fail,
    # so DeployHub's automatic rollback can be shown live.
    host = handler.headers.get("Host", "")
    port = host.rsplit(":", 1)[-1] if ":" in host else ""
    return not (port.isdigit() and 8000 <= int(port) <= 8999)


class Handler(BaseHTTPRequestHandler):
    def send_json(self, status, payload):
        body = json.dumps(payload).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def send_page(self):
        body = (
            f"<!doctype html><title>DeployHub demo</title>"
            f"<h1>DeployHub demo app</h1><p>Version {VERSION}</p>"
        ).encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/html")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/":
            self.send_page()
        elif self.path == "/health":
            if healthy(self):
                self.send_json(200, {"status": "healthy", "version": VERSION})
            else:
                self.send_json(500, {"status": "unhealthy", "version": VERSION})
        elif self.path == "/api/items":
            self.send_json(200, ITEMS)
        elif self.path.startswith("/api/items/") and EXTRA_ROUTES:
            item_id = self.path.rsplit("/", 1)[-1]
            match = [i for i in ITEMS if str(i["id"]) == item_id]
            self.send_json(200 if match else 404, match[0] if match else {"error": "not found"})
        else:
            self.send_json(404, {"error": "not found"})

    def do_POST(self):
        if self.path == "/api/items":
            length = int(self.headers.get("Content-Length", 0))
            data = json.loads(self.rfile.read(length) or b"{}")
            item = {"id": len(ITEMS) + 1, "name": data.get("name", "")}
            ITEMS.append(item)
            self.send_json(201, item)
        else:
            self.send_json(404, {"error": "not found"})

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    print(f"DeployHub demo app {VERSION} listening on 8000", flush=True)
    HTTPServer(("0.0.0.0", 8000), Handler).serve_forever()
