# pytest test suite for all rush assignments.

#Run: pytest tests/test_rush.py -v   or   python -m pytest tests/test_rush.py -v


import sys
import os
from io import StringIO

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from rush_1_1.rush import rush as rush1_1
from rush_1_2.rush import rush as rush1_2
from rush_1_3.rush import rush as rush1_3
from rush_1_4.rush import rush as rush1_4
from rush_1_5.rush import rush as rush1_5


def capture_output(func, x: int, y: int) -> str:
    old_stdout = sys.stdout
    sys.stdout = StringIO()
    func(x, y)
    output = sys.stdout.getvalue()
    sys.stdout = old_stdout
    return output.rstrip()


def capture_stderr(func, x: int, y: int) -> str:
    old_stderr = sys.stderr
    sys.stderr = StringIO()
    func(x, y)
    output = sys.stderr.getvalue()
    sys.stderr = old_stderr
    return output.rstrip()


class TestRush1_1:
    
    def test_5x3(self):
        output = capture_output(rush1_1, 5, 3)
        lines = output.split('\n')
        assert len(lines) == 3, f"Expected 3 lines, got {len(lines)}"
        assert lines[0] == "o---o", f"Top line incorrect: {lines[0]}"
        assert lines[1] == "|   |", f"Middle line incorrect: {lines[1]}"
        assert lines[2] == "o---o", f"Bottom line incorrect: {lines[2]}"
    
    def test_5x1(self):
        output = capture_output(rush1_1, 5, 1)
        assert output == "o---o", f"Expected 'o---o', got '{output}'"
    
    def test_1x1(self):
        output = capture_output(rush1_1, 1, 1)
        assert output == "o", f"Expected 'o', got '{output}'"
    
    def test_1x5(self):
        output = capture_output(rush1_1, 1, 5)
        lines = output.split('\n')
        assert len(lines) == 5, f"Expected 5 lines, got {len(lines)}"
        assert lines[0] == "o"
        assert lines[1] == "|"
        assert lines[2] == "|"
        assert lines[3] == "|"
        assert lines[4] == "o"
    
    def test_4x4(self):
        output = capture_output(rush1_1, 4, 4)
        lines = output.split('\n')
        assert len(lines) == 4
        assert lines[0] == "o--o"
        assert lines[1] == "|  |"
        assert lines[2] == "|  |"
        assert lines[3] == "o--o"
    
    def test_invalid_zero(self):
        stderr = capture_stderr(rush1_1, 0, 0)
        assert "Invalid size" in stderr
    
    def test_invalid_negative(self):
        stderr = capture_stderr(rush1_1, -1, 5)
        assert "Invalid size" in stderr


class TestRush1_2:
    
    def test_5x3(self):
        output = capture_output(rush1_2, 5, 3)
        lines = output.split('\n')
        assert len(lines) == 3
        assert lines[0] == "/***\\", f"Top: {lines[0]}"
        assert lines[1] == "*   *", f"Mid: {lines[1]}"
        assert lines[2] == "\\***/", f"Bot: {lines[2]}"
    
    def test_5x1(self):
        output = capture_output(rush1_2, 5, 1)
        assert output == "/***\\", f"Expected '/***\\', got '{output}'"
    
    def test_1x1(self):
        output = capture_output(rush1_2, 1, 1)
        assert output == "*"
    
    def test_invalid(self):
        stderr = capture_stderr(rush1_2, 0, 5)
        assert "Invalid size" in stderr

class TestRush1_3:
    
    def test_5x3(self):
        output = capture_output(rush1_3, 5, 3)
        lines = output.split('\n')
        assert len(lines) == 3
        assert lines[0] == "ABBBA"
        assert lines[1] == "B   B"
        assert lines[2] == "CBBBC"
    
    def test_1x1(self):
        output = capture_output(rush1_3, 1, 1)
        assert output == "A"
    
    def test_4x4(self):
        output = capture_output(rush1_3, 4, 4)
        lines = output.split('\n')
        assert lines[0] == "ABBA"
        assert lines[1] == "B  B"
        assert lines[3] == "CBBC"


class TestRush1_4:
    
    def test_5x3(self):
        output = capture_output(rush1_4, 5, 3)
        lines = output.split('\n')
        assert len(lines) == 3
        assert lines[0] == "ABBBC"
        assert lines[2] == "ABBBC", "Top and bottom should match"
    
    def test_1x1(self):
        output = capture_output(rush1_4, 1, 1)
        assert output == "B"


class TestRush1_5:
    
    def test_5x3(self):
        output = capture_output(rush1_5, 5, 3)
        lines = output.split('\n')
        assert len(lines) == 3
        assert lines[0] == "ABBBC"
        assert lines[2] == "CBBBA", "Bottom should be reversed"
    
    def test_1x1(self):
        output = capture_output(rush1_5, 1, 1)
        assert output == "A"


if __name__ == "__main__":
    print("Run with: pytest tests/test_rush.py -v")