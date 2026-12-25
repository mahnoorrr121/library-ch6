import socket

with socket.create_connection(("127.0.0.1", 9999)) as s:
    print("Book issued at:", s.recv(1024).decode())
