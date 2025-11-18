import threading
import time

class Replica:
    def __init__(self, name):
        self.name = name
        self.store = {}
    
    def set(self, x, val):
        self.store[x] = val
    
    def get(self, x):
        return self.store[x]

def printr(title, replicas, x):
    print(title, "\n\n")
    for r in replicas:
        print(f"{r.name} => {x}: {r.get(x)}")

def eventual_write(primary, replicas, x, val, delay):
    primary.set(x, val)

    print(f"Primary updated to {primary.get(x)}")

    def propogate():
        time.sleep(delay)
        for r in replicas:
            r.set(x, val)

    t = threading.Thread(target=propogate, daemon=True)
    t.start()



r1 = Replica("R1")
r2 = Replica("R2")
r3 = Replica("R3")

replicas = [r1, r2, r3]

r1.set("x", "a")
r2.set("x", "a")
r3.set("x", "a")

printr("Initial", replicas, "x")

#strong consistency
r2.set("x", "b")
for r in replicas:
    if r != r2:
        r.set("x", "b")

printr("Strong Consistency", replicas, "x")

primary = r1
others = [r2, r3]

printr("Before Eventual Consistency", replicas, "x")

eventual_write(primary, others, "x", "c", delay=5)

time.sleep(6)

printr("After Eventual Consistency", replicas, "x")
