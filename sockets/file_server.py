"""Sends the library catalog file to clients."""
import socket
from pathlib import Path

catalog = Path(__file__).with_name("catalog.txt")

with socket.socket() as server:
    server.bind(("127.0.0.1", 60000))
    server.listen(5)
    print("File server running")
    while True:
        conn, addr = server.accept()
        with conn:
            print("Request:", conn.recv(1024).decode(), "from", addr)
            conn.sendall(catalog.read_bytes())
            print("Catalog sent")
