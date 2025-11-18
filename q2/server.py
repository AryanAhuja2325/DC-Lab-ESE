from xmlrpc.server import SimpleXMLRPCServer
from xmlrpc.server import SimpleXMLRPCRequestHandler
import threading 

class RequestHandler(SimpleXMLRPCRequestHandler):
    rpc_paths = ("/RPC2", )

class CodeExecutor:
    def execute(self, command:str):
        thread_name = threading.current_thread().name
        print(f"[SERVER]Recieved {command} from client")

        parts = command.strip().split()

        try:
            cmd = parts[0]

            if cmd == 'add' :
                a, b = int(parts[1]), int(parts[2])
                return f"Result: a+b = {a+b}"
            elif cmd == 'sub':
                a, b = parts[1], parts[2]
                return f"Result: a-b = {a-b}"
        except Exception as e:
            print(e)

def serve():
    server = SimpleXMLRPCServer(('127.0.0.1', 8000), requestHandler=RequestHandler, allow_none=True)
    server.register_instance(CodeExecutor(), allow_dotted_names= True)

    print("Running")
    server.serve_forever()

serve()
