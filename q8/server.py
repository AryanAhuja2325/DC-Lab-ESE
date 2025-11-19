import socket
import time
import json
import threading

nodes = {"1": 8001, "2": 8002, "3": 8003}

class RingNode:
    def __init__(self, sid):
        self.id = sid
        self.leader = None

    def get_next_alive(self):
        keys = list(nodes.keys())
        idx = keys.index(self.id)

        for i in range(1, len(keys)):
            next_id = keys[(idx + i) % len(keys)]
            if self.send(next_id, {"type": "PING"}):
                return next_id
        return None

    def send(self, target, data):
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(1)
            s.connect(("127.0.0.1", nodes[target]))
            s.send(json.dumps(data).encode())
            s.close()
            return True
        except:
            return False

    def server_thread(self):
        s = socket.socket()
        s.bind(("127.0.0.1", nodes[self.id]))
        s.listen()
        print(f"[P{self.id}] Listening on {nodes[self.id]}")

        while True:
            try:
                conn, _ = s.accept()
                msg = json.loads(conn.recv(1024).decode())
                conn.close()
                threading.Thread(target=self.handle_message, args=(msg,), daemon=True).start()
            except:
                pass

    def handle_message(self, msg):
        if msg['type'] == 'ELECTION':
            ids = msg['ids']
            if self.id not in ids:
                ids.append(self.id)

            if msg['start'] == self.id:
                keys = sorted(list(nodes.keys()))  # ordered list ['1','2','3']
                idx = keys.index(self.id)  # token returned here
                new_leader = keys[(idx + 1) % len(keys)]  # NEXT node in ring, not max

                print(f"[SERVER {self.id}] Election complete — New Leader is {new_leader}")
                self.leader = new_leader

                next_node = self.get_next_alive()
                if next_node:
                    self.send(next_node, {"type": "COORDINATOR", "leader": new_leader, "start": self.id})

            else:
                next_node = self.get_next_alive()
                if next_node:
                    self.send(next_node, {"type": "ELECTION", "ids": ids, "start": msg['start']})

        elif msg['type'] == 'COORDINATOR':
            self.leader = msg['leader']
            print(f"[P{self.id}] Leader updated — {self.leader}")

            if msg['start'] != self.id:
                next_node = self.get_next_alive()
                if next_node:
                    self.send(next_node, msg)

        elif msg['type'] == 'PING':
            return

    def monitor_leader(self):
        while True:
            time.sleep(3)
            if self.leader and self.leader != self.id:
                if not self.send(self.leader, {"type": "PING"}):
                    print(f"[P{self.id}] Leader {self.leader} failed → starting re-election")
                    self.leader = None
                    self.start_election()

    def start_election(self):
        next_node = self.get_next_alive()
        if next_node:
            self.send(next_node, {"type": "ELECTION", "ids": [self.id], "start": self.id})
        else:
            print(f"[P{self.id}] I am the only node → Leader = {self.id}")
            self.leader = self.id

    def start(self):
        threading.Thread(target=self.server_thread, daemon=True).start()
        time.sleep(1)
        print(f"[P{self.id}] Initiating first election")
        self.start_election()
        threading.Thread(target=self.monitor_leader, daemon=True).start()

if __name__ == "__main__":
    sid = input("Enter Process ID (1/2/3): ")
    node = RingNode(sid)
    node.start()
    while True:
        time.sleep(1)
