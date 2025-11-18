from flask import Flask, request, jsonify
import threading
import time
import uuid

app = Flask(__name__)

keys = {}
lock = threading.Lock()

key_ttl = 300
block_timeout = 60

def background():
    while True:
        now = time.time()
        with lock:
            to_del = []
            for k, info in keys.items():
                if now > info['expiry']:
                    print(f"Deleting key {k}")
                    to_del.append(k)
                    continue

                if info['status'] == 'blocked' and info['blocked_at']:
                    if now - info['blocked_at'] > block_timeout:
                        print(f"{k} is now availble")
                        info['status'] = 'available'
                        info['blocked_at'] = None
            
            for k in to_del:
                del keys[k]
        
        time.sleep(5)

@app.route('/create-key', methods = ["POST"])
def index():
    print("recvd")
    key = uuid.uuid4().hex
    now = time.time()

    with lock:
        keys[key] = {
            "status": "available",
            "blocked_at": None,
            "expiry": now + key_ttl
        }
        return jsonify({
            "key": key,
            "status": "available",
            "expiry in": key_ttl
        })

@app.route('/get-key', methods=["GET"])
def get_key():
    with lock:
        for k, info in keys.items():
            if info['status'] == 'available':
                info['status'] = 'blocked'
                info['blocked_at'] = time.time()
                return jsonify({"key": k})
            
    return jsonify({"Error": "No available keys"}), 404

@app.route('/unblock-key', methods=["POST"])
def unblock():
    data = request.get_json() or {}
    k = data['key']
    
    with lock:
        if keys[k] == None:
            return jsonify({"Error": "Key not found"}), 404
        keys[k]['status'] = 'available'
        keys[k]['blocked_at'] = None
        return jsonify({"success" : True})


@app.route('/keep-alive', methods=["POST"])
def ka():
    data = request.get_json() or {}
    k = data['key']

    with lock:
        if keys[k] == None:
            return jsonify({"Error": "Key not found"}), 404
        keys[k]['expiry'] += key_ttl
        return jsonify({"success" : True})
    
if __name__ == '__main__':
    ct = threading.Thread(target=background, daemon=True)
    ct.start()

    app.run('127.0.0.1', 8000)
