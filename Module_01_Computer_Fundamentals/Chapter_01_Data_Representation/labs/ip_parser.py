# ip_parser.py
import struct

# Simulated raw 20-byte IPv4 Header (represented in Hex)
raw_ip_header = b'\x45\x00\x00\x28\x1c\x46\x40\x00\x40\x06\xb4\x0d\xc0\xa8\x01\x0a\xc0\xa8\x01\x01'

def parse_header(header_bytes):
    # Unpack the first 20 bytes of the IP header
    # Format: > = Big-Endian (Network Byte Order)
    # B = unsigned char (1 byte)
    # H = unsigned short (2 bytes)
    # 4s = char[4] (4 bytes for IP address)
    fields = struct.unpack(">BBHHHBBH4s4s", header_bytes)
    
    first_byte = fields[0]
    total_length = fields[2]
    ttl = fields[5]
    protocol = fields[6]
    src_ip_raw = fields[8]
    dest_ip_raw = fields[9]
    
    # Extract Version and IHL from the first byte using bitwise operations
    version = first_byte >> 4
    ihl = first_byte & 0x0F
    
    # Convert IP bytes to human-readable string
    src_ip = ".".join(str(b) for b in src_ip_raw)
    dest_ip = ".".join(str(b) for b in dest_ip_raw)
    
    print("=== IPv4 Header Decoded ===")
    print(f"IP Version: {version}")
    print(f"Header Length (IHL): {ihl * 4} bytes (value: {ihl})")
    print(f"Total Packet Length: {total_length} bytes")
    print(f"Time To Live (TTL): {ttl}")
    print(f"Protocol Number: {protocol} (6 = TCP, 17 = UDP)")
    print(f"Source IP: {src_ip}")
    print(f"Destination IP: {dest_ip}")

if __name__ == "__main__":
    parse_header(raw_ip_header)
