import socket
import json

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(('127.0.0.1', 8000))
server.listen()

ts = [0, 0]

def update(tc):
    for i in range(len(ts)):
        ts[i] = max(ts[i], tc[i])
    ts[0] += 1

while True:
    conn, addr = server.accept()
    data = conn.recv(1024).decode()
    tc = json.loads(data)
    update(tc)

    print("New timestamps: \n", ts)

server.close()