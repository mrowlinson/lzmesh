#!/bin/sh
# One-command Apple-only baseline (no port code needed).
set -e
D=$(dirname "$0")
python3 "$D/perfbench.py" --mode apple-only --matrix all --out "$D" --tag apple_baseline
