# P2 bench evidence (committed from lanes/p2-merge scratch)

Source: uncommitted `tmp/p2-merge/` scratch produced by the P2 merge run
(lanes/p2-merge @ 82a337f1). Note: evidence lived in the MAIN checkout's
`tmp/p2-merge/`, not inside `tmp/wt-p2-merge/` (that worktree tree has no
`tmp/p2-merge/` and its git status is clean). Copied out read-only, verified
identical (`diff -r -q`, 148 files).

Contents:
- `bbase/run{1..5}.tsv` + `run{1..5}.log` — base bench, 5 runs x 7 reps
  (run*.log are all 0 bytes; TSV line 1 is the bench command echo, then 168 samples)
- `bnew/run{1..5}.tsv` + `run{1..5}.log` — opt bench, same shape
- `bench_cmp.txt` — cmp.py output: median (p10-p90) MiB/s + uplift, n=35/35 per cell
- `agg.py`, `cmp.py` — aggregation / comparison scripts used for the run
- `build.log`, `unit.log`, `fresh.log`, `full.log`, `hold.log` — run logs
- `fresh/`, `full/`, `hold/` — findings.jsonl + summary.json (+ 5 vectors under fresh/)
- `basebuild/` — base-build snapshot (port tree + bench binary + corpus, 2.8M)
- `_base_enc.c`, `_bitio_{dec,enc}.c`, `_getenv_enc.c`, `_merged_{dec,enc}.c` — merge workfiles
- `recompute.py` (this commit) — independent median/p10-p90 recompute + digit compare

Recompute verdict: MATCH digit-for-digit, all 31 lines of bench_cmp.txt.
Run: `python3 tmp/p2-bench/recompute.py tmp/p2-bench` → `RECOMP-VERDICT: MATCH`.

Caveat: brief said "n=35 bbase+bnew TSVs"; actual is 10 TSVs (5+5), n=35 = samples
per cell (5 runs x 7 reps). No files missing or unreadable.
