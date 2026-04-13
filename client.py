import socket
import random
import time
import hashlib

server_ip = "127.0.0.1"
port = 5000
secret_key = "traffic123"

client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

while True:
    signal_id = input("Enter Signal Number : ")
    if signal_id.isdigit() and int(signal_id) > 0:
        node_id = "Signal_" + signal_id
        break
    else:
        print("Invalid input")

print("Client started for", node_id)

vehicles = random.randint(10, 30)

while True:

    data = f"{node_id},{vehicles},INFO"
    hash_value = hashlib.sha256((data + secret_key).encode()).hexdigest()
    message = f"{data},{hash_value}"

    start = time.time()

    client.sendto(message.encode(), (server_ip, port))

    response, _ = client.recvfrom(1024)
    latency = (time.time() - start) * 1000

    light = response.decode()

    increase = random.randint(1,3)
    decrease = random.randint(10,50)

    if light == "RED":
        vehicles = min(100, vehicles + increase)
    elif light == "GREEN":
        vehicles = max(0, vehicles - decrease)
    elif light == "YELLOW":
        vehicles = vehicles

    print("Signal:", node_id, "| Light:", light, "| Vehicles:", vehicles, "| Latency:", round(latency,2),"ms")

    time.sleep(1)