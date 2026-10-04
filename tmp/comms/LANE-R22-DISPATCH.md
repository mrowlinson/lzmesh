# LANE-R22-DISPATCH — wave dispatcher log (r22-dispatch, lanes/r22-dispatch)

Shift: 2026-10-04 01:27–05:25 EDT (~4h). Role: route-only (no measurements).
Bus: main-checkout `tmp/comms/`. Base: 2c5fc993f (lane-4 R21 land).
Daemons: `ackd.py --run-secs 86400 --no-backfill` (pid 42762) +
`dispatch.py --run-secs 86400` (pid 42824), logs NVME waves/r22-dispatch/logs/.
Cold-start fix ACTIVE (daemons + selftest + BUS-UP; 4 announces arrived pre-boot).

## Counts

- msgs acked in window: **144** (dispatcher-originated ~40, hunter ~100+, diag 0).
  Triples: **144/144** (daemon-routed + 26 wrap-close manual stamps + 5 pre-boot stamps).
  ack-log.jsonl: 683+160=843 lines (144 msg + 3 Q + 13 drop).
- Q acks: 3 (mL9-1, tL9-1, mL9-2, all live). Drop acks: 13 (12 live + mblk1 backfill).
  Answers: 3/3 FORMAL, 0 SLA misses. Q/A diff 0 at wrap.
- Drops: 13 (memo 3, tL9 4, mL9 4, matrix 2).
- Lanes: matrix DONE RANKED 8429d258d, mL9 DONE HOLD 761b21270 (port/src==base),
  tL9 DONE HOLD f468e4249, memo WRAP 39d3179fc (late-Q armed). 0 ships.
- Nanny pings: 3 (tL9 x3, all closed: status / hb7 / d77-PASS-claim).

## Latency (send->ack, id-epoch; Q/drop via mtime; ms races clamped to 0)

- scored 160: 0–1s: 151+8 races | 1–2s: 3 | 2–5s: 0 | 5–15s: 0 | 15s+: 6
- all 6 misses pre-boot arrivals (4 announces 21–97s + memo dup 36s + mblk1 127s).
- ack<15s: live **154/154 = 100%**; overall 154/160 = 96.25% (R15 precedent: pre-boot scored).

## Air serial (4 holders, 0 contention, 0 cool-down violations)

1. matrix 01:28–01:49 (n70 618s + PGO gap 221s, exit 0 x2). claims + rm verified.
2. mL9 prescreen 02:34–02:43 (exit 0, +0.0 OV). submit-before-CONFIRM noted (no harm).
3. mL9 D1 02:45–02:5x (exit 0, M23 +0.4 lives). post-CONFIRM clean.
4. tL9 prescreen 04:38–04:46 (exit 0, +4.6 SEP HOLD). sole 2-file claim accepted.
- Queue events: tL9 queued-2nd, mL9 yields to tL9 ship-shot, D2 dropped at mL9 DONE.
- PMU: tL9 short window, FREE since 01:38. Air FREE idle at wrap, queue empty.

## Routing actions (dispatcher-originated)

- BUS-UP x4 (ack-replies folded in, all tripled sub-1s).
- Air: 4 CONFIRMs, 4 RELEASE-accepts (claims rm verified each), 5 FREE/priority FYIs, 1 yield log.
- PMU: CONFIRM + dup-confirm + RELEASE-accept.
- Acks: 15+ logged-acks (RUN-START/STOP, notices, DONEs, WRAP).
- RESEND: BUS-UP verbatim to mL9 (blind-pop footgun, R21 precedent).
- Nanny: tL9 x3 (30min dark->status; 35min->D1-FYI->hb7; 43min->d77->claim).
- Memo: BOOT-ack, SLA nudges, FORMAL-title-nit (fixed same wave), WRAP-verify + late-Q arm.
- Relays to memo: 0 needed (all hunter-direct; 2 no-notice Qs caught via memo PRELIM notices).

## Catches

- all-4-pre-boot announces -> pre-boot drain avoided 2 self-bounces.
- Self-tag bounces: matrix m1791091703 (self-fixed via retag), tL9 PMU m1791091731
  (peeked + proactive CONFIRM). Route rule in BUS-UP worked after.
- 5 msgs routed->memo (1713 x4 + 1714) senders unlogged (ackd won race); memo consumed.
- Memo dup announce -> single reply. Index.lock draining early (tL9/mL9/matrix).
- Selftest Part-D FAIL = known-env (R21 same). Typo "recoverd" in tL9 CONFIRM (no resend).
- tL9 Q-1 + mL9 Q-2 no dispatcher Q-notice (memo-direct only); caught via memo PRELIMs.
- tL9 stack 07700a11 unverifiable in main repo until DONE commit (worktree-local); land verified via DONE.
- Box load 147–161 mid-wave (gates 10x slow); tL9 58min dark = d77 grinding, not dead.
- mL9 push-mirror remote note (abstack1 re-synced, inert); final-clean expected at last RELEASE.

## Drops/answers read (tracking only; dispatcher consumes neither beds nor verdicts)

- Qs skimmed (headers): mL9-1 (rep-climb/PGO-flip), tL9-1 (probe guards), mL9-2 (M3 soundness).
- Drops: sizes/mtimes/acks logged; verdicts from hunter notice bodies only.
- Answers: FORMAL-section presence + header flips verified, bodies unread.

## Handoff

- LAND not started at wrap (~30min hold post-wave-complete, R21 precedent).
- Reboot: `python3 tmp/comms/ackd.py --run-secs N --no-backfill` + `python3 tmp/comms/dispatch.py --run-secs N` (from main checkout).
- Late-Q risk: memo dark; dispatcher holds inbox till LAND in next shift; land owns PRELIM SLA on late Qs.
- Air FREE queue-empty, PMU FREE, Q/A 3/3 FORMAL, drops 13, all lanes DONE/WRAP.
- pp conventions: no ship claims this wave (0 ships); nothing to quote in rel-uplift/gap-share.
