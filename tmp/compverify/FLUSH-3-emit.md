# FLUSH-3 — port COMP emission counts (101 cells, harness.py + results.jsonl)

Port enc: COMP=48 RAW=49 END=4(n=0) fail=0. Oracle: COMP=68 RAW=29 END=4.
Runs/sel (24 each): e00 COMP=0 (L0 RAW by design); e01/e05/e09 COMP=16
each (all runs n>=22: 10x41+4x00+2xFF), RAW=7 (n=1,2,9,10,11,15,21).
Non-runs (e05): port RAW 5/5; oracle COMP 4/5 (random_300 RAW both sides).
VERDICT: port emits COMP on all compressible run inputs L1/L5/L9.
