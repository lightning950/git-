import os
# bsuduhduh
path = 'C:\Himachal'  # e.g., '.' for current directory
try:
    entries = os.listdir(path)
    print("Directory contents:")
    for name in entries:
        print(name)
except (FileNotFoundError, PermissionError) as e:
    print(f"Error accessing {path}: {e}")
