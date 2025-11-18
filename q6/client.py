import socket
import json

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(('127.0.0.1', 8000))

clientTs = [0, 0]

clientTs[1] += 1

client.send(json.dumps(clientTs).encode())
print("Client sent: \n", clientTs)

client.close()