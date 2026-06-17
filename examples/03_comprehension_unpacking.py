"""PEP 798 - Unpacking with * and ** inside comprehensions.

PEP 448 let you write [*a, *b] in display literals. PEP 798 extends that to
comprehensions and generator expressions, so flattening one level no longer
needs a nested `for`.

Run:
    python3.15 examples/03_comprehension_unpacking.py
"""

import sys


def main() -> None:
    print(f"Python {sys.version.split()[0]}\n")

    lists = [[1, 2], [3, 4], [5]]

    # Old way: nested comprehension.
    old = [x for sub in lists for x in sub]

    # New way: unpack directly inside the comprehension.
    new = [*sub for sub in lists]

    print("nested for :", old)
    print("PEP 798    :", new)
    assert old == new

    # Works for dict comprehensions too.
    dicts = [{"a": 1}, {"b": 2}, {"c": 3}]
    merged = {**d for d in dicts}
    print("dict merge :", merged)


if __name__ == "__main__":
    main()
