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
