"""Serve only the calculator on a chosen local network interface."""

import argparse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit


CALCULATOR = Path(__file__).with_name("Отсрочка или скидка_расчет.html")


class CalculatorHandler(BaseHTTPRequestHandler):
    def do_HEAD(self):
        self.send_calculator(include_body=False)

    def do_GET(self):
        self.send_calculator(include_body=True)

    def send_calculator(self, include_body):
        if urlsplit(self.path).path not in ("/", "/calculator.html"):
            self.send_error(404)
            return

        content = CALCULATOR.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(content)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        if include_body:
            self.wfile.write(content)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("address", help="IPv4 address of the computer on Wi-Fi")
    parser.add_argument("--port", type=int, default=8765)
    args = parser.parse_args()
    with ThreadingHTTPServer((args.address, args.port), CalculatorHandler) as server:
        print(f"http://{args.address}:{server.server_port}/", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
