# Smart Traffic Monitoring System (UDP-Based)

## Overview

This project simulates a Smart Traffic Monitoring System using UDP sockets in Python. Multiple traffic signal clients send vehicle data to a central server, which dynamically controls traffic lights based on received data.

### Includes:

* Traffic simulation (vehicle count changes)
* Packet loss simulation
* Latency measurement
* Traffic alert system
* Throughput calculation

---

## Features

* UDP communication between client and server
* Data integrity check using SHA-256 hashing
* Dynamic vehicle simulation
* Traffic light control system (GREEN, YELLOW, RED)
* Heavy traffic alerts (vehicles > 70)
* Packet loss simulation (~10%)
* Latency measurement
* Throughput monitoring (packets/sec)

---

## Project Structure

```
SmartTrafficSystem/
│
├── server.py   # Central traffic controller
├── client.py   # Traffic signal simulator
└── README.md   # Documentation
```

---

## How It Works

### Client Side

Each client represents a traffic signal node.

**Sends:**

```
Signal_ID, Vehicle_Count, INFO, HASH
```

**Simulates:**

* Vehicle increase/decrease
* Packet drops
* Network delay

---

### Server Side

* Receives traffic data from all signals
* Verifies message integrity using hash
* Maintains:

  * Signal queue
  * Vehicle counts
* Controls traffic lights in a round-robin fashion
* Generates alerts for heavy traffic

---

## Setup Instructions

### 1. Prerequisites

* Python 3.x installed

### 2. Clone the Repository

```bash
git clone https://github.com/vivek080911-debug/cn_jackfruit.git
cd SmartTrafficSystem
```

### 3. Run the Server

```bash
python server.py
```

**Output:**

```
Smart Traffic Monitoring Server Started
Waiting for traffic data
```

### 4. Run Clients (Multiple Terminals)

```bash
python client.py
```

**Input:**

```
Enter Signal Number : 1
```

---

## Usage

### Start Order

1. Start server
2. Start multiple clients

---

### Example Output (Client)

```
Signal: Signal_1 | Light: GREEN | Vehicles: 12 | Latency: 2.34 ms
```

### Example Output (Server)

```
Traffic Status
Signal: Signal_1
Light : GREEN
Vehicle Count: 45
--------
```

---

## Security Mechanism

Each message is hashed using:

```
SHA256(data + secret_key)
```

### Server Verification:

* If mismatch → packet discarded
* Prevents tampering and ensures integrity

---

## Key Concepts Demonstrated

* Computer Networks (UDP, sockets)
* Distributed Systems basics
* Traffic scheduling algorithms
* Data integrity and hashing
* Real-time simulation

---

## Configuration

### Common Settings (client and server)

```python
port = 5000
secret_key = "traffic123"
```

### Client

```python
if random.random() < 0.1:  # Packet loss probability
```

### Server

```python
if vehicles > 70:  # Traffic alert threshold
```

---

## Advantages of This Project

* Demonstrates real-time traffic simulation
* Scalable design with support for multiple clients
* Lightweight communication using UDP
* Ensures data integrity through hashing
* Includes performance metrics like latency and throughput
* Integrates networking, security, and system design concepts
* Useful for academic projects and resume building

---

## Limitations

* No graphical user interface (console-based)
* Uses UDP, which does not guarantee delivery
* Simple round-robin scheduling (not optimized or AI-based)

---

## Testing Tips

* Run 3–5 clients simultaneously
* Observe:

  * Light switching
  * Vehicle fluctuation
  * Alerts
  * Throughput logs


