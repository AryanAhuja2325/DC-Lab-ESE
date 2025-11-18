from xmlrpc.server import SimpleXMLRPCServer
import threading

def add(a, b):
    return f"{a} + {b} = {a+b}"

def sub(a, b):
    return f"{a} - {b} = {a-b}"

def mul(a, b):
    return f"{a} * {b} = {a*b}"

server = SimpleXMLRPCServer(('127.0.0.1', 8000))
server.register_function(add, "add")
server.register_function(sub, "sub")
server.register_function(mul, "mul")

server.serve_forever()