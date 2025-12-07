from functools import partial
from http.server import HTTPServer, SimpleHTTPRequestHandler
from pathlib import Path

ROOT = Path(__file__).parent.resolve()
HOST = "0.0.0.0"
PORT = 8000


def main() -> None:
    handler = partial(SimpleHTTPRequestHandler, directory=str(ROOT))
    with HTTPServer((HOST, PORT), handler) as httpd:
        print(f"hosting: http://{HOST}:{PORT}")
        httpd.serve_forever()


if __name__ == "__main__":
    main()
