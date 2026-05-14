import sys

def rush(x, y):
    if x <= 0 or y <= 0:
        print("Invalid size", file=sys.stderr)
        return
    
    for row in range(1, y + 1):
        if row == 1:
            if x == 1:
                print("*")
            elif x == 2:
                print("/\\")
            else:
                print("/" + "*" * (x - 2) + "\\")
        elif row == y:
            if x == 1:
                print("*")
            elif x == 2:
                print("\\/")
            else:
                print("\\" + "*" * (x - 2) + "/")
        else:
            if x == 1:
                print("*")
            else:
                print("*" + " " * (x - 2) + "*")


if __name__ == "__main__":
    rush(5, 3)