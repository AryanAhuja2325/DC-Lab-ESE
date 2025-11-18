import socket 
import json
import time 

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(('127.0.0.1', 8000))
server.listen()

logs = []

def sync():
    time = [t['time'] for t in logs].append(time.time())
    s = sum(time)
    avg = s / len(time)

    


while True:
    conn, addr = server.accept()
    d = conn.recv(1024).decode()
    data = json.loads(d)

    logs.append({
        "time": time,
        "id": data['id'],
        "msg": data['msg']
    })
    
    sync()

    print(logs)