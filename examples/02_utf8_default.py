"""PEP 686 - UTF-8 is the default text encoding in Python 3.15.

In 3.14 and earlier, the default encoding for open(), subprocess, etc. followed
the system locale (e.g. cp932 on Japanese Windows), which silently broke files
that contained non-ASCII text. From 3.15, UTF-8 mode is ON by default.

The visible difference is largest on Windows. On a UTF-8 Linux/macOS system the
file encoding was already UTF-8, but the *flag* `sys.flags.utf8_mode` now
defaults to 1 instead of 0.

Run:
    python3.15 examples/02_utf8_default.py
    PYTHONUTF8=0 python3.15 examples/02_utf8_default.py   # opt out
"""

import locale
import sys
import tempfile
from pathlib import Path


def main() -> None:
    print(f"Python {sys.version.split()[0]}")
    print("sys.flags.utf8_mode          :", sys.flags.utf8_mode)
    print("locale.getpreferredencoding():", locale.getpreferredencoding(False))

    # open() with no explicit encoding now uses UTF-8 by default in 3.15.
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "sample.txt"
        with open(path, "w") as f:  # note: no encoding= argument
            print("default open() encoding   :", f.encoding)
            f.write("日本語テキスト")
        print("round-trip read           :", path.read_text())

    print()
    print("Tip: to keep the old locale-based behavior, use")
    print("  PYTHONUTF8=0  or  -X utf8=0  or  open(..., encoding='locale')")


if __name__ == "__main__":
    main()
