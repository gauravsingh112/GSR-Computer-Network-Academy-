# Module 1, Chapter 3: Assessment — OS Networking Basics

This assessment evaluates your knowledge of operating system networking internals, socket APIs, packet queues, and performance diagnostics.

---

## Part 1: Multiple Choice Questions (20 MCQs)

1. **Which system call is responsible for assigning a local IP address and port number to a socket file descriptor?**
   * A) `socket()`
   * B) `bind()`
   * C) `listen()`
   * D) `connect()`
   * *Correct Answer: B*

2. **Which field in `struct sk_buff` points to the start of the active packet payload data and shifts forward during header decapsulation?**
   * A) `head`
   * B) `data`
   * C) `tail`
   * D) `end`
   * *Correct Answer: B*

3. **What is the default behavior of `accept()` on a standard blocking TCP socket when no pending connections are in the accept queue?**
   * A) Returns `-1` with `EWOULDBLOCK`
   * B) Retries connection indefinitely in user space
   * C) Blocks execution of the thread until a client connection completes the handshake
   * D) Closes the listening socket file descriptor
   * *Correct Answer: C*

4. **In which TCP socket state is a connection after the server receives a SYN and responds with a SYN-ACK, but before the client responds with the final ACK?**
   * A) `LISTEN`
   * B) `SYN_SENT`
   * C) `SYN_RECEIVED`
   * D) `ESTABLISHED`
   * *Correct Answer: C*

5. **Which socket option allows multiple active processes to bind to the exact same local IP and port number without contention?**
   * A) `SO_REUSEADDR`
   * B) `SO_REUSEPORT`
   * C) `SO_KEEPALIVE`
   * D) `TCP_NODELAY`
   * *Correct Answer: B*

6. **What is the primary benefit of the Linux NAPI (New API) framework during packet reception under heavy traffic load?**
   * A) Eliminates routing table lookups
   * B) Avoids context switching by processing packets inside user space
   * C) Prevents interrupt storms by disabling hardware interrupts and using a driver-level polling loop
   * D) Forces the CPU to bypass the IP layer and send frames directly to TCP sockets
   * *Correct Answer: C*

7. **How does Nagle's algorithm optimize TCP network usage?**
   * A) By dropping packets when the receive queue is full
   * B) By merging small outgoing TCP packets to prevent the transmission of tiny frames
   * C) By increasing the TCP receive window size
   * D) By bypassing the kernel page cache during `sendfile()` calls
   * *Correct Answer: B*

8. **Which Netfilter hook handles packets destined for local processes on the system?**
   * A) `NF_INET_PRE_ROUTING`
   * B) `NF_INET_LOCAL_IN`
   * C) `NF_INET_FORWARD`
   * D) `NF_INET_LOCAL_OUT`
   * *Correct Answer: B*

9. **What does `epoll` maintain in the kernel to track which file descriptors are monitored?**
   * A) A simple linear array of file descriptor indices
   * B) A hash table of active connections
   * C) A red-black tree
   * D) A circular FIFO buffer
   * *Correct Answer: C*

10. **Which system call provides a zero-copy mechanism to transfer data from a file descriptor directly to a socket without copying data to user space?**
    * A) `read()`
    * B) `write()`
    * C) `sendfile()`
    * D) `ioctl()`
    * *Correct Answer: C*

11. **What is the state of a TCP socket that has initiated an active close and received an ACK for its FIN, but is still waiting for the remote peer's FIN?**
    * A) `FIN_WAIT_1`
    * B) `FIN_WAIT_2`
    * C) `CLOSE_WAIT`
    * D) `LAST_ACK`
    * *Correct Answer: B*

12. **Which capability is required in Linux to create a raw socket (`SOCK_RAW`)?**
    * A) `CAP_SYS_ADMIN`
    * B) `CAP_NET_ADMIN`
    * C) `CAP_NET_RAW`
    * D) `CAP_SYS_RAWIO`
    * *Correct Answer: C*

13. **How long does a socket typically remain in the `TIME_WAIT` state?**
    * A) 5 seconds
    * B) 30 seconds
    * C) 2 × MSL (Maximum Segment Lifetime), usually 60 seconds
    * D) Until the application calls `close()`
    * *Correct Answer: C*

14. **What is the main bottleneck solved by Receive Side Scaling (RSS)?**
    * A) Low RAM speed during DMA transfers
    * B) Single-core CPU saturation during interrupt handling of high traffic
    * C) Slow disk read times during file transfers
    * D) NAT routing table lookup delays
    * *Correct Answer: B*

15. **Which command is the modern Linux replacement for `netstat` to view socket statistics?**
    * A) `ss`
    * B) `ip link`
    * C) `route -n`
    * D) `lsof`
    * *Correct Answer: A*

16. **What does a full Accept Queue (`somaxconn` limit exceeded) cause the kernel to do to new incoming TCP connections?**
    * A) Send a FIN packet to terminate them
    * B) Drop incoming SYN/ACK packets, or send a RST packet (depending on configuration)
    * C) Automatically allocate more DRAM to expand the queue
    * D) Route the connections to a random UDP socket
    * *Correct Answer: B*

17. **What is the size of the kernel-internal buffer returned when a socket is matched with zero-copy header processing?**
    * A) Exactly 1500 bytes (MTU size)
    * B) The size is variable as `sk_buff` allocates headroom and tailroom around packet data
    * C) Fixed at 4096 bytes (standard page size)
    * D) 64 bytes (cache line size)
    * *Correct Answer: B*

18. **Which Netfilter hook is executed first when a packet is received from the device driver?**
    * A) `NF_INET_LOCAL_IN`
    * B) `NF_INET_PRE_ROUTING`
    * C) `NF_INET_FORWARD`
    * D) `NF_INET_POST_ROUTING`
    * *Correct Answer: B*

19. **What does the `SO_REUSEADDR` socket option primarily allow?**
    * A) Binding multiple sockets to the exact same port concurrently for load balancing
    * B) Immediate binding to a port that is currently in a `TIME_WAIT` state
    * C) Setting the socket buffer sizes dynamically
    * D) Bypassing the local loopback interface
    * *Correct Answer: B*

20. **Why are SYN Cookies considered stateless?**
    * A) They don't use the IP protocol
    * B) The server does not allocate memory resources or save connection state for the half-open connection
    * C) They prevent TCP window scaling
    * D) They run entirely in the physical layer of the NIC
    * *Correct Answer: B*

---

## Part 2: Scenario Questions (10 Questions)

1. **What happens if an application calls `send()` on a TCP socket with the `MSG_DONTWAIT` flag, but the kernel's transmit buffer is currently full?**
   * *Answer:* The call will return `-1` immediately, setting `errno` to `EAGAIN` or `EWOULDBLOCK`, instead of blocking the application thread.

2. **Why does an application running on an Intel x86 CPU need to convert a port integer from Host Byte Order to Network Byte Order before passing it to `connect()`?**
   * *Answer:* Intel x86 is Little-Endian, but the internet protocol stack specifies Big-Endian (Network Byte Order). Without conversion using `htons()`, the bytes are sent swapped (e.g., port 80 = `0x0050` sent as `0x5000` = port 20480), leading to connection failures.

3. **Under what condition does a TCP socket enter the `CLOSE_WAIT` state, and what is required to exit it?**
   * *Answer:* A socket enters `CLOSE_WAIT` when the remote peer initiates a close and sends a FIN, which is acknowledged by the local kernel. To exit this state, the local application must explicitly close its end of the socket by calling `close()`.

4. **Why is it critical that worker threads in a high-throughput network application on a multi-socket server are pinned to the same NUMA node as the NIC handling the interrupts?**
   * *Answer:* Pinning threads ensures that packet processing occurs on CPU cores that have direct, low-latency access to the RAM slots where the NIC is writing packet descriptors via DMA, avoiding slow memory transfers across the CPU interconnect.

5. **How does Nagle's algorithm interact with TCP Delayed Acknowledgement to cause latency issues (the "Nagle/Delayed ACK clash")?**
   * *Answer:* Nagle's algorithm prevents sending small packets if there is unacknowledged data. If the receiver uses delayed ACKs (waiting up to 500ms to send an ACK in hopes of piggybacking data), the connection stalls: the sender waits for the ACK, and the receiver waits for more data before sending the ACK.

6. **What is the role of the `IP_HDRINCL` socket option on a raw socket?**
   * *Answer:* When `IP_HDRINCL` (IP Header Included) is enabled on a `SOCK_RAW` socket, it tells the kernel that the application is providing its own IP header. The kernel will not prepend an IP header to the data passed to `send()`.

7. **How does a Linux Network Namespace isolate networking resources?**
   * *Answer:* It provides an isolated copy of the network stack, including private routing tables, firewall rules (iptables), network interface lists, and socket tables, enabling virtual containers (like Docker) to run on the same host without port conflicts.

8. **If a socket has `SO_RCVBUF` set to 65536, what does this represent, and what happens to incoming packets if this buffer becomes full?**
   * *Answer:* It represents the maximum size in bytes of the kernel receive buffer allocated for that socket. If it fills up, the TCP receiver advertises a Window size of 0, forcing the sender to halt transmission.

9. **What occurs when an application calls `close()` on a TCP socket while there is still unread data in the socket's receive buffer?**
   * *Answer:* The TCP stack will abort the connection immediately and send a `RST` (Reset) packet to the remote peer, rather than performing the standard graceful 4-way FIN/ACK teardown.

10. **Explain why a routing lookup is performed on the transmit path before a packet is packetized into an IP header in the kernel.**
    * *Answer:* The routing lookup is necessary to determine the outgoing interface (device pointer) and the next-hop gateway. This determines MTU limits for IP fragmentation, source IP selection (if unbound), and neighbor MAC resolution (ARP).

---

## Part 3: Troubleshooting Incidents (5 Scenarios)

### Incident 1: Intermittent Connection Dropping on 40G NIC
* **Scenario:** A server handling 40 Gbps of traffic is experiencing packet drops at the driver level. Performance tools show Core 0 is at 100% utilization while Cores 1-15 are idle.
* **Diagnosis:** Check `/proc/interrupts` to see if NIC queue interrupts are routed only to Core 0. Check RSS settings.
* **Resolution:** Enable RSS (Receive Side Scaling) and configure the `irqbalance` daemon or manually configure `/proc/irq/*/smp_affinity` to bind different NIC queues to different CPU cores.

### Incident 2: "Address already in use" Error on Restart
* **Scenario:** A TCP server crashed. When attempting to restart the server immediately, it fails to start with the error `OSError: [Errno 98] Address already in use`.
* **Diagnosis:** The socket is currently in the `TIME_WAIT` state, preventing other applications from binding to the same port.
* **Resolution:** Enable `SO_REUSEADDR` in the server application code using `setsockopt()` before calling `bind()`.

### Incident 3: High Latency for Real-time Game Server
* **Scenario:** A multi-player real-time game server built on TCP is experiencing command delivery delays of 40ms to 200ms.
* **Diagnosis:** The TCP connection has Nagle's algorithm enabled by default, queuing small game updates until an ACK is received.
* **Resolution:** Disable Nagle's algorithm by setting `TCP_NODELAY` on the socket:
  ```python
  client_socket.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
  ```

### Incident 4: Port Scan Flooding system logs
* **Scenario:** System logs are filling up with `nf_conntrack: table full, dropping packet` errors. The server has ceased handling external traffic.
* **Diagnosis:** A SYN port scan has saturated the Netfilter connection tracking table (`nf_conntrack`), causing the kernel to drop all incoming packets.
* **Resolution:** Increase `net.netfilter.nf_conntrack_max` in sysctl, or add a raw iptables rule to bypass connection tracking (`NOTRACK`) for high-volume endpoints:
  ```bash
  iptables -t raw -A PREROUTING -p tcp --dport 80 -j NOTRACK
  ```

### Incident 5: Mysterious Connection Reset (TIME_WAIT Assassination)
* **Scenario:** Long-lived connection ports are experiencing sudden abortive terminations. A packet capture reveals incoming packet sequences with stale timestamps matching previous connections.
* **Diagnosis:** A socket in `TIME_WAIT` was terminated because a delayed segment from an older connection arrived with an out-of-order sequence number, or a client initiated a new connection using the same 4-tuple before the old connection expired.
* **Resolution:** Ensure `sysctl net.ipv4.tcp_rfc1337` is set to `1` (enabling protection against TIME_WAIT assassination) and verify NTP clocks are synced to prevent timestamp skew issues.

---

## Part 4: Design Questions (2 Questions)

### 1. Design a High-Concurrency TCP Echo Server
* **Requirements:** Support 50,000 concurrent client connections with sub-millisecond response times.
* **Key Components:**
  * Use an event-driven loop powered by `epoll` in edge-triggered mode.
  * Implement a thread pool of worker threads to process echo payloads without blocking the main event loop thread.
  * Use non-blocking sockets (`O_NONBLOCK`) to prevent syscall blockages.
  * Set `SO_REUSEPORT` to run multiple instances of the server pinned to separate CPU cores (avoiding thundering-herd issues on `accept()`).

### 2. Design a Kernel Bypass NIC Architecture
* **Requirements:** Receive and transmit packet flows at 100 Gbps with line-rate processing.
* **Key Components:**
  * Implement a user space driver framework (similar to DPDK) to read from and write to the NIC descriptor ring buffer directly.
  * Map NIC memory registers into the process address space using `mmap()` to avoid copying data from kernel space to user space.
  * Dedicate CPU cores in a tight busy-poll loop to fetch frames, avoiding hardware interrupt overhead entirely.
  * Implement huge pages (2MB or 1GB size) to reduce TLB cache misses during packet processing.

---

## Part 5: Practical Lab Test

### Objective
Write a Python command-line utility that performs a DNS resolution for an A record by sending a raw UDP packet to DNS server `8.8.8.8` on port 53. The script must build the DNS query header using the `struct` module, handle socket timeouts gracefully, and extract the IP address from the final answer section.

---

## Part 6: Viva (Oral Examination)

1. **Why is the packet data pointer in `struct sk_buff` shifted rather than copying memory when moving a packet from the Ethernet layer to the IP layer?**
2. **Explain the thundering herd problem as it relates to multiple processes listening on the same port without `SO_REUSEPORT`.**
3. **Under what traffic condition is polling a NIC queue more CPU-efficient than handling hardware interrupts, and why?**
