from http.server import BaseHTTPRequestHandler, HTTPServer

PORT = 3000


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/plain; charset=utf-8")
        self.end_headers()
        self.wfile.write(b"Hello from Python Docker on EC2!\n")


if __name__ == "__main__":
    server = HTTPServer(("0.0.0.0", PORT), Handler)
    print(f"Python server running on port {PORT}", flush=True)
    server.serve_forever()