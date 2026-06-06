# Module 1, Chapter 1 Assessment: Data Representation

Complete this assessment to evaluate your understanding of Binary, Decimal, Hexadecimal, ASCII, Unicode, Bits, and Bytes.

---

## Part 1: Multiple Choice Questions (20 MCQs)

### 1. What is the maximum decimal value that can be represented by a single byte (8 bits)?
A) 127  
B) 128  
C) 255  
D) 256  

### 2. If a CPU is Little-Endian, in what order does it store the 32-bit hex value `0xAABBCCDD` in memory starting from address offset `0x00`?
A) `AA BB CC DD`  
B) `DD CC BB AA`  
C) `CC DD AA BB`  
D) `BB AA DD CC`  

### 3. Which of the following standard ports represents `0x0016` in hexadecimal?
A) Port 80 (HTTP)  
B) Port 443 (HTTPS)  
C) Port 22 (SSH)  
D) Port 53 (DNS)  

### 4. What is the Two's Complement representation of the decimal value `-1` as an 8-bit integer?
A) `10000001`  
B) `11111110`  
C) `11111111`  
D) `01111111`  

### 5. UTF-8 encodes standard ASCII characters (characters 0 to 127) using how many bytes?
A) 1 byte  
B) 2 bytes  
C) 3 bytes  
D) 4 bytes  

### 6. What function would a Linux C developer use to convert a 32-bit IP address from Host Byte Order to Network Byte Order?
A) `htons()`  
B) `ntohs()`  
C) `htonl()`  
D) `ntohl()`  

### 7. What happens when you add 1 to an unsigned 8-bit integer holding the value 255?
A) It overflows to 0  
B) It crashes the system with a hardware interrupt  
C) It remains at 255  
D) It expands to a 16-bit register automatically  

### 8. Which character set maps exactly to the first 128 values of UTF-8?
A) UTF-16  
B) ISO-8859-1  
C) ASCII  
D) EBCDIC  

### 9. A single hexadecimal digit represents how many bits?
A) 2 bits  
B) 4 bits  
C) 8 bits  
D) 16 bits  

### 10. Which protocol header field indicates that the payload inside an Ethernet frame is an IPv4 packet?
A) `0x0800`  
B) `0x86DD`  
C) `0x0806`  
D) `0x8100`  

### 11. In the first byte of an IPv4 header (`0x45`), what does the low nibble `5` represent?
A) IP version 5  
B) Total packet length of 500 bytes  
C) Internet Header Length of 5 words (20 bytes)  
D) Differentiated Services Code Point (DSCP) index  

### 12. If a network packet contains the bytes `0xE2 0x82 0xAC` as a payload, what character is represented in UTF-8?
A) Dollar sign ($)  
B) Euro sign (€)  
C) British Pound sign (£)  
D) Yen sign (¥)  

### 13. Which bit manipulation operator is used to isolate the lower 4 bits (low nibble) of a byte?
A) Shift right (`>> 4`)  
B) Bitwise OR with `0xF0`  
C) Bitwise AND with `0x0F`  
D) Bitwise XOR with `0xFF`  

### 14. What is the binary value of the decimal number 83?
A) `01010011`  
B) `01001101`  
C) `01100011`  
D) `10101100`  

### 15. What memory-mapping mechanism allows network interface cards (NICs) to write packets directly to host memory without CPU intervention?
A) Interrupt Service Routine (ISR)  
B) Direct Memory Access (DMA)  
C) SoftIRQ  
D) Memory Management Unit (MMU)  

### 16. What is the value of `0x5C` in Decimal?
A) 88  
B) 92  
C) 96  
D) 104  

### 17. Why do binary serialization formats like Protocol Buffers consume less CPU than JSON formats?
A) They use gzip compression by default  
B) They do not require converting text string characters back into native CPU binary types  
C) They run on GPU processors instead of CPU cores  
D) They bypass the transport layer of the OSI model  

### 18. What is the sign bit value (MSB) for all negative numbers in Two's Complement?
A) `0`  
B) `1`  
C) It depends on the size of the integer  
D) Positive/negative states alternate between 0 and 1  

### 19. How many unique combinations can be represented by 12 bits?
A) 1024  
B) 2048  
C) 4096  
D) 8192  

### 20. What error detection check does a NIC perform to ensure bits were not corrupted during physical transmission?
A) Parity Bit validation  
B) Frame Check Sequence (FCS) CRC-32 verification  
C) IP checksum calculation  
D) TCP sequence number validation  

---

## Part 2: Scenario Questions (10 Questions)

1.  **Scenario**: A web API returns a user's balance as a JSON string: `"balance": 1000.50`. Explain the difference in bandwidth utilization if this same balance was sent as an IEEE 754 double-precision float in a binary frame.
2.  **Scenario**: You capture a frame in Wireshark. The destination IP address is listed in the hex view as `C0 A8 01 05`. Convert these bytes to standard dotted-decimal IP format.
3.  **Scenario**: An application running on an x86 server needs to write a 16-bit packet length field `1000` (decimal) to a raw network socket. Detail the exact host representation and the network representation of this value.
4.  **Scenario**: An enterprise server is experiencing high CPU usage under heavy network load. The network analyst determines that the issue is due to "interrupt storms" from the NIC. Explain what this means at the byte/register level.
5.  **Scenario**: A database table uses a column of type `TINYINT UNSIGNED` to store user ages. A bug in the signup script allows a user to register with an age of `-1`. Explain what value gets written to the database.
6.  **Scenario**: A legacy mainframe sends ASCII-encoded EBCDIC files to a modern web application server. What must the web server do to display these files correctly in a UTF-8 web portal?
7.  **Scenario**: An IoT sensor transmits a status code of 12 (decimal) using a single 8-bit byte. If the sensor experiences a cosmic-ray induced single-event upset that flips the 6th bit (bit index 5, 0-indexed from right), what status code does the server receive?
8.  **Scenario**: Two databases exchange integer keys. Database A uses Big-Endian architecture (e.g. SPARC CPU) and Database B uses Little-Endian architecture (x86 CPU). If a programmer writes raw database records directly to the socket without serialization, what happens to key `258` (decimal) when it reaches Database B?
9.  **Scenario**: An application checks packet validity by checking if the packet size matches a signed 16-bit integer field in the header. If an attacker crafts a malicious packet with a size field of `-32768`, how might this lead to memory corruption?
10. **Scenario**: You are developing a custom routing protocol. You need to pack three fields into a single byte of memory: a 2-bit priority level, a 1-bit warning flag, and a 5-bit hop counter. Write the bitmask and shift layout for this byte.

---

## Part 3: Troubleshooting Questions (5 Questions)

1.  **Troubleshooting Incident**: A programmer writes a TCP client program in C. They set the server port destination using the code `addr.sin_port = 80;` instead of `addr.sin_port = htons(80);`. When they run the program, the connection fails. A packet capture shows the destination port is set to `20480` in the packet headers. Explain how `80` became `20480`.
2.  **Troubleshooting Incident**: A text parsing tool reads file payloads. It crashes with an `InvalidByteException` when reading a text file containing the characters `Gaurav Siñgh`. The system logs indicate the crash happened at the byte values `C3 B1`. What is the root cause?
3.  **Troubleshooting Incident**: A developer is testing a custom UDP packet receiver. The program prints the correct source IP address, but the packet length field is constantly displayed as a huge number (e.g., `40960` bytes when the packet is actually only `10` bytes). Suggest the line of code needed to fix this issue.
4.  **Troubleshooting Incident**: An older embedded gateway communicates with a SCADA system using a binary protocol. Every 10th packet displays gibberish values for temperature fields. The diagnostic logs show `Framing alignment error`. Explain this error in terms of byte boundaries.
5.  **Troubleshooting Incident**: A high-volume logging database starts losing logs exactly after reaching `2,147,483,647` entries. The database disk is not full, and CPU usage is normal. What data representation issue is causing this failure?

---

## Part 4: Design Questions (2 Questions)

1.  **Design Task (Compact Telemetry)**: Design a custom binary telemetry header for a space probe. The header must transmit:
    *   Sensor ID (0 to 1023)
    *   System Temperature (-50°C to +150°C, integer precision)
    *   Battery Voltage (0.0 to 15.0 Volts, precision to 0.1V)
    *   Error Flag (True/False)
    
    Optimize the layout to fit in the minimum possible number of bits. Draw the bit layout chart.
2.  **Design Task (JSON vs Binary)**: You are the Lead Architect for a smart grid metering company. The grid has 10 million smart meters, each transmitting consumption metrics every 15 seconds. Design the serialization protocol (JSON vs Protobuf/Binary) for the WAN uplink, justifying your choice with bandwidth, CPU power consumption, and network congestion calculations.

---

## Part 5: Practical Lab Test

### Objective
Write a Python script `binary_modifier.py` that takes a binary packet containing a 4-byte IPv4 address in Network Byte Order, converts it to Little-Endian Host Byte Order, prints it in dotted-decimal format, changes the last octet to `254`, and outputs the new packet in Network Byte Order.

*   Input binary stream representing IP: `\xc0\xa8\x01\x0f` (192.168.1.15)
*   Output binary stream should represent: `192.168.1.254`

---

## Part 6: Viva Questions (Oral Examination Prep)

1.  *Why is hexadecimal, rather than octal or binary, the preferred format for raw packet dumps in Wireshark?*
2.  *If you receive a packet where a 16-bit integer field is set to `0xFFFF`, what is its value if interpreted as (a) an unsigned integer, and (b) a signed Two's Complement integer?*
3.  *How does the OS kernel net subsystem know where one packet ends and another begins when parsing byte streams from a stream-oriented protocol like TCP?*
