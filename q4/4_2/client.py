import socket 
import json
import random 
import time

my_id = input("Enter your id ") or "1"

for i in range(3):
    time.sleep(random.randint(1, 5))

    msg = random.choice(["Login", "Logout", "Update"])

    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect(('127.0.0.1', 8000))
    client.send(json.dumps({
        "id": my_id,
        "msg": msg,
        "time": my_time
    }).encode())
    
    print(f"Client sent at {my_time}")
    client.close()