# invar2 — B3 invariance rerun ≥16MiB, B4 parallel-scan determinism, B8 16MiB monotonicity

Base tip `509218121` (Merge pmine, fast-forwarded from `ccf08c78d`;
pmine diff is REPORT + meas-only py, no encoder change, verified
`git diff --stat ccf08c78d 509218121`).
WT `lanes/invar2`. Scratch:
`/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/invar2/tmp-api-tmp/work/`
(harness `src/inv2.c`, generators `src/gen.c`, perturbed encoder via
`src/mkpert.py`, evidence `ev/*.tsv|log`).

STATUS: SKELETON (committed early per brief; tables filled after runs).

## B3 workers/cap/prefill/TSan/4GiB — PENDING
## B4 determinism perturbation ×1000 — PENDING
## B8 monotonicity 16MiB±1 — PENDING
## Gates — PENDING

## Commits
- skeleton (this commit). No merge/push.
