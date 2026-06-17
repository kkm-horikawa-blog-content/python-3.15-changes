# python-3.15-changes

Reproducible, hands-on verification of the major changes in **Python 3.15**, measured on a real beta build.

This repository is the companion code for the blog article
*"【実測】Python 3.15の新機能と変更点まとめ｜遅延importで起動が速くなる"* on
[kkm-mako.com](https://kkm-mako.com/blog/). Every number quoted in the article is produced
by the scripts here, so you can re-run them and check for yourself.

## Tested environment

| Item | Value |
|------|-------|
| Python | `3.15.0b2 (main, Jun 11 2026)` Clang 22.1.3 |
| Platform | Linux aarch64 |
| Baseline for comparison | CPython 3.12.13 |

> Python 3.15 is still in **beta** (final release scheduled for 2026-10-01, per
> [PEP 790](https://peps.python.org/pep-0790/)). Some behavior may still change before the
> final release. Each script prints the exact interpreter version it ran on.

## Quick start

```bash
# 1. Install the Python 3.15 beta (uv recommended)
uv python install 3.15

# 2. Run every demo and benchmark
bash run_all.sh
```

`run_all.sh` auto-detects a `python3.15` on your `PATH` (or via uv) and falls back to
`python3` for the "old behavior" comparisons.

## What each file verifies

| File | PEP | What it shows |
|------|-----|---------------|
| `examples/01_lazy_imports.py` | [810](https://peps.python.org/pep-0810/) | `lazy import` defers loading until first use |
| `benchmarks/startup_lazy_vs_eager.py` | 810 | Wall-clock startup: eager vs lazy |
| `examples/02_utf8_default.py` | [686](https://peps.python.org/pep-0686/) | UTF-8 is the default text encoding |
| `examples/03_comprehension_unpacking.py` | [798](https://peps.python.org/pep-0798/) | `*`/`**` unpacking inside comprehensions |
| `examples/04_new_builtins.py` | [814](https://peps.python.org/pep-0814/) / [661](https://peps.python.org/pep-0661/) | `frozendict` and `sentinel` built-ins |
| `examples/05_better_errors.py` | — | Cross-language "did you mean" hints |
| `examples/06_removed_apis.py` | — | APIs that disappear in 3.15 (3.12 vs 3.15) |
| `profiling_demo/workload.py` | [799](https://peps.python.org/pep-0799/) | Workload for the new `profiling.sampling` profiler |

## Headline results (measured)

- **Startup**: a script importing 5 heavy stdlib modules eagerly loaded **122 modules** and
  took a **21.5 ms** median; with `lazy import` it loaded **26 modules** and took **5.3 ms**
  (about **4x** faster on this workload).
- **Removed in 3.15**: `sre_compile`, `sre_parse`, `sre_constants`,
  `pathlib.PurePath.is_reserved()`, `http.server.CGIHTTPRequestHandler`,
  `types.CodeType.co_lnotab` — all still present in 3.12, all gone in 3.15.
- **Still here (despite the docs)**: `locale.getdefaultlocale()` was "slated for removal in
  3.15", but it is **still present in 3.15.0b2**. Treat it as deprecated, not gone.

See `results/` for captured output.

## License

MIT — see [LICENSE](LICENSE).
