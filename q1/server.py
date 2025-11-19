import socket
import threading
import time

SERVERS = {1: 5001, 2: 5002, 3: 5003}
INITIAL_AMOUNT = 1000

class BankServer:
    def __init__(self, server_id):
        self.id = server_id  
        self.port = SERVERS[server_id]
        self.leader = 3
        self.alive = True
        self.clock = 0
        self.amount = INITIAL_AMOUNT
        self.other_servers = {sid: port for sid, port in SERVERS.items() if sid != server_id}

    def start_server(self):
        threading.Thread(target=self.listen_for_messages, daemon=True).start()
        time.sleep(1)
        self.elect_leader()
        threading.Thread(target=self.monitor_leader, daemon=True).start()
        threading.Thread(target=self.process_input_if_leader, daemon=True).start()

    def process_input_if_leader(self):
        while self.alive:
            if self.id == self.leader:
                print(f"\n[Server {self.id}] I am Leader. Current Balance: {self.amount}")
                cmd = input("Enter transaction (+100/-50): ")
                try:
                    amt = int(cmd)
                    self.process_transaction(amt)
                except:
                    print("Invalid input!")
            time.sleep(0.5)

    def process_transaction(self, amt):
        self.clock += 1
        self.amount += amt
        print(f"[Leader {self.id}] Processed TXN {amt} | Clock={self.clock} | New Balance={self.amount}")
        self.replicate_transaction(amt)

    def replicate_transaction(self, amt):
        for sid in self.other_servers:
            try:
                self.send_message(sid, f"TXN {amt} {self.clock}")
            except:
                pass

    def elect_leader(self):
        print(f"\n[Server {self.id}] Starting Election...")
        higher_servers = [sid for sid in self.other_servers if sid > self.id]
        got_response = False

        for sid in higher_servers:
            try:
                self.send_message(sid, "ELECTION")
                got_response = True
            except:
                pass

        if got_response:  
            time.sleep(2)
            return

        self.leader = self.id
        print(f"[Server {self.id}] 💥 Becoming Leader")

        for sid in self.other_servers:
            try:
                self.send_message(sid, f"COORDINATOR {self.id}")
            except:
                pass

    def monitor_leader(self):
        while self.alive:
            time.sleep(3)
            if self.id != self.leader:
                try:
                    self.send_message(self.leader, "PING")
                except:
                    print(f"\n[Server {self.id}] Leader {self.leader} down! Re-electing...\n")
                    self.elect_leader()

    def listen_for_messages(self):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.bind(('127.0.0.1', self.port))
        s.listen()
        print(f"[Server {self.id}] Listening on port {self.port}")

        while True:
            conn, _ = s.accept()
            threading.Thread(target=self.process_message, args=(conn,), daemon=True).start()

    def process_message(self, conn):
        msg = conn.recv(1024).decode()
        conn.close()

        if msg == "PING":
            return

        if msg.startswith("TXN"):
            _, amt, clk = msg.split()
            amt = int(amt)
            clk = int(clk)
            self.amount += amt
            self.clock = max(self.clock, clk) + 1
            print(f"[Server {self.id}] Replica TXN {amt} | Clock={self.clock} | Balance={self.amount}")

        elif msg == "ELECTION":
            if self.id > self.leader:
                threading.Thread(target=self.elect_leader, daemon=True).start()

        elif msg.startswith("COORDINATOR"):
            _, leader_id = msg.split()
            self.leader = int(leader_id)
            print(f"[Server {self.id}] 🔁 New Leader = {self.leader}")

    def send_message(self, sid, msg):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1)
        s.connect(('127.0.0.1', SERVERS[sid]))
        s.send(msg.encode())
        s.close()


# ------------------------------ MAIN ------------------------------
if __name__ == "__main__":
    print("Distributed Banking System")
    server_id = int(input("Enter server ID (1/2/3): "))
    BankServer(server_id).start_server()
    while True:
        time.sleep(1)
