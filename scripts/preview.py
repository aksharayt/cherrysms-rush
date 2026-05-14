import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from rush_1_1.rush import rush as rush1_1
from rush_1_2.rush import rush as rush1_2
from rush_1_3.rush import rush as rush1_3
from rush_1_4.rush import rush as rush1_4
from rush_1_5.rush import rush as rush1_5

def show_pattern(name, func, x, y):
    print(f"\n")
    print(f"  {name}")
    print(f"")
    print(f"rush({x}, {y})\n")
    func(x, y)

print("\n")
print("  CHERRYSMS RUSH PROJECT - PREVIEW")
print("\n")

print("\n5x3 patterns:")
show_pattern("RUSH 1-1", rush1_1, 5, 3)
show_pattern("RUSH 1-2", rush1_2, 5, 3)
show_pattern("RUSH 1-3", rush1_3, 5, 3)
show_pattern("RUSH 1-4", rush1_4, 5, 3)
show_pattern("RUSH 1-5", rush1_5, 5, 3)

print("\n1x1 patterns:")
for i, func in enumerate([rush1_1, rush1_2, rush1_3, rush1_4, rush1_5], 1):
    print(f"Rush 1-{i}: ", end="")
    func(1, 1)