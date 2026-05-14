import sys

def rush(x, y):
    if x <= 0 or y <= 0:
        print("Invalid size", file=sys.stderr)
        return
    
    for row in range(1, y + 1):
        if row == 1 or row == y:
            if x == 1:
                print("B")
            elif x == 2:
                print("AC")
            else:
                print("A" + "B" * (x - 2) + "C")
        else:
            if x == 1:
                print("B")
            else:
                print("B" + " " * (x - 2) + "B")


if __name__ == "__main__":
    rush(5, 3)