# Module 1, Chapter 1: Data Representation Labs

This document outlines the hands-on lab exercises for Chapter 1. Complete them sequentially to gain a packet-level and binary-level understanding of data representation.

---

## Lab 1: Binary & Hexadecimal Conversions (Beginner)

### Goal
Manually convert data representations and verify calculations using command-line tools.

### Tasks

#### 1. Manual Math Practice
Convert the following Decimal numbers to Binary and Hexadecimal. Show your work:
*   **A**: `45`
*   **B**: `129`
*   **C**: `254`

Convert the following Hexadecimal values to Binary and Decimal:
*   **D**: `0x3F`
*   **E**: `0x8C`
*   **F**: `0xFF`

#### 2. Verification via PowerShell (Windows)
Open PowerShell and run the following commands to verify your answers:
```powershell
# Decimal to Binary
[Convert]::ToString(45, 2)
[Convert]::ToString(129, 2)
[Convert]::ToString(254, 2)

# Decimal to Hex
[Convert]::ToString(45, 16)
[Convert]::ToString(129, 16)
[Convert]::ToString(254, 16)

# Hex to Decimal
[Convert]::ToInt32("3F", 16)
[Convert]::ToInt32("8C", 16)
[Convert]::ToInt32("FF", 16)
```

#### 3. Verification via Linux/macOS (Bash)
If using Linux:
```bash
# Decimal to Binary using bc
echo "obase=2; 45" | bc

# Decimal to Hex using printf
printf "0x%X\n" 45

# Hex to Decimal using bc
echo "ibase=16; 3F" | bc
```

---

## Lab 2: File Byte Analysis & Modification (Intermediate)

### Goal
Understand how ASCII and binary data are stored on storage devices and use a hex viewer/editor to modify bytes directly.

### Tasks

#### 1. Create a Target File
Write a simple text file with the contents `"Net!"` using your terminal.

##### Windows (PowerShell):
```powershell
[System.IO.File]::WriteAllText("f:\Learning\Computer Network\CN FULL Course\target.txt", "Net!")
```

##### Linux/macOS (Bash):
```bash
echo -n "Net!" > ./target.txt
```

#### 2. View Raw Hex Dump
Examine the file at the byte level.

##### Windows:
```powershell
Format-Hex "f:\Learning\Computer Network\CN FULL Course\target.txt"
```
*Expected Output:*
```
00000000   4E 65 74 21                                       Net!
```

##### Linux:
```bash
hexdump -C target.txt
```

#### 3. Modify Bytes Manually
Change the character `'!'` to `'?'` using hex values.
*   `'!'` in hex is `0x21`.
*   `'?'` in hex is `0x3F`.

We will write a python script to modify the 4th byte (index 3) of our file from `0x21` to `0x3F`.

Create a file named `patch.py` and run it:
```python
# patch.py
file_path = "target.txt"
with open(file_path, "r+b") as f:
    f.seek(3)  # Move to the 4th byte
    f.write(b'\x3f')  # Write hex value 0x3F ('?')

print("Patch complete.")
```

Run the script and verify the file content using `Format-Hex` or a text editor. The output should now read `"Net?"`.

---

## Lab 3: Binary Header Parsing in Python (Advanced)

### Goal
Write a Python script that parses raw network bytes (specifically an IPv4 header) using bitwise masks and shifts.

In networking, header fields are often smaller than a single byte. For example, in the IPv4 header:
*   **Version** is 4 bits.
*   **IHL (Header Length)** is 4 bits.
Together, they occupy the very first byte of the IP packet.

### Tasks
Create a Python script named `ip_parser.py`:

```python
import struct

# Simulated raw 20-byte IPv4 Header (represented in Hex)
# This packet was captured from a real network interface.
raw_ip_header = b'\x45\x00\x00\x28\x1c\x46\x40\x00\x40\x06\xb4\x0d\xc0\xa8\x01\x0a\xc0\xa8\x01\x01'

def parse_header(header_bytes):
    # Unpack the first 20 bytes of the IP header
    # Format string explanation:
    # > = Big-Endian (Network Byte Order)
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
    # High Nibble: shift right by 4 bits
    version = first_byte >> 4
    # Low Nibble: bitwise AND with 0x0F (binary 00001111)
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
```

Run the script. Analyze how the bit shift (`>> 4`) and bit mask (`& 0x0F`) split the first byte `0x45` into `4` (IPv4) and `5` (IHL).

---

## Lab 4: Manual Packet Byte Dissection (Expert)

### Goal
Examine a raw hex stream of an Ethernet frame and manually extract protocol values without using automated tools.

### Raw Hex Stream to Dissect
```
52 54 00 12 35 02 08 00 27 c9 12 d1 08 00 45 00 00 28 01 02 40 00 40 06 7c 4d 0a 00 02 0f 0a 00 02 02 00 50 01 bb 00 00 00 01 00 00 00 00 50 02 20 00 5f 11 00 00
```

### Reference Maps
*   **Ethernet Frame Header**:
    *   Bytes 0-5: Destination MAC Address (6 bytes)
    *   Bytes 6-11: Source MAC Address (6 bytes)
    *   Bytes 12-13: EtherType (2 bytes)
*   **IPv4 Header** (starts at Byte 14, assuming EtherType is `08 00`):
    *   Byte 14: Version & IHL (1 byte)
    *   Byte 22: TTL (1 byte, offset 8 from start of IP header)
    *   Byte 23: Protocol (1 byte, offset 9 from start of IP header)
    *   Bytes 26-29: Source IP Address (4 bytes)
    *   Bytes 30-33: Destination IP Address (4 bytes)
*   **TCP Header** (starts at Byte 34, assuming standard 20-byte IP header):
    *   Bytes 34-35: Source Port (2 bytes)
    *   Bytes 36-37: Destination Port (2 bytes)

### Tasks
Write down the answers to the following questions by parsing the Hex stream above:
1.  What is the **Destination MAC Address**?
2.  What is the **EtherType**?
3.  What is the value of the **TTL** field?
4.  What is the **Source IP Address** in dotted-decimal format?
5.  What is the **Destination Port** in decimal?

---

## Lab 5: Serialization Benchmark (Enterprise Level)

### Goal
Measure the transmission size and serialization CPU overhead of JSON vs. Protocol Buffers (Binary) to understand why enterprise architectures favor binary protocols.

### Tasks
1.  Install the Protocol Buffers compiler and Python packages (if using your local system; otherwise, review the code and output below).
2.  Review the comparison script:

```python
import time
import json
import struct

# Simulated payload
data = {
    "device_id": 41928,
    "temperature": 23.85,
    "status_flags": 0b10010011,
    "sensor_name": "ENV-TEMP-04"
}

# 1. JSON Serialization
def run_json():
    serialized = json.dumps(data).encode('utf-8')
    return serialized

# 2. Optimized Binary Serialization (C-struct representation)
# Format: >Hfd11s
# >   = Big Endian
# H   = 16-bit unsigned integer (device_id)
# f   = 32-bit float (temperature)
# B   = 8-bit unsigned char (status_flags)
# 11s = 11-byte string (sensor_name)
binary_format = ">HfB11s"

def run_binary():
    serialized = struct.pack(
        binary_format, 
        data["device_id"], 
        data["temperature"], 
        data["status_flags"], 
        data["sensor_name"].encode('utf-8')
    )
    return serialized

if __name__ == "__main__":
    # Test Size
    json_bytes = run_json()
    bin_bytes = run_binary()
    
    print(f"JSON Output Size: {len(json_bytes)} bytes")
    print(f"JSON Payload: {json_bytes}")
    print(f"Binary Output Size: {len(bin_bytes)} bytes")
    print(f"Binary Payload: {bin_bytes}")
    print(f"Bandwidth Savings: {((len(json_bytes) - len(bin_bytes)) / len(json_bytes)) * 100:.2f}%")
    
    # Test Serialization Speed (100,000 runs)
    t0 = time.time()
    for _ in range(100000):
        run_json()
    t_json = time.time() - t0
    
    t0 = time.time()
    for _ in range(100000):
        run_binary()
    t_bin = time.time() - t0
    
    print(f"\nTime to serialize 100,000 records:")
    print(f"JSON:   {t_json:.4f} seconds")
    print(f"Binary: {t_bin:.4f} seconds")
    print(f"Binary is {t_json / t_bin:.2f}x faster than JSON")
```

*Expected Outputs:*
*   JSON Size: ~78 bytes
*   Binary Size: 18 bytes
*   Bandwidth Savings: ~77%
*   Performance Speedup: Binary is typically 3x to 8x faster depending on system CPU.
