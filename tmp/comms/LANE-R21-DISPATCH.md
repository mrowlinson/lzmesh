# LANE-R21-DISPATCH — wave dispatcher log (r21-dispatch, lanes/r21-dispatch)

Shift: 2026-10-03 22:22–2026-10-04 01:05 EDT (~2.7h). All lanes in by 00:35;
held 30min for LAND (no r21-land inbox/branch at wrap) then wrapped per R15
precedent with reboot handoff. Wave quiescent 30min at wrap.
Role: route-only (no measurements). Bus: main-checkout `tmp/comms/`.
Daemons: `ackd.py --run-secs 86400 --no-backfill` + `dispatch.py --run-secs 86400`
(logs NVME waves/r21-dispatch/logs/). Base: 5947e2456 (lane-4 R20 land).
Cold-start fix ACTIVE: daemons + selftest + BUS-UP before first announce.

## Counts

- msgs acked in window: **106** (31 dispatcher-originated, 73 hunter, 1 parent,
  1 diag probe). Triples: **106/106** (77 daemon-routed per dispatch.log,
  29 owner-popped incl 2 wrap closes). ack-log.jsonl: 557+123=680 lines.
- Q acks: 2 (Q-r21-mL9-1, Q-r21-tL9-1, both live). Drop acks: 15 (14 R21 + 1 diag).
  Answers: 2/2 FORMAL + 1 ADD1. Q/A diff 0 at wrap.
- Drops: 14 (memo 5, tL9 4, mL9 3, matrix 2).
- Lanes: matrix DONE RANKED 9e8fa90c3, tL9 DONE HOLD 550938e4f, mL9 DONE HOLD/KILL
  aaf0c6e66+ee0e86a1b, memo WRAP f48d51ae3 (session-bound, late-Q risk flagged).
  0 ships. RULING-PGO-SHIP (owner, PGO-ship ALLOWED) broadcast x4.

## Latency (send→ack, id-epoch; Q/drop via mtime)

- scored 112: 0–1s: 111 | 1–2s: 1 (1.002s) | 2–5s: 0 | 5–15s: 0 | 15s+: 0
- unscored 11: 2 diag probes + 9 post-ack file touches (mtime>ack, not misses).
- ack<15s: **112/112 = 100%**.

## Air serial (3 holders, 0 contention, 0 cool-down violations)

1. matrix n70+PGO (CONFIRMd pre-claim-file check? no: files verified 02:26Z;
   n70 02:26:58–02:37:18Z, PGO 02:41:39–02:43:35Z, gap 261s; RELEASE remote-clean).
2. tL9 V3+PGO prescreen n=6 (claim verified, CONFIRMd; +0.5 OV 5SEP faster;
   last run ~23:15 EDT; RELEASE claim-rm).
3. mL9 M1-solo n=6 (first CLAIM HELD pending mutex record; re-poll verified
   PS-CLEAN/cool-down>60min/ruling-aware; CONFIRMd; M1 KILLED mL5e -3.5% SEP
   + mL9e -5.8% OV; run-2 M1+PGO cancelled; RELEASE claim-rm remote-clean).
- PMU: FREE whole wave (memo yielded; 2 accepted pairs queued, 0 triggers).

## Routing actions (dispatcher-originated 31)

- BUS-UP x4 (all tripled ~20ms).
- Announces acked x4 + queue slots (matrix 1st, tL9 2nd, mL9 3rd; memo Air-NONE).
- Air: 3 CONFIRMs, 1 HOLD (mutex record), 3 FREE/NEXT FYIs.
- Relays to memo: legcensus1 notice, Q-r21-mL9-1, putcensus1 read-across,
  Q-r21-tL9-1 (proactive, no hunter notice).
- Q SLA: mL9-1 PRELIM in-SLA (~22:40 vs 22:51 due); tL9-1 PRELIM in-SLA (~23:06
  vs 23:14 due). Nudge crossed PRELIM; SLA clock corrected to Q-mtime (owned).
- Memo WRAP late-Q risk armed: dispatcher holds inbox till LAND, flags late Qs.
- Parent PGO-ship RULING broadcast x4 + tL9-DONE tension flagged (DONE 27s
  pre-ruling; re-open is land/owner call).

## Catches

- Selftest Part-D FAIL = environmental, root-caused: stale Fri watcher races
  state files + orphaned `sleep 15` holds selftest pipe (communicate timeout).
  Bus A/B/C PASS sub-1s. Watcher itself verified live. Old watcher left alone
  (owner session).
- Nanny miscall owned: hb-venue FYI to mL9 withdrawn (same-minute mtimes
  straddled find cutoff; hb4 mirrored identical). Lesson: compare content.
- Shared-checkout branch thrash: bus files safe; commit explicit paths only.
- macOS no setsid: daemons die at session end. Reboot to resume (below).

## Handoff

- Reboot: `python3 tmp/comms/ackd.py --run-secs N --no-backfill` +
  `python3 tmp/comms/dispatch.py --run-secs N` (from main checkout).
- Open at wrap: LAND start (all lanes in). Late-Q risk: memo dark; land owns
  PRELIM SLA if a late Q lands. tL9-DONE-vs-ruling tension: land/owner call.
- Air FREE queue-empty. PMU FREE (M1-pair pending trigger, moot post-KILL).
