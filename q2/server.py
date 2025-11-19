from xmlrpc.server import SimpleXMLRPCServer, SimpleXMLRPCRequestHandler
from socketserver import ThreadingMixIn
import threading

class RequestHandler(SimpleXMLRPCRequestHandler):
    rpc_paths = ("/RPC2",)

class ThreadedXMLRPCServer(ThreadingMixIn, SimpleXMLRPCServer):
    pass

class CodeExecutor:
    def execute(self, command: str):
        thread_name = threading.current_thread().name
        print(f"[SERVER] Processing '{command}' in {thread_name}")

        parts = command.strip().split()
        cmd = parts[0]

        if cmd == 'add':
            a, b = int(parts[1]), int(parts[2])
            return a + b
        elif cmd == 'sub':
            a, b = int(parts[1]), int(parts[2])
            return a - b
        else:
            return "Unknown command"


def serve():
    server = ThreadedXMLRPCServer(("127.0.0.1", 8000), requestHandler=RequestHandler, allow_none=True)
    server.register_instance(CodeExecutor(), allow_dotted_names=True)
    print("🚀 Multithreaded RPC Server Running...")
    server.serve_forever()


if __name__ == "__main__":
    serve()
