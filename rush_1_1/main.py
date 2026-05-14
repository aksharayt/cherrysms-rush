import sys
from rush import rush


if __name__ == "__main__":
    if len(sys.argv) == 3:
        try:
            x = int(sys.argv[1])
            y = int(sys.argv[2])
            rush(x, y)
        except ValueError:
            print("Usage: python main.py <width> <height>")
    else:
        print("Usage: python main.py <width> <height>")
        print("\nExamples:")
        print("  python main.py 5 3")
        print("  python main.py 1 1")