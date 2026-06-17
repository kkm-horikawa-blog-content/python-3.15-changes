"""New built-in types in Python 3.15.

PEP 814: `frozendict` - an immutable, hashable mapping.
PEP 661: `sentinel` - a unique, picklable marker value with a clean repr.

Run:
    python3.15 examples/04_new_builtins.py
"""

import sys


def main() -> None:
    print(f"Python {sys.version.split()[0]}\n")

    # --- frozendict (PEP 814) ---------------------------------------------
    config = frozendict(host="localhost", port=8080)
    print("frozendict      :", config)
    print("hashable        :", hash(config) is not None)
    try:
        config["port"] = 9090  # type: ignore[index]
    except TypeError as exc:
        print("immutable       :", exc)

    # --- sentinel (PEP 661) -----------------------------------------------
    # A clean way to express "no value supplied" that is distinct from None.
    MISSING = sentinel("MISSING")
    print("\nsentinel        :", MISSING)

    def get(mapping, key, default=MISSING):
        if key in mapping:
            return mapping[key]
        if default is MISSING:
            raise KeyError(key)
        return default

    print("uses default    :", get({}, "x", default=0))
    try:
        get({}, "x")
    except KeyError:
        print("no default      : KeyError raised (MISSING means 'no default')")


if __name__ == "__main__":
    main()
