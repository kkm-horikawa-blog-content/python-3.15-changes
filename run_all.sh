#!/usr/bin/env bash
# Run every demo and benchmark in this repository.
# Requires a Python 3.15 build on PATH (or installed via `uv python install 3.15`).
set -euo pipefail
cd "$(dirname "$0")"

# Locate a 3.15 interpreter.
if command -v python3.15 >/dev/null 2>&1; then
  PY315="$(command -v python3.15)"
elif command -v uv >/dev/null 2>&1; then
  PY315="$(uv python find 3.15)"
else
  echo "Python 3.15 not found. Install it with: uv python install 3.15" >&2
  exit 1
fi

# A 3.12 (or any pre-3.15) interpreter for the 'old behavior' comparison.
PY_OLD="$(command -v python3.12 || command -v python3 || true)"

echo "### 3.15 interpreter: $PY315"
"$PY315" -VV
echo

run() { echo "===== $1 ====="; "$PY315" "$1"; echo; }

run examples/01_lazy_imports.py
run examples/02_utf8_default.py
run examples/03_comprehension_unpacking.py
run examples/04_new_builtins.py
run examples/05_better_errors.py

echo "===== benchmarks/startup_lazy_vs_eager.py ====="
"$PY315" benchmarks/startup_lazy_vs_eager.py
echo

echo "===== examples/06_removed_apis.py (3.15) ====="
"$PY315" examples/06_removed_apis.py
echo
if [ -n "$PY_OLD" ]; then
  echo "===== examples/06_removed_apis.py ($("$PY_OLD" -c 'import sys;print("Python",sys.version.split()[0])')) ====="
  "$PY_OLD" examples/06_removed_apis.py
  echo
fi

echo "### Generating flamegraph (PEP 799) ..."
"$PY315" -m profiling.sampling run -r 10khz --flamegraph -o results/flamegraph.html \
  profiling_demo/workload.py
echo "Flamegraph written to results/flamegraph.html"
