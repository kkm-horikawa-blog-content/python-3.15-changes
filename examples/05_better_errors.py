"""Friendlier error messages in Python 3.15.

AttributeError now suggests the right method name, including hints aimed at
people coming from other languages (JavaScript's .push, Java's .put, ...).

Run:
    python3.15 examples/05_better_errors.py
"""

import sys
import traceback


def show(label: str, func) -> None:
    try:
        func()
    except AttributeError as exc:
        # The "Did you mean ..." hint is added when the exception is *rendered*,
        # so we format it the way Python would print it, not via str(exc).
        rendered = "".join(traceback.format_exception_only(type(exc), exc)).strip()
        print(f"{label}\n  -> {rendered}\n")


def main() -> None:
    print(f"Python {sys.version.split()[0]}\n")

    show("list has no .push()", lambda: [1, 2, 3].push(4))
    show("str has no .toUpperCase()", lambda: "hello".toUpperCase())
    show("dict has no .put()", lambda: {}.put("a", 1))


if __name__ == "__main__":
    main()
