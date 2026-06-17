"""Measure startup cost: eager imports vs PEP 810 lazy imports.

We generate two tiny scripts that import the same five heavy standard-library
modules, then time how long the interpreter takes to start and exit. The lazy
version never actually uses the modules, so they are never loaded.

Run:
    python3.15 benchmarks/startup_lazy_vs_eager.py
"""

import statistics
import subprocess
import sys
import tempfile
import time
from pathlib import Path

EAGER = "import json, pathlib, argparse, logging, http.client\nprint('done')\n"

LAZY = (
    "lazy import json\n"
    "lazy import pathlib\n"
    "lazy import argparse\n"
    "lazy import logging\n"
    "lazy import http.client\n"
    "print('done')\n"
)

RUNS = 30


def bench(script: Path, extra_args: list[str]) -> list[float]:
    """Return wall-clock times in milliseconds for RUNS cold starts."""
    times = []
    cmd = [sys.executable, *extra_args, str(script)]
    for _ in range(RUNS):
        start = time.perf_counter()
        subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        times.append((time.perf_counter() - start) * 1000)
    return times


def count_modules(script: Path, extra_args: list[str]) -> int:
    """Count how many modules the interpreter loads for the script."""
    cmd = [sys.executable, *extra_args, "-X", "importtime", str(script)]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    return sum(1 for line in proc.stderr.splitlines() if "import time:" in line)


def main() -> None:
    print(f"Python {sys.version.split()[0]}\n")

    with tempfile.TemporaryDirectory() as tmp:
        eager = Path(tmp) / "eager.py"
        lazy = Path(tmp) / "lazy.py"
        eager.write_text(EAGER)
        lazy.write_text(LAZY)

        eager_times = bench(eager, [])
        # `lazy` keyword is honored by default; pass the global switch too so
        # the result is explicit and reproducible.
        lazy_times = bench(lazy, ["-X", "lazy_imports=all"])

        eager_mods = count_modules(eager, [])
        lazy_mods = count_modules(lazy, ["-X", "lazy_imports=all"])

        em = statistics.median(eager_times)
        lm = statistics.median(lazy_times)

        print(f"eager: median={em:5.1f} ms  modules loaded={eager_mods}")
        print(f"lazy : median={lm:5.1f} ms  modules loaded={lazy_mods}")
        print(f"speedup: {em / lm:.2f}x   saved: {em - lm:.1f} ms")


if __name__ == "__main__":
    main()
