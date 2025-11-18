from flask import Flask, request
import sys

app = Flask(__name__)

@app.route('/req')
def serve():
    return f"Request served by {request.host}"

if __name__ == "__main__":
    ip = int(sys.argv[1])
    app.run("127.0.0.1", ip)
    