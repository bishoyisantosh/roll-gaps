"""Last roll number, then recorded numbers.

Run python app.py --demo or python app.py < input.txt
Example input:
5 1 2 2 5
"""
import sys
from collections import Counter

EXAMPLE = "5 1 2 2 5"


def require(condition):
    if not condition:
        raise ValueError("Check input range or format")


def report(raw):
    require(raw.strip())
    words = raw.split()
    last, *rolls = map(int, words)
    require(1 <= last <= 100000 and all(1 <= n <= last for n in rolls))
    counts = Counter(rolls)
    print("Missing:", *[n for n in range(1, last+1) if not counts[n]])
    print("Repeated:", *[n for n in counts if counts[n] > 1])


if __name__ == "__main__":
    if sys.argv[1:] == ["--help"]:
        print(__doc__)
    else:
        try:
            report(EXAMPLE if sys.argv[1:] == ["--demo"] else sys.stdin.read())
        except (ValueError, ArithmeticError, IndexError, RecursionError):
            sys.exit("Invalid input. Run python app.py --help for an example.")
