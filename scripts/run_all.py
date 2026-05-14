import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from rush_1_1.rush import rush as rush1_1
from rush_1_2.rush import rush as rush1_2
from rush_1_3.rush import rush as rush1_3
from rush_1_4.rush import rush as rush1_4
from rush_1_5.rush import rush as rush1_5

functions = {
    1: rush1_1,
    2: rush1_2,
    3: rush1_3,
    4: rush1_4,
    5: rush1_5,
}

if len(sys.argv) != 4:
    print("Usage: python scripts/run_all.py <assignment> <width> <height>")
    sys.exit(1)

try:
    assignment = int(sys.argv[1])
    width = int(sys.argv[2])
    height = int(sys.argv[3])
except ValueError:
    print("Error: All arguments must be integers")
    sys.exit(1)

if assignment not in functions:
    print(f"Error: Assignment must be 1-5")
    sys.exit(1)

print(f"rush({width}, {height})\n")
functions[assignment](width, height)