#!/usr/bin/env python3
"""Launch local server for snake_like_game.html and open browser automatically."""

from __future__ import annotations

import contextlib
import os
import socket
import threading
import webbrowser
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

HOST = "127.0.0.1"
START_PORT = 8000
MAX_TRIES = 20
TARGET_PATH = "snake_like_game.html"


def find_free_port(host: str, start_port: int, tries: int) -> int:
    for port in range(start_port, start_port + tries):
        with contextlib.closing(socket.socket(socket.AF_INET, socket.SOCK_STREAM)) as sock:
            sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            if sock.connect_ex((host, port)) != 0:
                return port
    raise RuntimeError("No free port found")


def main() -> None:
    if not os.path.exists(TARGET_PATH):
        raise FileNotFoundError(f"{TARGET_PATH} not found. Run this script in the project directory.")

    port = find_free_port(HOST, START_PORT, MAX_TRIES)
    server = ThreadingHTTPServer((HOST, port), SimpleHTTPRequestHandler)

    url = f"http://{HOST}:{port}/{TARGET_PATH}"
    print(f"Starting server at {url}")
    print("Press Ctrl+C to stop.")

    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()

    webbrowser.open(url)

    try:
        thread.join()
    except KeyboardInterrupt:
        pass
    finally:
        server.shutdown()
        server.server_close()
        print("Server stopped.")


if __name__ == "__main__":
    main()
