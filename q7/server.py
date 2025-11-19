import socket
import threading
import time

servers = {"1": 8001, "2": 8002, "3": 8003}

class Server:
    def __init__(self, sid):
        self.id = sid
        self.leader = None
        self.alive = False
        self.other_nodes = {k: v for k, v in servers.items() if k != sid}

    def send_message(self, sid, msg):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1)
        s.connect(("127.0.0.1", servers[sid]))  # will raise if server is down
        s.send(msg.encode())
        s.close()


    def recv_message(self):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.bind(("127.0.0.1", servers[self.id]))
        s.listen()
        print(f"[SERVER {self.id}] Listening on port {servers[self.id]}")

        while True:
            conn, addr = s.accept()
            threading.Thread(target=self.handle_message, args=(conn,), daemon=True).start()

    def handle_message(self, conn):
        msg = conn.recv(1024).decode()
        conn.close()

        if msg == "PING":
            return

        elif msg == "ELECTION":
            print(f"[SERVER {self.id}] Election request received")
            if self.alive:
                self.elect_leader()

        elif msg.startswith("COORDINATOR"):
            _, new_leader = msg.split()
            self.leader = new_leader
            print(f"[SERVER {self.id}] Updated leader -> {new_leader}")

    def monitor_leader(self):
        while self.alive:
            time.sleep(3)
            if self.leader is None:
                continue
            try:
                self.send_message(self.leader, "PING")
            except:
                print(f"[SERVER {self.id}] Leader down, Re electing")
                self.elect_leader()

    def elect_leader(self):
        print(f"\n[SERVER {self.id}] Starting Election")
        higher_ids = [sid for sid in self.other_nodes if int(sid) > int(self.id)]
        got_response = False

        for sid in higher_ids:
            try:
                self.send_message(sid, "ELECTION")
                got_response = True            # Only if connect succeeded
            except:
                pass                           # Higher node is down

        if got_response:
            time.sleep(1)  # Wait for higher node to take over / announce
        else:
            self.leader = self.id
            print(f"[SERVER {self.id}] Becoming Leader")
            for sid in self.other_nodes:
                try:
                    self.send_message(sid, f"COORDINATOR {self.id}")
                except:
                    pass

    def start_server(self):
        threading.Thread(target=self.recv_message, daemon=True).start()
        self.alive = True
        self.elect_leader()
        time.sleep(2)  # ensure listener bound
        threading.Thread(target=self.monitor_leader, daemon=True).start()

if __name__ == "__main__":
    sid = input("Enter Server ID (1/2/3): ")
    server = Server(sid)
    server.start_server()

    while True:
        pass