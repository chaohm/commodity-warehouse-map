"""
Quick-start example: generate an all-exchange warehouse map.

Run:
    python examples/basic_map.py
"""

from cwm import create_map

if __name__ == "__main__":
    print("Generating all-exchange warehouse map...")
    m = create_map(output="warehouse_map.html")
    print("✅ Map saved to warehouse_map.html — open it in your browser!")
