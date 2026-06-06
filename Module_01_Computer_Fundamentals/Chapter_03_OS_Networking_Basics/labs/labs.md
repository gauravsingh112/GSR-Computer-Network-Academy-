# Module 1, Chapter 3: Labs — OS Networking Basics

This document provides step-by-step practical labs to reinforce Operating System Networking concepts.

---

## Lab 1 (Beginner): Inspecting Active System Sockets

### Goal
Learn how to use standard operating system utilities (`netstat` and `ss`) to identify open network ports, view their current connection states, and locate the processes owning them.

### Part A: Windows (PowerShell / Command Prompt)
1. Open PowerShell with Administrator privileges.
2. Run the following command to display active TCP ports and their owning Process ID (PID):
   ```powershell
   netstat -ano -p tcp
   ```
3. Locate a socket in the `LISTENING` state. Note its Local Address port and the PID (last column).
4. Run `tasklist` with a filter to identify the process name owning that PID (e.g., if PID is `4124`):
   ```powershell
   tasklist /FI "PID eq 4124"
   ```

### Part B: Linux (Bash)
1. Open a terminal and run `ss` to list all listening TCP and UDP sockets with their associated processes:
   ```bash
   sudo ss -tulpn
   ```
2. Explain the columns in the output:
   * **Netid**: The protocol type (e.g., `tcp`, `udp`).
   * **State**: The socket state (should be `LISTEN` for listening servers).
   * **Recv-Q / Send-Q**: The queue size (backlog statistics).
   * **Local Address:Port**: The interface IP and port the socket is bound to.
   * **Peer Address:Port**: The remote IP and port (will be `*` or `0.0.0.0` for listening sockets).
   * **Process**: The process name, PID, and file descriptor number (e.g., `users:(("nginx",pid=1234,fd=6))`).

---

## Lab 2 (Intermediate): Building a Python TCP Echo Server and Client

### Goal
Implement the core BSD socket API calls (`socket`, `bind`, `listen`, `accept`, `connect`, `send`, `recv`, `close`) in Python.

### Server Script (`labs/tcp_server.py`)
Create a file named `tcp_server.py` and write the following code:
```python
import socket

# 1. Create an IPv4, TCP socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Enable SO_REUSEADDR to avoid "Address already in use" errors during restarts
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

# 2. Bind the socket to a port on all available interfaces
server_socket.bind(('0.0.0.0', 9000))

# 3. Listen for connections (backlog of 5)
server_socket.listen(5)
print("[Server] Listening on port 9000...")

try:
    while True:
        # 4. Accept an incoming connection (blocking call)
        client_socket, client_address = server_socket.accept()
        print(f"[Server] Accepted connection from {client_address}")
        
        try:
            while True:
                # 5. Receive up to 1024 bytes
                data = client_socket.recv(1024)
                if not data:
                    print(f"[Server] Client {client_address} closed connection.")
                    break
                
                print(f"[Server] Received: {data.decode('utf-8')}")
                
                # 6. Echo the data back
                client_socket.sendall(b"ECHO: " + data)
        except ConnectionResetError:
            print(f"[Server] Client {client_address} reset the connection.")
        finally:
            # 7. Close the active client connection socket
            client_socket.close()
except KeyboardInterrupt:
    print("\n[Server] Shutting down.")
finally:
    # 8. Close the listening socket
    server_socket.close()
```

### Client Script (`labs/tcp_client.py`)
Create a file named `tcp_client.py` and write the following code:
```python
import socket

# 1. Create TCP socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# 2. Connect to the server
server_address = ('127.0.0.1', 9000)
print(f"[Client] Connecting to {server_address}...")
client_socket.connect(server_address)

# Display local socket information allocated by the OS
local_ip, local_port = client_socket.getsockname()
print(f"[Client] Connected! Local port allocated: {local_port}")

try:
    # 3. Send message
    message = "Hello OS Networking Stack!"
    print(f"[Client] Sending: '{message}'")
    client_socket.sendall(message.encode('utf-8'))
    
    # 4. Receive response
    response = client_socket.recv(1024)
    print(f"[Client] Received from server: '{response.decode('utf-8')}'")
finally:
    # 5. Close connection
    print("[Client] Closing socket.")
    client_socket.close()
```

---

## Lab 3 (Advanced): Constructing a Raw UDP DNS Query

### Goal
Construct a raw packet byte-by-byte in Python using the `struct` module, transmit it via a UDP socket, and parse the raw bytes returned by a DNS resolver.

### DNS Query Script (`labs/dns_raw.py`)
Create a file named `dns_raw.py` and write the following code:
```python
import socket
import struct

def build_dns_query(domain_name):
    # --- DNS HEADER ---
    # Transaction ID: 0x1234 (16 bits)
    # Flags: 0x0100 (Standard query, recursion desired) (16 bits)
    # Questions count: 1 (16 bits)
    # Answer RRs count: 0 (16 bits)
    # Authority RRs count: 0 (16 bits)
    # Additional RRs count: 0 (16 bits)
    txn_id = 0x1234
    flags = 0x0100
    qd_count = 1
    an_count = 0
    ns_count = 0
    ar_count = 0
    header = struct.pack(">HHHHHH", txn_id, flags, qd_count, an_count, ns_count, ar_count)

    # --- DNS QUESTION ---
    # Domain Name parts encoded as [length][label]... terminated by 0x00
    # e.g., "example.com" -> \x07example\x03com\x00
    question = b""
    for label in domain_name.split('.'):
        question += bytes([len(label)]) + label.encode('utf-8')
    question += b"\x00"  # End of domain name

    # Query Type: A record = 1 (16 bits)
    # Query Class: IN (Internet) = 1 (16 bits)
    q_type = 1
    q_class = 1
    question += struct.pack(">HH", q_type, q_class)

    return header + question

# 1. Build query bytes
domain = "example.com"
packet = build_dns_query(domain)
print(f"[DNS] Raw query packet created ({len(packet)} bytes): {packet.hex()}")

# 2. Create a UDP socket (SOCK_DGRAM)
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.settimeout(3.0)  # Stop blocking after 3s

try:
    # 3. Send query to Google DNS (8.8.8.8) on UDP Port 53
    print(f"[DNS] Transmitting UDP query to 8.8.8.8:53...")
    sock.sendto(packet, ("8.8.8.8", 53))

    # 4. Receive reply
    reply, server = sock.recvfrom(512)
    print(f"[DNS] Received {len(reply)} bytes response from {server}")
    print(f"[DNS] Raw response hex: {reply.hex()}")

    # 5. Extract IP from the end of the response
    # The last 4 bytes of an A record reply contain the IPv4 address
    if len(reply) >= 16:
        ip_bytes = reply[-4:]
        resolved_ip = ".".join(str(b) for b in ip_bytes)
        print(f"[DNS] Resolved IP for '{domain}': {resolved_ip}")
    else:
        print("[DNS] Invalid response size.")
except socket.timeout:
    print("[DNS] Request timed out. Ensure your firewall allows outbound UDP port 53.")
finally:
    sock.close()
```

---

## Lab 4 (Expert): Capturing a TCP Handshake with `tcpdump`

### Goal
Capture and analyze the TCP 3-way handshake packets generated by Lab 2 using `tcpdump`.

### Steps
1. Open a terminal (Linux) or WSL environment.
2. Start `tcpdump` listening on the loopback interface (`lo`), filtering for TCP port 9000:
   ```bash
   sudo tcpdump -i lo port 9000 -nn -S -v
   ```
3. In a second terminal, start the TCP server:
   ```bash
   python3 tcp_server.py
   ```
4. In a third terminal, run the client:
   ```bash
   python3 tcp_client.py
   ```
5. Observe the `tcpdump` output. Copy the lines corresponding to the handshake:
   * **Packet 1 (SYN):** Check flags (`Flags [S]`), the initial client sequence number (`seq X`), and window size.
   * **Packet 2 (SYN-ACK):** Notice the flags (`Flags [S.]`), server sequence number (`seq Y`), and acknowledgement (`ack X+1`).
   * **Packet 3 (ACK):** Verify the flags (`Flags [.]`) and client acknowledgement (`ack Y+1`).

---

## Lab 5 (Enterprise): Benchmarking `epoll` vs `select` in Python

### Goal
Demonstrate the performance differences between `select` and `epoll` by monitoring socket events across a large number of active descriptors.

### Benchmark Script (`labs/epoll_vs_select.py`)
Create a file named `epoll_vs_select.py` and write the following code:
```python
import socket
import select
import time
import os

# Note: epoll is only available on Linux/Unix systems.
# If running on Windows, this benchmark will fallback or display a warning.

def benchmark_select(num_sockets, num_iterations=5000):
    # Create socket pairs (local interconnected pipes)
    sockets = [socket.socketpair() for _ in range(num_sockets)]
    read_list = [pair[0] for pair in sockets]
    
    # Send a byte to each socket so they are marked as "ready to read"
    for _, writer in sockets:
        writer.send(b"x")

    start_time = time.time()
    for _ in range(num_iterations):
        # select() scan requires passing the list of sockets every iteration
        ready_to_read, _, _ = select.select(read_list, [], [], 0)
        
    duration = time.time() - start_time
    ops_per_sec = num_iterations / duration
    
    # Cleanup
    for reader, writer in sockets:
        reader.close()
        writer.close()
        
    return ops_per_sec

def benchmark_epoll(num_sockets, num_iterations=5000):
    if not hasattr(select, 'epoll'):
        print("[Warning] select.epoll is not supported on this operating system.")
        return 0

    sockets = [socket.socketpair() for _ in range(num_sockets)]
    epoll_obj = select.epoll()
    
    # Register each socket once with the epoll kernel object
    for reader, writer in sockets:
        epoll_obj.register(reader.fileno(), select.EPOLLIN)
        writer.send(b"x")

    start_time = time.time()
    for _ in range(num_iterations):
        # epoll.poll() is O(1) inside the loop as registrations are cached in the kernel
        events = epoll_obj.poll(timeout=0, maxevents=num_sockets)
        
    duration = time.time() - start_time
    ops_per_sec = num_iterations / duration
    
    # Cleanup
    for reader, writer in sockets:
        epoll_obj.unregister(reader.fileno())
        reader.close()
        writer.close()
    epoll_obj.close()
    
    return ops_per_sec

if __name__ == "__main__":
    if os.name == 'nt':
        print("[System Info] Windows detected. Running select() benchmark only.")
        rates = [50, 200, 500]
        for r in rates:
            rate = benchmark_select(r, num_iterations=2000)
            print(f"Active sockets: {r:4d} | select() rate: {rate:8.2f} calls/sec")
    else:
        print("[System Info] Linux/Unix detected. Running select() vs epoll() benchmark.")
        for r in [100, 500, 1000]:
            select_rate = benchmark_select(r)
            epoll_rate = benchmark_epoll(r)
            ratio = epoll_rate / select_rate if select_rate > 0 else 1
            print(f"Sockets: {r:4d} | select: {select_rate:8.0f} ops/s | epoll: {epoll_rate:8.0f} ops/s | Speedup: {ratio:.2f}x")
```
