import os
import sys
from pathlib import Path

print("--- SENTINEL PATH DEBUGGER ---")
print(f"Current Work Dir: {os.getcwd()}")
print(f"Python Executable: {sys.executable}")

# Check for src folder
src_path = Path("src/core/hygiene.py")
if src_path.exists():
    print(f"✅ FOUND: {src_path}")
else:
    print(f"❌ MISSING: {src_path}")
    print("Available in current folder:", os.listdir("."))

# Check for __init__ files
init1 = Path("src/__init__.py").exists()
init2 = Path("src/core/__init__.py").exists()
print(f"__init__ in src: {init1}")
print(f"__init__ in src/core: {init2}")