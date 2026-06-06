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
