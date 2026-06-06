# patch.py
import os

file_path = "target.txt"
print(f"Reading original file bytes...")
with open(file_path, "rb") as f:
    orig = f.read()
print(f"Original content: {orig} (Hex: {orig.hex()})")

print("Modifying 4th byte (index 3) from '!' (0x21) to '?' (0x3f)...")
with open(file_path, "r+b") as f:
    f.seek(3)  # Move to the 4th byte
    f.write(b'\x3f')  # Write hex value 0x3F ('?')

with open(file_path, "rb") as f:
    new_content = f.read()
print(f"New content: {new_content} (Hex: {new_content.hex()})")
