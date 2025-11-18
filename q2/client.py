from xmlrpc import client

server = client.ServerProxy('http://127.0.0.1:8000/RPC2')
print("Connected to RPC Server")
print("Examples: add 5 10 | mul 4 7 | sort 5 2 9 1 | upper hello india")
print("Type 'exit' to quit\n")

while True:
    cmd = input("Enter command: ")
    if cmd.lower() == "exit":
        break

    result = server.execute(cmd)
    print("Response:", result, "\n")

