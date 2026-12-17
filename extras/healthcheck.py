import sys
from http.server import BaseHTTPRequestHandler, HTTPServer

class HealthHandler(BaseHTTPRequestHandler):
 def do_GET(self):
 if self.path == "/health":
 self.send_response(200)
 self.end_headers
 self.wfile.write(b"OK")
 else:
 self.send_response(404)
 self.end_headers

def run(host="0.0.0.0", port=8000):
 server = HTTPServer((host, port), HealthHandler)
 print(f"Health check listening on http://{host}:{port}/health")
 try:
 server.serve_forever
 except KeyboardInterrupt:
 print("Shutting down")
 server.server_close
 sys.exit(0)

if __name__ == "__main__":
 run