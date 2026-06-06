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
