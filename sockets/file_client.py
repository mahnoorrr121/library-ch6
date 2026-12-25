import socket
from pathlib import Path

with socket.create_connection(("127.0.0.1", 60000)) as s:
    s.sendall(b"Send catalog")
    data = b""
    while chunk := s.recv(1024):
        data += chunk

Path(__file__).with_name("received_catalog.txt").write_bytes(data)
print(data.decode())
