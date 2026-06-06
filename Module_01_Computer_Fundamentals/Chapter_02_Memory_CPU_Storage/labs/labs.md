# Module 1, Chapter 2 Labs: Memory, CPU, and Storage Architecture

This document outlines the hands-on lab exercises for Chapter 2. Complete them sequentially to gain a hardware-level understanding of computing resource limits.

---

## Lab 1: Thread Monitoring and CPU Affinity (Beginner)

### Goal
Observe active threads, CPU utilization, and configure CPU affinity (binding a process to a specific CPU core).

### Tasks

#### 1. Windows (PowerShell)
You can launch a process and bind it to a specific core using affinity bitmasks.
Each bit represents a CPU core:
*   Core 0 = `1` (binary `0001`)
*   Core 1 = `2` (binary `0010`)
*   Core 2 = `4` (binary `0100`)
*   Core 3 = `8` (binary `1000`)
*   Cores 0 & 1 = `3` (binary `0011`)

Let's launch notepad.exe and bind it strictly to Core 0:
```powershell
# Launch Notepad
$Process = Start-Process notepad.exe -PassThru

# Set affinity to Core 0 (Mask = 1)
$Process.ProcessorAffinity = 1

# Check current affinity
$Process.ProcessorAffinity
```

#### 2. Linux (Bash)
In Linux, we use `taskset` to manage CPU affinity:
```bash
# Launch a command and restrict it to CPU Core 0
taskset -c 0 ping 127.0.0.1 -c 10 &

# View the CPU affinity of an existing process (PID 1234)
taskset -p 1234
```

---

## Lab 2: Cache Locality & Stride Benchmarking (Intermediate)

### Goal
Demonstrate CPU cache line performance. We will compare sequential memory access (which benefits from L1/L2 cache pre-fetching) with strided memory access (which causes constant cache misses).

### Tasks
Create a Python script named `cache_locality.py` in your workspace:

```python
# cache_locality.py
import time
import array

# Create a large array of 32-bit integers (10 million elements, ~40 Megabytes)
# This size exceeds typical L2 cache sizes, forcing memory reads.
SIZE = 10_000_000
data = array.array('i', [1] * SIZE)

# 1. Sequential Access (Step size = 1)
# The CPU loads a 64-byte cache line (containing 16 integers).
# The next 15 reads hit L1 cache immediately.
def test_sequential():
    t0 = time.time()
    total = 0
    # Loop through the data sequentially
    for i in range(0, SIZE, 1):
        total += data[i]
    t_delta = time.time() - t0
    return t_delta, total

# 2. Strided Access (Step size = 64)
# The CPU loads a cache line, reads 1 integer, then jumps 64 elements (256 bytes),
# missing the cache line entirely. Every single read causes a cache miss.
def test_strided():
    t0 = time.time()
    total = 0
    # Loop using stride index to force cache misses
    # We do fewer loop iterations, but each read requires a RAM fetch.
    limit = SIZE - 64
    for i in range(0, limit, 64):
        total += data[i]
    t_delta = time.time() - t0
    return t_delta, total

if __name__ == "__main__":
    print("Running Cache Locality Test...")
    t_seq, sum_seq = test_sequential()
    t_stri, sum_stri = test_strided()
    
    # Calculate operations per second
    ops_seq = SIZE / t_seq
    ops_stri = (SIZE / 64) / t_stri
    
    print(f"\nSequential Access (Step 1):")
    print(f"  Time taken: {t_seq:.4f} seconds")
    print(f"  Iterations: {SIZE:,}")
    print(f"  Speed:      {ops_seq:,.2f} ops/sec")
    
    print(f"\nStrided Access (Step 64):")
    print(f"  Time taken: {t_stri:.4f} seconds")
    print(f"  Iterations: {SIZE // 64:,}")
    print(f"  Speed:      {ops_stri:,.2f} ops/sec")
    
    print(f"\nRatio (Sequential vs Strided operations speed):")
    print(f"  Sequential is {ops_seq / ops_stri:.2f}x faster per operation")
```

Run the script and examine the difference in processing rate. Sequential access should be significantly faster per read because of CPU cache hits.

---

## Lab 3: Sequential vs. Random Disk I/O (Advanced)

### Goal
Benchmark file storage reads to show why databases and log collectors (like syslog or Kafka) write data sequentially rather than randomly.

### Tasks
Create a Python script named `storage_benchmark.py`:

```python
# storage_benchmark.py
import os
import time
import random

FILE_NAME = "temp_io_test.bin"
BLOCK_SIZE = 4096  # 4 KB pages
BLOCKS_COUNT = 10000  # 40 MB file size
FILE_SIZE = BLOCK_SIZE * BLOCKS_COUNT

def create_temp_file():
    print("Generating temporary test file (40 MB)...")
    data = os.urandom(BLOCK_SIZE)
    with open(FILE_NAME, "wb") as f:
        for _ in range(BLOCKS_COUNT):
            f.write(data)

def test_sequential_read():
    t0 = time.time()
    with open(FILE_NAME, "rb") as f:
        while True:
            chunk = f.read(BLOCK_SIZE)
            if not chunk:
                break
    t_delta = time.time() - t0
    speed = (FILE_SIZE / 1024 / 1024) / t_delta
    print(f"Sequential Read Speed: {speed:.2f} MB/s (Time: {t_delta:.4f}s)")

def test_random_read():
    t0 = time.time()
    # Read blocks randomly using file seek operations
    offsets = list(range(BLOCKS_COUNT))
    random.shuffle(offsets)
    
    with open(FILE_NAME, "rb") as f:
        for offset in offsets:
            f.seek(offset * BLOCK_SIZE)
            chunk = f.read(BLOCK_SIZE)
            
    t_delta = time.time() - t0
    speed = (FILE_SIZE / 1024 / 1024) / t_delta
    print(f"Random Read Speed:     {speed:.2f} MB/s (Time: {t_delta:.4f}s)")

def cleanup():
    if os.path.exists(FILE_NAME):
        os.remove(FILE_NAME)
        print("Test file removed.")

if __name__ == "__main__":
    try:
        create_temp_file()
        test_sequential_read()
        test_random_read()
    finally:
        cleanup()
```

Run the script. Compare the transfer rates. Even on modern SSDs (which have no mechanical heads), sequential reads outperform random reads because of system controller pre-fetching.

---

## Lab 4: OS Memory Allocator Overhead (Expert)

### Goal
Profile memory allocation cycles to demonstrate how constantly allocating and freeing object memory inside high-throughput applications leads to OS heap locking and latency spikes.

### Tasks
Create a Python script named `allocator_profile.py`:

```python
# allocator_profile.py
import time

# 1. Unoptimized: Constant allocation and deallocation
# In this loop, Python must request allocation on the Heap, then clean it up later via GC.
def run_dynamic_alloc():
    t0 = time.time()
    for _ in range(5_000_000):
        # Allocating a new small dictionary every iteration
        obj = {"id": 1, "value": "status_ok"}
        del obj
    t_delta = time.time() - t0
    return t_delta

# 2. Optimized: Object reuse / Pre-allocated pool
# We instantiate a single object container and reuse it, avoiding Heap allocator overhead.
def run_reused_alloc():
    t0 = time.time()
    obj = {"id": 0, "value": ""}
    for i in range(5_000_000):
        # Mutating the pre-allocated object structure
        obj["id"] = 1
        obj["value"] = "status_ok"
    t_delta = time.time() - t0
    return t_delta

if __name__ == "__main__":
    print("Benchmarking Heap Allocator Overhead (5,000,000 iterations)...")
    t_dynamic = run_dynamic_alloc()
    t_reused = run_reused_alloc()
    
    print(f"Dynamic Allocation Time: {t_dynamic:.4f} seconds")
    print(f"Object Reuse Time:       {t_reused:.4f} seconds")
    print(f"Object reuse is {t_dynamic / t_reused:.2f}x faster than dynamic allocation")
```

Run the benchmark. Observe the significant overhead caused by the memory manager constantly mapping and releasing bytes.
