import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HOST = "0.0.0.0"
PORT = int(os.getenv("PORT", "8080"))
VERSION = os.getenv("APP_VERSION", "development")


class WebsiteHandler(BaseHTTPRequestHandler):
    def send_json(self, status_code, data):
        body = json.dumps(data).encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/":
            self.send_json(200, {
                "application": "Secure Website Deployment Demo",
                "version": VERSION,
                "status": "running"
            })
        elif self.path == "/health":
            self.send_json(200, {"status": "healthy"})
        elif self.path == "/ready":
            self.send_json(200, {"status": "ready"})
        elif self.path == "/version":
            self.send_json(200, {"version": VERSION})
        else:
            self.send_json(404, {"error": "not found"})


if __name__ == "__main__":
    server = ThreadingHTTPServer((HOST, PORT), WebsiteHandler)
    print(f"Website running on http://{HOST}:{PORT}", flush=True)
    server.serve_forever()
# Second automated pipeline test
