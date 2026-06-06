# Module 1, Chapter 2 Assessment: Memory, CPU, and Storage Architecture

Complete this assessment to evaluate your understanding of CPU registers, caches, RAM, storage, virtual memory, and hardware bottlenecks.

---

## Part 1: Multiple Choice Questions (20 MCQs)

### 1. Which CPU cache tier is typically the smallest and fastest?
A) L1 Cache  
B) L2 Cache  
C) L3 Cache  
D) System RAM  

### 2. What is the standard size of a CPU cache line in most modern processor architectures?
A) 8 bytes  
B) 32 bytes  
C) 64 bytes  
D) 4096 bytes  

### 3. Which type of memory requires constant electrical refreshing to prevent data loss?
A) SRAM  
B) DRAM  
C) NVMe  
D) EEPROM  

### 4. What is the role of the Instruction Pointer (RIP/EIP) register in a CPU?
A) It holds the result of the last arithmetic calculation  
B) It stores the memory address of the next instruction to execute  
C) It manages virtual memory translations  
D) It routes network packets to the network card buffer  

### 5. What hardware component translates virtual memory addresses to physical RAM addresses?
A) ALU  
B) DMA Controller  
C) MMU  
D) Southbridge  

### 6. What circular memory buffer structure is shared between the network card driver and the NIC to handle packet pointers?
A) Page Table  
B) L3 Cache  
C) Ring Buffer  
D) Swap Space  

### 7. What is NVMe designed to connect directly to for maximum I/O performance?
A) SATA Bus  
B) USB Controller  
C) PCIe Lanes  
D) Front Side Bus  

### 8. Which CPU execution feature guesses the path of an "if-statement" to keep the instruction pipeline full?
A) Context Switching  
B) Speculative Execution  
C) Hyper-Threading  
D) Direct Memory Access  

### 9. What is the latency time associated with fetching data from L1 Cache?
A) ~0.5 to 1 nanosecond  
B) ~50 to 100 nanoseconds  
C) ~10 microseconds  
D) ~5 milliseconds  

### 10. When two threads on separate CPU cores write to independent variables that reside on the same cache line, what bottleneck occurs?
A) Pipeline Stall  
B) Page Fault  
C) Cache Line Bouncing (False Sharing)  
D) Page Thrashing  

### 11. Which instruction phase in a CPU pipeline is responsible for running the calculation inside the ALU?
A) Fetch  
B) Decode  
C) Execute  
D) Write-Back  

### 12. What does a page fault indicate?
A) A physical hardware error in RAM  
B) A requested virtual memory page is not loaded in physical RAM  
C) The CPU cache has experienced a write-back failure  
D) A packet checksum validation failed in the NIC  

### 13. How does the DPDK (Data Plane Development Kit) framework increase packet processing speed?
A) By overclocking the CPU core frequency  
B) By bypassing the OS kernel and pulling packets directly from the NIC ring buffer to user space  
C) By compressing packets using hardware gzip units  
D) By storing packets strictly in the L1 Cache  

### 14. What occurs during a context switch?
A) The CPU temperature drops due to idle cycles  
B) The operating system saves register states of the active thread and loads states of a new thread  
C) The storage controller moves data from HDD to SSD  
D) The network card changes its MAC address dynamically  

### 15. What memory architecture makes RAM access speed dependent on which CPU socket allocates the memory address?
A) UMA (Uniform Memory Access)  
B) NUMA (Non-Uniform Memory Access)  
C) RAID  
D) Virtual Memory  

### 16. What hardware exploit leverages speculative execution side-channels to read kernel memory space?
A) Rowhammer  
B) Spectre  
C) Buffer Overflow  
D) SQL Injection  

### 17. How many commands can a standard SATA queue handle under the AHCI protocol?
A) 32  
B) 256  
C) 4096  
D) 64,000  

### 18. Why does SRAM consume more silicon area than DRAM?
A) It uses magnetic storage cells  
B) It requires up to 6 transistors per bit, compared to DRAM's 1 transistor and 1 capacitor  
C) It contains built-in cooling fins  
D) It must interface with the PCIe bus directly  

### 19. What does the TLB (Translation Lookaside Buffer) cache?
A) Disk sectors  
B) Decoded instructions  
C) Virtual-to-physical address translations  
D) Ethernet frames  

### 20. What is the performance cost of a pipeline flush?
A) The CPU shuts down to prevent overheating  
B) The CPU must discard speculatively calculated results and restart the instruction stream, wasting clock cycles  
C) The memory controller refreshes the DRAM rows  
D) The storage drive experiences write amplification  

---

## Part 2: Scenario Questions (10 Questions)

1.  **Scenario**: A high-throughput database experiences massive latency spikes. Analysis shows the database is using 99% of physical memory and the storage disk is constantly reading/writing to a file called `pagefile.sys` (Windows) or `/dev/swap` (Linux). Explain what is happening at the memory and OS level.
2.  **Scenario**: An engineer runs a packet capture tool on a CPU core that also runs a critical web server application. What performance penalty does the web server experience at the CPU thread scheduling level?
3.  **Scenario**: An enterprise server motherboard has two AMD EPYC sockets. CPU Socket 0 executes a packet-routing thread. The packet memory buffer is allocated in RAM slots connected to CPU Socket 1. Describe the path the data must take and the performance implications.
4.  **Scenario**: Explain how writing an array-searching algorithm using sequential indices (e.g. index 0, 1, 2, 3) yields higher performance than searching in random index patterns (e.g. index 500, 2, 9000, 41) even if the total number of searches is identical.
5.  **Scenario**: A software application constantly instantiates and destroys thread objects rather than using a Thread Pool. Explain the register and CPU cycle overhead associated with this design choice.
6.  **Scenario**: A hardware designer decides to double the CPU L1 cache size. While this improves hit rates, it also increases latency and cost. Explain why L1 cache cannot be scaled to gigabyte capacities.
7.  **Scenario**: A network appliance reads 60-byte network frames. The developer aligns the frame buffer struct to start exactly at a 64-byte cache line boundary. Explain the spatial locality benefit when the CPU reads the destination port at byte offset 36.
8.  **Scenario**: A security audit flags a virtual machine host server as vulnerable to Spectre. What does this mean for the security of separate virtual machines running on the same physical CPU?
9.  **Scenario**: You compare the throughput of a log-writing script on a SATA SSD and an NVMe SSD. The file writes are done in 4 KB blocks sequentially. Why does the NVMe SSD perform so much faster, at the bus and channel level?
10. **Scenario**: An application frequently runs bitwise logic operations on raw byte arrays. Which internal CPU component executes these operations, and how fast (in clock cycles) are they typically completed?

---

## Part 3: Troubleshooting Questions (5 Questions)

1.  **Troubleshooting Incident**: A high-performance C++ packet analyzer runs on 4 threads across 4 CPU cores. Profiling shows high CPU usage, but poor packet processing throughput. The profiling tool highlights `MESI Cache Invalidation` events originating from a shared statistics struct. What is the diagnosis and how do you fix it?
2.  **Troubleshooting Incident**: A server running a web application suddenly freezes. The system logs show `Out of Memory (OOM) Killer` terminated the process. The developer insists they verified the memory usage was low during testing. What memory issue did they miss, and how would you verify it?
3.  **Troubleshooting Incident**: A storage drive configured for syslog storage shows a write-amplification factor of 12.0 (meaning for every 1 GB of data written by the OS, 12 GB is physically written to the flash cells). The SSD is wearing out rapidly. What storage architecture feature is misconfigured?
4.  **Troubleshooting Incident**: An engineer notices that binding a network routing process to CPU Core 0 using affinity commands suddenly drops processing latency by 35%. Why does binding a process to a single CPU core improve execution latency?
5.  **Troubleshooting Incident**: A Linux server experiences high network latency. The `vmstat` command shows that `cs` (context switches per second) is exceeding 500,000. CPU load is high, but network bandwidth is low. What is the root cause?

---

## Part 4: Design Questions (2 Questions)

1.  **Design Task (Cache-Aligned Network Struct)**: You are designing a packet metadata struct in C for a 100 Gbps network probe. The struct must store:
    *   `src_ip` (32 bits)
    *   `dest_ip` (32 bits)
    *   `src_port` (16 bits)
    *   `dest_port` (16 bits)
    *   `timestamp` (64 bits)
    *   `packet_count` (64 bits)
    *   `byte_count` (64 bits)
    *   `interface_id` (8 bits)
    
    Rearrange and pad these fields so that:
    1.  The struct fits within a single 64-byte cache line.
    2.  Fields are memory-aligned (e.g., 64-bit variables are at addresses divisible by 8, 32-bit variables by 4) to prevent the CPU from executing double-memory fetches for misaligned data.
2.  **Design Task (NUMA Network Application)**: Design the architecture for a multi-threaded soft-router running on a server with 2 CPU Sockets (24 cores each) and 4 network cards (NICs). Explain how you will map the threads, memory allocations, and interrupts across the sockets to ensure packet processing happens strictly local to each NUMA node.

---

## Part 5: Practical Lab Test

### Objective
Write a Python script `locality_optimizer.py` that generates a large list of coordinates (tuples of x, y, z floats) and compares the speed of calculating Euclidean distances when the coordinates are stored sequentially in memory (using contiguous arrays or lists) versus when they are stored in random, fragmented heap locations (simulated by using nested dictionary objects or class instances with references). 

Measure and print the performance execution ratio.

---

## Part 6: Viva Questions (Oral Examination Prep)

1.  *Explain the electrical and physical construction differences between SRAM and DRAM, and why we cannot build a PC with only SRAM.*
2.  *What is DMA, and how does it prevent the CPU from becoming a bottleneck during packet reception?*
3.  *What is cache coherency, and why does cache line bouncing happen in multi-core network processing applications?*
