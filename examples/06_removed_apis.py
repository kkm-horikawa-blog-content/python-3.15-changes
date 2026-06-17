"""APIs removed or changed in Python 3.15.

Run the SAME file on 3.12 and on 3.15 to see what disappears:

    python3.12 examples/06_removed_apis.py
    python3.15 examples/06_removed_apis.py

[OK]   = still importable / callable
[GONE] = raises (removed in this version)
"""

import importlib
import sys


def probe(name, func):
    try:
        func()
        print(f"  [OK]   {name}")
    except Exception as exc:  # noqa: BLE001 - we want to report any failure
        print(f"  [GONE] {name}: {type(exc).__name__}")


def main() -> None:
    print(f"Python {sys.version.split()[0]}\n")

    probe("sre_compile module", lambda: importlib.import_module("sre_compile"))
    probe("sre_parse module", lambda: importlib.import_module("sre_parse"))
    probe("sre_constants module", lambda: importlib.import_module("sre_constants"))
    probe(
        "pathlib.PurePath.is_reserved()",
        lambda: __import__("pathlib").PurePath("x").is_reserved(),
    )
    probe(
        "http.server.CGIHTTPRequestHandler",
        lambda: getattr(
            __import__("http.server", fromlist=["CGIHTTPRequestHandler"]),
            "CGIHTTPRequestHandler",
        ),
    )
    probe(
        "types.CodeType.co_lnotab",
        lambda: (_ for _ in ()).throw(AttributeError)
        if not hasattr((lambda: 0).__code__, "co_lnotab")
        else (lambda: 0).__code__.co_lnotab,
    )
    # Note: scheduled for removal in 3.15 per the docs, but as of 3.15.0b2 it is
    # still present. Treat as deprecated, not removed.
    probe("locale.getdefaultlocale()", lambda: __import__("locale").getdefaultlocale())


if __name__ == "__main__":
    main()
