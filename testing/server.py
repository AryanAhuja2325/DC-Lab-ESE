from xmlrpc.server import SimpleXMLRPCServer, SimpleXMLRPCRequestHandler
from socketserver import ThreadingMixIn
import threading

class RequestHandler(SimpleXMLRPCRequestHandler):
    rpc_paths = ("/RPC2",)

class Threaded(ThreadingMixIn, SimpleXMLRPCServer):
    pass

class CodeExec:
    def execute(self, command):
        thread_name = threading.current_thread().name
        print(f"[SERVER] Processing '{command}' in {thread_name}")

        data = command.strip().split()
        op = data[0]

        if op == 'add':
            a, b = int(data[1]), int(data[2])
            return a+b
    
server = Threaded(("127.0.0.1", 8000), requestHandler=RequestHandler)
server.register_instance(CodeExec(), allow_dotted_names=True)
server.serve_forever()
