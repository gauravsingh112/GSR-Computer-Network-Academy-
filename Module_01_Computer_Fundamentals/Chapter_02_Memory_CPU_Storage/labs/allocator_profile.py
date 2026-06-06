# allocator_profile.py
import time

def run_dynamic_alloc():
    t0 = time.time()
    for _ in range(5_000_000):
        obj = {"id": 1, "value": "status_ok"}
        del obj
    t_delta = time.time() - t0
    return t_delta

def run_reused_alloc():
    t0 = time.time()
    obj = {"id": 0, "value": ""}
    for i in range(5_000_000):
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
