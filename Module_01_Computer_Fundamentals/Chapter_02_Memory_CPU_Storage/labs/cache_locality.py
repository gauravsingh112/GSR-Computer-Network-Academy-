# cache_locality.py
import time
import array

SIZE = 10_000_000
data = array.array('i', [1] * SIZE)

def test_sequential():
    t0 = time.time()
    total = 0
    for i in range(0, SIZE, 1):
        total += data[i]
    t_delta = time.time() - t0
    return t_delta, total

def test_strided():
    t0 = time.time()
    total = 0
    limit = SIZE - 64
    for i in range(0, limit, 64):
        total += data[i]
    t_delta = time.time() - t0
    return t_delta, total

if __name__ == "__main__":
    print("Running Cache Locality Test...")
    t_seq, sum_seq = test_sequential()
    t_stri, sum_stri = test_strided()
    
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
