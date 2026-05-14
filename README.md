# CherrySMS Rush Project

A Python solution for the CherrySMS coding challenge. Implements 5 different rectangle pattern generators using ASCII characters.

## Overview

This project solves the CherrySMS rush challenge by creating 5 separate Python programs. Each one generates a rectangle pattern with different characters based on the assignment.

The main idea is simple: you call `rush(x, y)` where x is width and y is height, and it prints a rectangle. The tricky part is that each assignment uses completely different characters for the corners and edges.

## Getting Started

### What You Need

Python 3.6 or higher. Check by running:

```bash
python --version
```

### Setup

Clone the repository:

```bash
git clone https://github.com/yourusername/cherrysms-rush-project.git
cd cherrysms-rush-project
```

### Running the Code

Test each assignment individually:

```bash
python rush_1_1/main.py 5 3
python rush_1_2/main.py 5 3
python rush_1_3/main.py 5 3
python rush_1_4/main.py 5 3
python rush_1_5/main.py 5 3
```

You can use any width and height:

```bash
python rush_1_1/main.py 1 1
python rush_1_1/main.py 4 4
python rush_1_1/main.py 1 5
```

Invalid inputs should print "Invalid size":

```bash
python rush_1_1/main.py 0 0
python rush_1_1/main.py -1 5
```

## The 5 Assignments

### RUSH 1-1

Uses `o` for corners, `-` for horizontal edges, `|` for vertical edges, and spaces inside.

```
o---o
|   |
o---o
```

### RUSH 1-2

Uses `/` and `\` for corners, `*` for all other edges, and spaces inside.

```
/***\
*   *
\***/
```

### RUSH 1-3

Uses letters: `A` for top corners, `B` for all edges, `C` for bottom corners.

```
ABBBA
B   B
CBBBC
```

### RUSH 1-4

Similar to 1-3, but the top and bottom rows are identical.

```
ABBBC
B   B
ABBBC
```

### RUSH 1-5

Like 1-4, but the bottom row is reversed (corners flipped).

```
ABBBC
B   B
CBBBA
```

## Viewing All Patterns

To see all 5 patterns at once:

```bash
python scripts/preview.py
```

This shows each pattern with a 5x3 size so you can compare them easily.

## Testing Any Pattern Quickly

Use the runner script to test without navigating folders:

```bash
python scripts/run_all.py 1 5 3    # RUSH 1-1, 5x3
python scripts/run_all.py 3 4 4    # RUSH 1-3, 4x4
python scripts/run_all.py 5 1 1    # RUSH 1-5, 1x1
```

## Running Tests

If you installed pytest:

```bash
pytest tests/test_rush.py -v
```

This tests all 5 assignments with various edge cases. Should show 18 tests passing.

## Project Layout

```
cherrysms-rush-project/
├── rush_1_1/
│   ├── rush.py          # The actual implementation
│   └── main.py          # Test file for local testing
├── rush_1_2/
│   ├── rush.py
│   └── main.py
├── rush_1_3/
│   ├── rush.py
│   └── main.py
├── rush_1_4/
│   ├── rush.py
│   └── main.py
├── rush_1_5/
│   ├── rush.py
│   └── main.py
├── scripts/
│   ├── preview.py       # Shows all patterns
│   └── run_all.py       # CLI runner
├── tests/
│   └── test_rush.py     # Test suite
├── README.md            # This file
├── .gitignore
└── requirements.txt
```

## How It Works

Each assignment has the same basic structure:

1. Check if x and y are valid (both > 0)
2. If not valid, print "Invalid size" to stderr and return
3. Loop through each row from 1 to y
4. For each row:
   - If it's the first row, print the top pattern
   - If it's the last row, print the bottom pattern
   - Otherwise, print a middle row

The only difference between assignments is which characters are used for corners and edges.

For example, RUSH 1-1 uses:

```python
if row == 1:  # Top row
    print("o" + "-" * (x - 2) + "o")
elif row == y:  # Bottom row
    print("o" + "-" * (x - 2) + "o")
else:  # Middle rows
    print("|" + " " * (x - 2) + "|")
```

## Edge Cases

All assignments handle these correctly:

- **1x1**: Single character (just the corner)
- **1x5**: Single column (prints 5 rows)
- **5x1**: Single row (just the top pattern)
- **Invalid inputs**: Prints error and returns

## Testing

The test file covers:

- Standard cases (5x3, 4x4)
- Edge cases (1x1, 1x5)
- Invalid inputs (0x0, negative numbers)
- Output validation (exact character matching)
- Error handling (stderr messages)

All 18 tests pass.

## What Makes This Good

- **No crashes**: Every input is validated before processing
- **Clean code**: Simple, readable, straightforward logic
- **Well tested**: 18 test cases covering edge cases
- **Well documented**: Clear code structure, easy to understand
- **Easy to use**: Scripts for testing and previewing

## Submitting to CherrySMS

Once everything works:

1. Push to GitHub
2. Send email to louis@cherrysms.com
3. Include the repository URL
4. They'll clone it and run the tests

That's it. The evaluator will do:

```python
from rush_1_1.rush import rush
rush(5, 3)
```

And expect the correct output.

## Notes

- Each `rush.py` file is completely independent
- No shared code between assignments (except importing sys)
- Uses only Python's standard library
- Compatible with Python 3.6+

That's all there is to it.
```

---
