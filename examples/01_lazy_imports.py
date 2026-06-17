"""PEP 810 - Explicit lazy imports.

The `lazy` soft keyword defers a module import until the name is first used.
The explicit `lazy import` statement is honored by default; the global
`-X lazy_imports=all|none|normal` switch controls the rest of the program.

Run:
    python3.15 examples/01_lazy_imports.py
"""

import sys

# `lazy` is a soft keyword: the import statement parses, but `json` is NOT
# loaded yet. Only a proxy object is bound to the name `json`.
lazy import json


def main() -> None:
    print(f"Python {sys.version.split()[0]}")

    # The module has not been imported during program startup.
    print("json in sys.modules before first use:", "json" in sys.modules)

    # The very first attribute access "reifies" the proxy: the real module is
    # imported here, on demand, and replaces the proxy.
    payload = json.dumps({"hello": "world"})
    print("first use ->", payload)

    print("json in sys.modules after first use: ", "json" in sys.modules)


if __name__ == "__main__":
    main()
