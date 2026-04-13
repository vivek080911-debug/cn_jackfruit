import socket
import hashlib
import time

server_ip = "0.0.0.0"
port = 5000
secret_key = "traffic123"

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server.bind((server_ip, port))
server.setblocking(False)

signals = {}
signal_order = []
alerted_signals = set()

lights = ["GREEN", "YELLOW", "RED"]

current_signal_index = 0
current_light_index = 0

packet_count = 0
start_time = time.time()

print("Smart Traffic Monitoring Server Started")
print("Waiting for traffic data\n")

last_change = time.time()

while True:

    try:
        data, addr = server.recvfrom(1024)
        packet_count += 1

        message = data.decode()

        node, vehicles, info, recv_hash = message.split(",")

        original = f"{node},{vehicles},{info}"
        calc_hash = hashlib.sha256((original + secret_key).encode()).hexdigest()

        if recv_hash != calc_hash:
            print("Security Warning: Tampered Packet")
            continue

        vehicles = int(vehicles)

        signals[node] = vehicles

        if node not in signal_order:
            signal_order.append(node)

        active_signal = signal_order[current_signal_index]
        active_light = lights[current_light_index]

        if node == active_signal:
            client_light = active_light
        else:
            client_light = "RED"

        server.sendto(client_light.encode(), addr)

        if vehicles > 70 and node not in alerted_signals:
            print("ALERT: Heavy Traffic at", node)
            alerted_signals.add(node)

        elif vehicles <= 70 and node in alerted_signals:
            alerted_signals.remove(node)

    except:
        pass

    if time.time() - start_time >= 10:
        print("Throughput:", packet_count / 10, "packets/sec")
        packet_count = 0
        start_time = time.time()

    if len(signal_order) > 0 and time.time() - last_change > 3:

        current_light_index += 1

        if current_light_index >= len(lights):
            current_light_index = 0
            current_signal_index = (current_signal_index + 1) % len(signal_order)

        active_signal = signal_order[current_signal_index]
        active_light = lights[current_light_index]

        print("\nTraffic Status")

        for s in signal_order:

            if s == active_signal:
                light = active_light
            else:
                light = "RED"

            print("Signal:", s)
            print("Light :", light)
            print("Vehicle Count:", signals[s])
            print(" --------")

        last_change = time.time()