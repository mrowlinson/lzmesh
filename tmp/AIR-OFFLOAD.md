# AIR-OFFLOAD: MacBookAir as general compute offload

Base: lanes/lane-4 @969b3e5cf. Remotes live in `.easy-ssh.conf` (tracked).
Box: MacBookAir (M1 8-core, macOS 27.0.1, CLT clang 21.0.0, python3.9.6).

## Remotes

| remote | dir on Air | purpose |
|---|---|---|
| (default) = gate | `~/Projects/LZMESH-jobs` | EXCLUSIVE serial timing slot. Gate-phase owner only. Unchanged protocol. |
| prescreen | `~/Projects/LZMESH-prescreen` | Quick builds + small-n timing sanity (base-vs-base A/B). |
| batch | `~/Projects/LZMESH-batch` | Long non-timing-critical jobs (FULL byte-gate matrix, batteries). |

Bare `easy-ssh push|submit|...` (no `--remote`) still targets gate
(backward compat). Each remote has its own `.easy-ssh-log`/`-status`,
so job slots are independent — but the BOX is shared: see preemption.

## Preemption rule (no kill primitive)

Gate phase preempts by PARENT SCHEDULING. There is no remote kill;
lanes must poll the claim before submitting:

- Gate agent asserts `main tmp/CLAIM-air-slot.md` BEFORE its first submit,
  removes it when the gate phase ends.
- A prescreen/batch lane MUST check the claim immediately before EACH
  submit and ABORT if present:
  `ls /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/CLAIM-air-slot.md`
  (exists = gate owns the box, do not submit; missing = clear).
- Never submit prescreen/batch work to the gate remote, and never submit
  gate work to prescreen/batch. `air_matrix.sh`'s in-script serial guard
  (refuses when another matrix/fold job runs) stays as backstop.

## Exact commands (from a lane worktree root)

```sh
export PATH="$HOME/.easy-ssh:$PATH"

# --- prescreen: quick build + small-n A/B sanity ---
easy-ssh --remote prescreen push
easy-ssh --remote prescreen submit "cd port && make matrix-bins > ../build-prescreen.log 2>&1"
easy-ssh --remote prescreen monitor   # Ctrl+C detaches, job keeps running
easy-ssh --remote prescreen submit "cd port && BENCH_RUNS=2 BENCH_REPS=3 sh bench/run_gated.sh --ab ab-sanity ./bench/bench ./bench/bench bench/corpus/text-256k.bin bench/corpus/mixed-128k.bin bench/corpus/zeros-64k.bin && python3 bench/cmp.py ab-sanity/bbase ab-sanity/bnew"
easy-ssh --remote prescreen monitor
easy-ssh --remote prescreen pull port/ab-sanity   # NOTE: pull nests one level (ab-sanity/ab-sanity/); flatten after
easy-ssh --remote prescreen status                # idle check before/after

# --- batch: FULL byte-gate (untouched phase-B script, R2 tree pins) ---
easy-ssh --remote batch push
easy-ssh --remote batch submit "sh port/bench/air/air_matrix.sh"
easy-ssh --remote batch monitor
easy-ssh --remote batch pull matrix-ev

# --- read-only probes: use DIRECT ssh, never `easy-ssh run` ---
# `run`/`submit`/`status`-free commands ALWAYS rsync-push first (additive,
# no --delete); `run` against gate would clobber the gate tree. So:
ssh MacBookAir 'uptime; ls ~/Projects/'
```

## Measured baselines (2026-10-01, lane-4 tip, idle box load ~1.2)

- (a) prescreen push (fresh, ~2.0MB): 3s; batch push (fresh): 7s;
  incremental re-push (submit pre-sync): <2s.
- (a) FULL build `make matrix-bins` (lib+bench+abench+encdump): make
  3.6s real, 11s submit-to-finish; rc=0, 0 warnings.
- (c) quick prescreen A/B base-vs-base (RUNS=2 REPS=3, n=6/cell):
  12s then 10s submit-to-finish; verdicts 0 SEPARATED / 24 OVERLAP
  TWICE-IDENTICAL (sanity PASS). Gate PASS, pin taskpolicy-t0l0.
- (b) FULL byte-gate `air_matrix.sh` n=70 (RUNS=10 REPS=7, 60s
  cooldowns) in batch dir: 621s submit-to-finish (617s in-script
  21:58:26Z->22:08:43Z). All gates PASS (SLOT/TREE-PIN/CORPUS-PIN/
  BUILD rc=0 0-warnings/ORACLE-24/24/matrix rc=0). cmp port-vs-Apple:
  23 SEPARATED / 1 OVERLAP. Bytes: IDENT 90, DIV 30 (mixed L1/L5/L9
  x10 — known R2 state, same as gate run), void-flags 0.
  Evidence: tmp/air-offload/matrix-ev/ (525KB pulled).

Evidence in this lane: `tmp/air-offload/` (push/build/A/B walls,
build log, A/B TSVs + regen cmp tables, FULL wall + matrix-ev/).

## python3.9 notes

Air python is 3.9.6. `run_gated.sh` (sh), `cmp.py`, `mkcorpus.py --check`,
`oraclegate.py`, `matrix_gated.sh` all ran clean — NO incompatibilities
found. No script fixes needed. (f-strings/statistics.median used by
cmp.py are 3.6+; nothing 3.10+ spotted in the gate path.)

## Cleanup rule

Air is borrowed personal hardware — keep the footprint tiny:

1. After EVERY pull, remove the remote job/output dirs you created
   (they are NOT removed by `pull`). Sanctioned primitive: direct ssh
   rm of exactly your output paths (surgical — keeps built bins + job
   slot. `clean`/`clean --force` never pushes, but --force deletes ALL
   remote-only files including build products and the job log — preview
   first, prefer the surgical rm):
   `ssh MacBookAir 'rm -rf ~/Projects/LZMESH-prescreen/port/ab-sanity* ~/Projects/LZMESH-prescreen/build-prescreen.log ~/Projects/LZMESH-batch/matrix-ev'`
2. Leave the pushed trees in place (incremental re-push is <2s; a fresh
   push is only ~2MB/7s, so either way is cheap — but do NOT leave
   multi-MB `matrix-ev/raw/` trees behind).
3. NEVER touch `~/Projects/LZMESH-jobs` (gate) or anything outside your
   own remote dir. Verify after cleanup: `ssh MacBookAir 'ls ~/Projects/'`.
