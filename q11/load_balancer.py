from flask import Flask, jsonify
import requests

app = Flask(__name__)
servers = ["http://127.0.0.1:8001", "http://127.0.0.1:8002", "http://127.0.0.1:8003"]
index = 0

load = {
    "8001": 0,
    "8002": 0,
    "8003": 0
}

@app.route('/req', methods=['GET'])
def distribute():
    global index
    s = servers[index % 3]
    index += 1

    res = requests.get(f"{s}/req")
    return res.text, res.status_code

@app.route("/req1", methods=["GET"])
def distribute_least_connections():
    global load

    s = min(load, key=load.get)  
    print(f"[LB] Least Connections → http://127.0.0.1:{s} (current load: {load[s]})")

    load[s] += 1
    try:
        res = requests.get(f"http://127.0.0.1:{s}/req")
        return res.text, res.status_code
    finally:
        load[s] -= 1 


if __name__ == '__main__':
    app.run('127.0.0.1', 8000)