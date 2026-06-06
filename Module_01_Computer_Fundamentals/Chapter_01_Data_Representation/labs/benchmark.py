# benchmark.py
import time
import json
import struct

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
# Format: >Hfd11s -> Big-Endian, 16-bit unsigned, float, 8-bit unsigned, 11-char string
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
    json_bytes = run_json()
    bin_bytes = run_binary()
    
    print("=== Serialization Benchmark Results ===")
    print(f"JSON Output Size: {len(json_bytes)} bytes")
    print(f"JSON Payload: {json_bytes.decode('utf-8')}")
    print(f"Binary Output Size: {len(bin_bytes)} bytes")
    print(f"Binary Payload: {bin_bytes}")
    print(f"Bandwidth Savings: {((len(json_bytes) - len(bin_bytes)) / len(json_bytes)) * 100:.2f}%")
    
    # Test Speed (100,000 runs)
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
