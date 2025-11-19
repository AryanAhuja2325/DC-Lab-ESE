import xmlrpc.client as c

client = c.ServerProxy("http://127.0.0.1:8000/RPC2")

print(client.execute("add 10 20"))