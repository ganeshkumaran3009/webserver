"""Serve the assignment's static HTML and CSS on localhost:8000."""

from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

HOST = "127.0.0.1"
PORT = 8000
WEB_ROOT = Path(__file__).resolve().parent


class AssignmentRequestHandler(SimpleHTTPRequestHandler):
    """Serve files from this project and log each browser request."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(WEB_ROOT), **kwargs)

    def log_message(self, format_string, *args):
        print(f"[{self.log_date_time_string()}] {self.address_string()} - {format_string % args}")


def main():
    server = ThreadingHTTPServer((HOST, PORT), AssignmentRequestHandler)
    print(f"Simple webserver is running at http://{HOST}:{PORT}")
    print("Press Ctrl+C to stop the server.")

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping the webserver...")
    finally:
        server.server_close()
        print("Webserver stopped.")


if __name__ == "__main__":
    main()
