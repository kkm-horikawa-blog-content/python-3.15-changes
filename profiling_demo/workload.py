"""A small CPU-bound workload for the PEP 799 sampling profiler.

Generate an interactive flamegraph with the new built-in profiler:

    python3.15 -m profiling.sampling run -r 10khz --flamegraph -o flamegraph.html \\
        profiling_demo/workload.py

Other handy modes:
    --mode cpu      # only count CPU time
    --mode gil      # only count time holding the GIL
    --pstats        # cProfile-style table
    --live          # real-time TUI
    -m profiling.sampling attach <PID>   # attach to a running process, no restart
"""


def fib(n: int) -> int:
    return n if n < 2 else fib(n - 1) + fib(n - 2)


def build_strings(n: int) -> str:
    out = []
    for i in range(n):
        out.append(f"item-{i}-{i * i}")
    return "".join(out)


def main() -> None:
    total = 0
    for _ in range(20):
        total += fib(28)
        build_strings(20_000)
    print("result:", total)


if __name__ == "__main__":
    main()
