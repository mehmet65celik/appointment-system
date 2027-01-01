import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from src.booking import BookingService

booking_service = BookingService()


class AppointmentHandler(BaseHTTPRequestHandler):
    def _send_json(self, status_code: int, payload: dict) -> None:
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:
        if self.path == "/health":
            self._send_json(200, {"status": "ok", "app": "Scissors & Comb"})
        elif self.path == "/api/services":
            self._send_json(200, {"services": booking_service.list_services()})
        elif self.path == "/":
            html = (
                "<h1>Scissors &amp; Comb — Smart Appointment System</h1>"
                "<p>Sprint 0 running skeleton.</p>"
                "<ul>"
                "<li><a href='/health'>/health</a></li>"
                "<li><a href='/api/services'>/api/services</a></li>"
                "</ul>"
            ).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(html)))
            self.end_headers()
            self.wfile.write(html)
        else:
            self._send_json(404, {"error": "Endpoint not found"})


def run(port: int = 8000) -> None:
    server = HTTPServer(("0.0.0.0", port), AppointmentHandler)
    print(f"Scissors & Comb server running at http://localhost:{port}")
    server.serve_forever()


if __name__ == "__main__":
    run()
