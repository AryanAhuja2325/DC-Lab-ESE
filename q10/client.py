import socket

HOST = '127.0.0.1'
PORT = 8001

def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((HOST, PORT))
        print(f"Connected to server {HOST}:{PORT}")

        while True:
            msg = input("Enter text (or 'quit' to exit): ")
            if msg.lower() == 'quit':
                break

            s.sendall(msg.encode())
            data = s.recv(4096)
            print("---- Server Response ----")
            print(data.decode())
            print("-------------------------")


if __name__ == "__main__":
    main()
