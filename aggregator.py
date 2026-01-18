import socket
import json

HOST = "127.0.0.1"
PORT = 6000
NUM_NODES = 3

total_sum = 0.0
total_count = 0

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(NUM_NODES)

print("Aggregator started... waiting for nodes")

for i in range(NUM_NODES):
    conn, addr = server.accept()
    data = conn.recv(1024).decode()
    result = json.loads(data)

    total_sum += result["sum"]
    total_count += result["count"]

    print(f"Received from node {i+1}: {result}")
    conn.close()

average = total_sum / total_count
print("\n⭐ Final Average IMDb Rating:", round(average, 2))
