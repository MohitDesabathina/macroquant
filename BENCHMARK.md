# Measurements

Run .venv/Scripts/python.exe scripts/measure.py with OPENBLAS_NUM_THREADS=1 and OMP_NUM_THREADS=1. See docs/raw.json for all sample durations, Python, NumPy and hardware metadata. Linear percentiles exclude startup and browser rendering.

30 full 12-month replays from 40 dated observations already in memory. Linear p50 8.56 ms, p95 12.50 ms and p99 16.78 ms.

The measurement script overwrites the [committed sample](docs/raw.json). Run it in a separate working copy to preserve the original measurements for comparison.
