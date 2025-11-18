import socket
import threading
import time
import random
import json

def process(conn, addr):
    while True:
        s = conn.recv(1024).decode()

        time.sleep(random.randint(1, 10))

        msg = {
            "upper": s.upper(),
            "lower": s.lower(),
            "len": len(s),
            "handled_by": threading.current_thread().name
        }

        conn.send(json.dumps(msg).encode())

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(('127.0.0.1', 8001))
server.listen()

while True:
    conn, addr = server.accept()

    t = threading.Thread(target=process, args=(conn,addr))
    t.start()
    