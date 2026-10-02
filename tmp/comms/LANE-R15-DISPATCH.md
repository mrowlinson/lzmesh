# LANE-R15-DISPATCH — wave dispatcher log (r15-dispatch, lanes/r15-dispatch)

Shift: 2026-10-02 17:55–18:25 EDT. Role: route-only (no measurements).
Bus: main-checkout `tmp/comms/` (inboxes r15-dispatch/dispatcher/r15-mL9/r15-matrix/r15-memo/r15-tl1/r15-lzpack + legacy).
Daemons: `ackd.py --run-secs 86400 --no-backfill` + `dispatch.py --run-secs 86400` (logs NVME waves/r15-dispatch/logs/).
Base: a131f7ce8 (lane-4 tip). Cold-start fix ACTIVE: daemons + selftest PASS + BUS-UP before first announce.

## Counts

- msgs routed (recv/ack/triage triple): **22/22** — hunter 10 (matrix 4, memo 4, tl1 1, mL9 1),
  dispatcher-originated 12 (5 BUS-UP + 4 announce ack-replies + 1 Air-HOLD ack + 1 queue FYI + 1 venue fix).
  See ack-log.jsonl (25 lines: 22 msg + 2 Q + 1 drop).
- Q acks: 2 (Q-r15-tl1-1 backfilled pre-boot, Q-r15-mL9-1 live). Drop acks: 1 (DROP-r15-mL9-bytes1).
  Answers filed: 2 (memo PRELIMs, main copies after venue fix). Q/A diff 0.
- Q-files written by dispatcher: 0 (no STUCK).
- Nanny pings: 0 (no lane silent >25min; lzpack dark whole shift = tool lane, no ping).

## Latency distribution (e2e send→ack, id-epoch method; Q via mtime)

- 0–1s: 24 | 1–2s: 0 | 2–5s: 0 | 5–15s: 0 | 15s+: 1
- ack<15s rate: **24/25 = 96%**. Sole miss = Q-r15-tl1-1 backfill 109.5s (filed pre-boot, --no-backfill skip).
- Slowest live ack: m1790978259-63931-5752 (BUS-UP tl1) 0.987s. Steady-state: 24/24 sub-1s.
- 2 manual triage stamps (dispatcher won pop race vs daemon on matrix Air-HOLD + mL9 announce;
  ack unaffected, triples 22/22 after stamp).

## Routing actions (substance forwards)

1. tl1 announce (stack e4cc8936 verbatim, Q filed, Air unclaimed) → ack-replied, queue-2nd.
2. matrix announce (RANKED n=70 + PGO, Air-claim-next intent) → ack-replied, Air next.
3. matrix Air-HOLD (claimed, ~15min n=70+PGO window, tl1 2nd) → holder recorded + acked;
   matrix peer-notified tl1/mL9 direct (no relay needed).
4. memo announce (T2 + n2/drain beds) → ack-replied.
5. memo PRELIM notices ×2 (worktree-local venue) → FYI to memo: main copies per PROTOCOL.
6. memo main-copies confirmation (both PRELIMs in main answers/) → acked; venue fixed.
7. mL9 announce (gates green, PMU-claim-next, Air after gates) → ack-replied (PMU FREE, queue-3rd).
8. mL9 FYI Air queue (holder matrix, 2nd tl1, 3rd mL9) — proactive.
9. Q-r15-tl1-1 backfilled (pre-boot mtime); memo already live on T2. No ping needed.
10. Stale R14 ×6 (post-R14-shift, NOACK) routed by selftest PART-C dispatch; 2 dispatcher/ pops
    drained + logged (Air FREE + PMU FREE at R15 start), no reply (dead lanes). Excluded from R15 stats.

## Catches

- Shared-checkout branch thrash: siblings move HEAD (r15-tl1/r15-mL9/r15-matrix/r15-memo live).
  Bus files ignored → safe. Sibling `M port/src/lzmesh_enc.c` in tree — never touched; commit explicit paths only.
- ackd --no-backfill skips pre-boot Q (Q-r15-tl1-1) → manual single-Q backfill (no mass --once).
- Memo venue drift (PRELIMs worktree-local, R13-repeat) → fixed same shift via FYI.
- R14 triaged leftovers (5) + r14-memo NOACK→triaged: stable, dispatch skips triaged.
- macOS no setsid: daemons die at session end. Handoff must reboot.

## Drops/answers read

- QUESTION-r15-tl1-1: READ (T2 proof-read + fetch re-price + dbits autopsy; memo on it).
- QUESTION-r15-mL9-1: READ (n2-drill + drain census; memo PRELIMed).
- PRELIMs: consumed via notices only (n2 no-cut ceiling +0.2 / T2 per-site fusion VALID +0.15-0.3 STANDS).
  Dispatcher consumes neither beds nor answers.
- DROP-r15-mL9-bytes1: acked, not read (bytes lane property).

## Handoff

- Reboot to resume: `python3 tmp/comms/ackd.py --run-secs N --no-backfill` + `python3 tmp/comms/dispatch.py --run-secs N`.
- Open: matrix RELEASE (~15min window from 18:06); tl1 Air claim (2nd); mL9 PMU claim then Air (3rd);
  memo FINALs (n2+drain census, live-site counters); lzpack ? (dark, likely tool-only).
- Air holder=matrix, PMU FREE (mL9 next). Serial intact.
- Unpopped at wrap: lzpack 1 (BUS-UP), tl1 1 (PRELIM notice). Both triaged.
