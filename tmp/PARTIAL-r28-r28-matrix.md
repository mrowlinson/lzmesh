# PARTIAL-r28-r28-matrix (timing+RANKING+adjudication DONE+committed; tiers await window call)

lane: r28-r28-matrix | worktree: /Volumes/NVME/lzmesh-cleanroom/waves/wt-r28-r28-matrix | branch: lanes/r28-r28-matrix
ckpt: aca5a287c (ckpt1 timing+RANKING+LANE+drops + ckpt2 tiers-prep + ckpt3 Q2-FORMAL fold; status clean)
base: fdd6327ba | filed: 2026-10-05T14:20Z

## DONE (verified first-hand)
- Gate timing: matrix 23/1 n=70 EXACT-24/24 x2 (oracle 1e627ce5, DIV 5d68b09c==R12-R28) + PGO 6/18 EXACT-24/24 x2 (build-log md5 2227c2df, PGO-IDENT 12/12), both exit 0, slot RELEASED, remote clean, REPORT-r28-matrix.md filed.
- RANKING.md (top-6 identical, ship-effect 8/8 dec UP, SHIP-CONFIRM tL0d/mL0d both conventions, V0 HOLD, union N/A-timing, L5 re-base) + RANKING-mechanical.txt + plateau 119.30 + LANE-R28-MATRIX.md, committed.
- Adjudication: tL0e SEP-slower -2.3 rule-2 VETO (streak ends 18) + mL0e rule-1 + mL5e SEP +5.3 STANDS (T3 clean) + flips disclosure-only — Q/A 2/2+ CLOSED (PRELIM+FORMAL both, BINDING), drops x2 mailbox+branch, mL9-t4watch1 concurrence.
- Tiers TURNKEY-prepped + committed: tmp/matrix-r28/tiers/batch-job.sh (sh -n OK) + BATCH-CMD.txt (submit/merge/file recipe) + merge_shards.py. Window GRANTED-deferred to mL9 RELEASE (dispatcher ruling on bus).

## LEFT (successor recipe, ~4h batch + 30min local)
1. Adopt: overwrite tmp/CLAIM-r28-r28-matrix.md if present (else just proceed; this session filed PARTIAL and removed its claim).
2. Wait for window-call msg from dispatcher (slot CLAIM-air-slot.md ABSENT + call on bus). DO NOT submit while slot held (claim-poll rule).
3. At call: follow tmp/matrix-r28/tiers/BATCH-CMD.txt EXACTLY (push [batch], ONE capped submit --mem 4G --cpus 2 of batch-job.sh content, poll hourly, pull, merge locally, verify gate 0 NEW + forensics R26-identical, file port/results/r28matrix-* summaries+findings NO vectors).
4. LANE-final: fill Bytes-gates section (replace PENDING with numbers), commit (unset TMPDIR, -f tmp/), REPORT/drop-notice if new, DONE (remove claim, bus msg).

## why PARTIAL not DONE
- Window never called in-session (mL9 T1 holds slot, ~2h tail at park; 3 park cycles inbox-empty). DELIVER items (ranking+TSVs+LANE) COMPLETE on branch; tiers = bytes-record follow-up (non-blocking: R27 landed without matrix tiers; ship covered by hunter bytes gates). No infra failure; clean handoff.
