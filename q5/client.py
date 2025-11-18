import xmlrpc.client as c

server = c.ServerProxy("http://127.0.0.1:8000")

print("add: ", server.add(10, 20))
print("sub: ", server.sub(10, 20))
print("mul: ", server.mul(10, 20))