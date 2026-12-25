"""Library server tells each client the current time (book issue time)."""
import socket
import time

with socket.socket() as server:
    server.bind(("127.0.0.1", 9999))
    server.listen(5)
    print("Time server running")
    while True:
        conn, addr = server.accept()
        with conn:
            print("Member connected:", addr)
            conn.sendall(time.ctime().encode())
