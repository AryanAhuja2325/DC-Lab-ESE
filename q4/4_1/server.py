import socket 
import json

time = 0

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(('127.0.0.1', 8000))
server.listen()

logs = []

while True:
    conn, addr = server.accept()
    d = conn.recv(1024).decode()
    data = json.loads(d)

    time = max(time, data['time'])

    logs.append({
        "time": time,
        "id": data['id'],
        "msg": data['msg']
    })
    
    time += 1

    sorted(logs, key=lambda x:x['time'])

    print(logs)