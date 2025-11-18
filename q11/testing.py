import requests

d = {
    '1': 0,
    '2': 0,
    '3': 0
}

for i in range(100):
    r = requests.get("http://127.0.0.1:8000/req1")
    print(f"{i+1}: {r.text}")
    d[r.text[-1]] += 1

print(d)