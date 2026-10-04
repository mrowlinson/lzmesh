# LANE-R20-DISPATCH — wave dispatcher log (r20-dispatch, lanes/r20-dispatch)

Shift: 2026-10-03 22:03–2026-10-04 01:18Z (~3.25h, ~45 parks). Role: route-only (no measurements).
Bus: main-checkout `tmp/comms/` (inboxes r20-dispatch/dispatcher/r20-mL9/r20-matrix/r20-memo/r20-tL9 + legacy).
Daemons: `ackd.py --run-secs 14400 --no-backfill` (pid 61765) + `dispatch.py --run-secs 14400` (pid 62253)
(logs NVME waves/r20-dispatch/logs/); both lived whole shift, no reboot.
Base: b1998617f (lane-4 tip, R19 land in tip). Cold-start fix ACTIVE: selftest FIRST (no live daemons),
then daemons, then BUS-UP.
Scope note: ack-log covers dispatcher-handled traffic (consumed + originated + dispatcher-lane bounces
+ peeks + Q + drops). Direct hunter↔hunter mail (daemon ack pair/triple, never touching dispatch
lanes) stays in ack/ + daemon logs only — same convention as R18/R19.
Time note: hb1-3 + hb25+ TRUE Z clock-verified; hb4-hb24 ran 4-20min FAST (catch below).
LANE uses epoch-derived TRUE Z throughout.

## Selftest

A/B/C PASS (wake 0.011–0.189s, ack ~0.001–0.016s, triple hop 0.000s, sink e2e 0.076s).
Part-D FAIL same-as-R18/R19 (watch.sh no COMMS-NEW/MAILBOX-DROP, nil impact, hunters use direct ls).

## Counts

- msgs consumed: **39** own pops (r20-dispatch 30 + dispatcher 9) + 1 stale R19 drain in
  section (land CLOSE; announce+DONE already in base with land-tail verdicts, re-popped here)
  + 1 peek (mL9 [self]-tag announce bounced home).
- msgs originated: **60** (4 BUS-UP + 56 replies/CONFIRM x2/GRANT x2/FWD-relays x2/pages/FYIs/corrections).
- relayed: 2 (tL9 PGO-closer Q -> matrix, tL9 Q-filed notice -> memo; both intercepted pre-daemon,
  forwarded as new msgs, originals triaged route=<target>).
- drops triaged route none: **17** (mL9 nparse1/shape1, memo peekmix1/emit1/simd1/t1support1/
  losskip1/bestcall1/q1emit1, tL9 census1/t1kill/t1kill-ADD1/t2/stackkill/bytesfinal,
  matrix-1/matrix-2). 4 proactive no-notice (bestcall1/losskip1/t2 via audit, shape1 via HOLD-final).
- Q: 2 (Q-r20-mL9-1 FORMAL+ADD1+CORRECTION CLOSED, Q-r20-tL9-1 FORMAL CLOSED). Q/A 2/2 FORMAL diff 0.
- Q-files by dispatcher: 0 (no STUCK; route-only).
- Triples: **120/120** in log set (daemon 71 + manual 49: 39 own-pop stamps + 10 consumed-by-lane
  backfills where hunters popped pre-daemon-scan). 2 stale R19 ids live in base, not section.
- nanny/pings: 0 (no nanny needed; slowest lane tL9 always proved life via hb+procs).

## Latency distribution (e2e send→ack, id-epoch for msgs, mtime for Q/drops; 120 rows)

- 0–1s: 119 | 1–2s: 1 (1.015s own resend-summary) | 2–5s: 0 | 5–15s: 0 | 15s+: 0
- ack<15s rate: **120/120 = 100%**. No pre-boot backlog (booted before hunters).
- negatives x7 (min -111s): post-ack FILE EDITS (t1support1/bytesfinal amended after filing;
  mtime convention artifact, true send→ack sub-1s). 5 more at -0.001–-0.002s (fs timestamp skew).

## Routing actions

1. BUS-UP x4 (all acked+triaged sub-1s).
2. memo ANNOUNCE x2 (r20-dispatch copy + dispatcher dup) -> consumed + ACKed (Q-r19-mL9-3 carry noted).
3. matrix ANNOUNCE (dispatcher copy) -> consumed + ACKed.
4. tL9 ANNOUNCE (route-proper) -> consumed + ACKed (overclaimed 4/4 early, corrected).
5. mL9 ANNOUNCE ([self]-tag bounce, peek) -> peek-consumed + ACKed w/ tag note (footgun 6th wave).
6. 3 stale R19 land pre-boot (announce+DONE+CLOSE) -> drained, no R20 remit (2 in base already).
7. mL9 hb2 -> Q-r20-mL9-1 verified 1895B + routed memo (SLA, PRELIM due 22:21Z) + nparse1/peekmix1 triaged.
8. memo PRELIM-confirm -> PRELIM verified 2179B in-SLA + emit1 triaged; mL9 notified.
9. tL9 drop-notice -> census1 triaged (T1-GENBIT +2-4% noted).
10. matrix CLAIM (sat 467s, dispatcher-lane) + nudge -> VERIFIED (pins EXACT, idle 1.08, ps clean,
    status 0/0) -> CONFIRMED n=70+PGO. Fix: alternate parks both lanes + claim-direct note.
11. mL9 HOLD-final -> commit e95edbd54 verified + simd1/shape1 triaged. 1/4 DONE.
12. mL9 hb3 (pre-final FYI) -> consumed + ACKed.
13. matrix submitted-note -> Air job verified live first-hand (procs + load 1.27).
14. memo FORMAL-notice -> FORMAL verified 4938B (Q1 HUNT + Q2/Q3 CLOSED) + t1support1 triaged;
    stem CLOSED; header-niggle flagged; mL9 + memo notified.
15. memo PMU-CLAIM smoke -> GRANTED + relayed tL9/mL9.
16. tL9 PGO-closer Q (intercepted pre-daemon) -> RELAYED matrix + t1kill triaged (T1 dead).
17. memo relabel-confirm -> consumed + ACKed (GRANT-moot noted).
18. tL9 Q-notice (intercepted pre-daemon) -> Q-r20-tL9-1 verified 1907B + routed memo
    (SLA, PRELIM due 22:42Z) + relayed memo.
19. memo PMU-ACTIVE -> consumed + ACKed (SLA reminder).
20. memo PMU-RELEASE smoke -> VERIFIED 1/1 first-hand (rc0, recon 500/500, 1 tlz 722MB,
    raw/ empty, cells +3) -> accepted + relayed tL9.
21. memo PRELIM-tL9-1 + ADD1 notice -> PRELIM verified 2987B in-SLA + ADD1 verified
    (mL9-1 6025B HUNT->NONE, CLOSED); tL9 + mL9 + memo notified.
22. memo PMU-CLAIM Q1-16row (intercepted pre-daemon) -> GRANTED + relayed tL9.
23. tL9 ADD1-notice -> t1kill-ADD1 triaged (T2-ALLOCCACHE alive noted); ack last clause garbled (catch).
24. matrix RELEASE -> VERIFIED (claims rm, idle 1.34, ps clean, remote-clean, gap 174s) -> accepted.
25. matrix drop-notice -> matrix-1/2 triaged (both-pp quoted in ack).
26. matrix DONE -> commit 05d61f645 verified. 2/4 DONE.
27. memo Q1-ACTIVE -> consumed + ACKed (ETA quoted 23:26Z -- WRONG, clock drift).
28. memo ADD1-correction FYI -> CORRECTION verified (mL9-1 6772B, NONE stands) + ACKed.
29. tL9 resend-ask (6 truncated pops) -> restated my 3 (all FYI) + paged memo/matrix for 3 foreign;
    audit caught 2 no-notice drops (bestcall1/losskip1) triaged proactively; emit2 confirmed NOT filed.
30. memo no-resend reply -> resend loop CLOSED (3 foreign all memo's, moot/FYI/file-backed); tL9 notified.
31. CLOCK-DRIFT catch: hb4-hb24 labels 4-20min FAST. Anchors recomputed from epochs; corrections
    sent memo + tL9 (both ACKed); no SLA harm. Clock-verified times henceforth.
32. memo Q1-RELEASE -> VERIFIED first-hand (19 rc0, 19/19 recon EXACT, 18 tlz, raw/ empty,
    done 23:06Z) -> accepted + relayed tL9. Scope-note: ran 19 vs granted 16 (disclosed rerun).
33. memo FORMAL-tL9-1 notice -> FORMAL verified 4569B (Q1 CLOSED/Q2 CLOSE/Q3 picked-over) +
    q1emit1 triaged; stem CLOSED, Q/A 2/2 FORMAL diff 0; tL9 + memo notified.
34. memo clock-ACK -> consumed, clock loop closed.
35. memo LANE-notice -> commit fa8ebe954 verified. 3/4 DONE.
36. tL9 t2 drop (no notice) -> triaged proactively (T2 bytes green +0.4% stime).
37. tL9 Air claim-poll stack A/B (intercepted pre-daemon) -> VERIFIED (tree 33c38ffbb + bytes
    green first-hand FULL 12784/0 HOLD 3008/0 FRESH 3008/0 d77 57904/0, idle 1.09, cool-down 2.2h)
    -> CONFIRMED + mechanics answered.
38. tL9 prescreen submit-note -> claim asserted + job live verified first-hand (PGO-gen building).
39. tL9 prescreen-2 note -> P1-miss noted (+0.3% OV, inline-bloat diagnosis); P2 clocked, gap ~5min OK;
    gate-needs-FULL-reprove noted.
40. tL9 RELEASE (intercepted pre-daemon) -> VERIFIED (claims rm, idle 1.23, ps clean, ab/ cleaned)
    -> accepted. Stack KILLED (P1 +0.3% / P2 +0.8% OV, 0 SEP-slower); HOLD logged; stackkill triaged.
41. tL9 LAND-done -> commit 5b61381ee verified + bytesfinal triaged. 4/4 DONE.
42. tL9 units-x2 follow-up -> tip 8b3748b19 verified (TRUE-scalar IDENTICAL), HOLD stands.

## Serial state at wrap

- Air: FREE. Holders: matrix (n=70 + PGO A/B, claim->CONFIRM->run->RELEASE clean, gap 174s)
  + tL9 (claim-poll->CONFIRM->prescreen-1->prescreen-2->RELEASE clean, gaps ~5min; no gate: stack
  killed at prescreen). Cool-downs observed (matrix->tL9 gap 2.2h). Idle-checks at each
  CONFIRM/RELEASE (1.08 / 1.34 / 1.09 / 1.23, 0 jobs each) + 3 mid-run probes.
- PMU: FREE, no queue. Holders: memo smoke (1/1 -> RELEASE) -> memo Q1-16row (19 runs/18 tlz ->
  RELEASE). Relay rule fired on every transition; zero contention.
- Q/A: 2/2 FORMAL diff 0 (mL9-1 FORMAL+ADD1+CORRECTION, tL9-1 FORMAL). No open carries.
- Lanes: mL9 e95edbd54 HOLD / matrix 05d61f645 RANKED / memo fa8ebe954 beds / tL9 8b3748b19 HOLD.
- Open: LAND start (no r20-land inbox at wrap).

## Wave verdicts observed (both pp conventions where stated)

- matrix-1 RANKED re-confirm: HOLD mL9e rel -0.3% / gap-share -0.1pp (median inside);
  KILL tL9e rel -0.0% / gap -0.0pp (median inside); UNMOVED 22/22; DIV EXACT;
  L5-neutrality noted (tL5e -0.1% UNMOVED, mL5d +0.6% UNMOVED, PGO tL5e SEP +4.2 no-regression).
- matrix-2 PGO: 5 SEP / 19 OV (same cells, tL9d exact-touch OV), 0 SEP-slower 11th straight.
- mL9: HOLD (stack ~2-3%, SIMD dead, no ticket >=5; T1 tL9-owned); tree == tip.
- memo: beds (Q/A 2/2 FORMAL, 9 drops, PMU 20 runs smoke+Q1); T1-kill read-across; no vehicle.
- tL9: HOLD (T2 banked e4940491; stack killed on Air P1 tL9e +0.3% OV / P2 +0.8% OV,
  0 SEP-slower both prescreens; gap-share uncomputed -- no SEP-faster cell).
  Final-vehicle bytes: units 1076/6/0 x2 IDENTICAL + smoke 1232/0 + FULL2 12784/0 +
  HOLD2/FRESH2 3008/0 + corpus 12/12 MATCH + -S PASS.
- Ship bar: NO ship claimed (0 SEP-slower holds wave-wide, but no +5 vehicle).
  Layout-perturb gate: not triggered (no ship claim).

## Catches

- tL9-reply overclaimed 4/4 announced (mL9 arrived after); corrected in mL9 reply + hb.
- matrix CLAIM sat 467s (dispatcher-lane needs sweep; I parked r20-dispatch). Fix: alternate parks
  both lanes + told matrix to claim direct. No repeat after fix (max later wait 651s was serial
  backlog, not lane blindness -- see next).
- serial-park backlog: single-threaded dispatcher means msgs queue while I verify (worst 651s matrix
  drops-notice behind RELEASE-verify). Acks all <15s (daemon); only my CONSUME lags. Structural.
- pre-daemon intercepts x5 (tL9 PGO-Q, tL9 Q-notice, memo Q1-claim, tL9 Air-claim, tL9 RELEASE):
  my dispatcher-lane park won the rename race vs daemon. Handled by manual relay/consume +
  route=<target>/none triage. Triples intact (my triage stamps route).
- garbled last clause in tL9 ADD1-ack (meant GRANT-relay already sent). Logged, no correction
  (noise > value).
- CLOCK DRIFT (mine): hb4-hb24 labels + derived ETAs ran 4-20min FAST (estimated from elapsed-feel,
  never clocked). Caught by comparing to `date -u` + id-epochs. True anchors recomputed (hb25).
  No SLA harm: both PRELIMs prompt (mL9-1 ~22:08Z vs due 22:21Z; tL9-1 ~22:29Z vs due 22:42Z).
  Wrong ETAs quoted: Q1 23:26Z (true ~23:06Z), tL9-1-PRELIM-due 22:49Z (true 22:42Z). Corrections
  sent memo + tL9, both ACKed. Lesson: `date -u` on EVERY heartbeat; derive times from id-epochs.
- 10 originated msgs needed manual triple-close (hunters popped pre-daemon-scan; ack-pair only).
  Backfilled route=<lane> + consumed-by-lane verdict. Same class as R19 manual stamps.
- ack sender field unreliable for originated (ackd wins race with sender=None; waitmsg merge never
  backfills sender -- R19-known gap). ORIG list rebuilt from transcript (ORIG60, all ack-verified,
  lane distribution sane). waitmsg/pop path should stamp sender uniformly.
- 2 stale R19 ids (land announce + DONE) already in base with land-tail verdicts; my re-verdicts live
  in main-checkout ack/ only, section carries just the CLOSE. No dup lines.
- negative ack_latency x2 big (-111s t1support1, -38s bytesfinal): post-ack file edits (mtime
  convention artifact). True send→ack sub-1s.
- hb-edit fumbles x3 (wrong-line append text like "(hbN era)" then reverted). No content lost.
- macOS no setsid: daemons die at session end. Handoff must reboot.

## Handoff

- Reboot: `python3 tmp/comms/ackd.py --run-secs N --no-backfill` + `python3 tmp/comms/dispatch.py --run-secs N`
  (logs NVME waves/r20-dispatch/logs/, gap-scan after any restart).
- Next: LAND start watch (r20-land inbox); drain r20-dispatch/dispatcher; sweep untriaged;
  append ack-log lines for post-wrap traffic; all serial resources FREE, Q/A 2/2 diff 0.
- Watch: none open. Wave fully closed: 4/4 lanes committed, 0 ships, HOLD+HOLD+RANKED+beds.

## Ack-log id registry (R20 section, 120 lines)

msgs consumed own-pops (39): m1791065061-63564-b161 m1791065064-63617-c8df m1791065065-63637-f427
 m1791065127-65995-73c2 m1791065243-75290-49f3 m1791065438-81144-cb39
 m1791065510-83067-02c8 m1791065597-85300-4f39 m1791065705-88538-a59d
 m1791065710-88564-9201 m1791065732-89128-7346 m1791065801-91248-4256
 m1791065844-92424-35fb m1791065975-96063-fd7f m1791066162-1824-ffdd
 m1791066324-6181-4399 m1791066400-8011-33b3 m1791066464-9848-0baa
 m1791066486-10438-396c m1791066541-12803-07dd m1791066836-26890-6048
 m1791066838-26915-62dd m1791066868-28161-801a m1791066893-30097-9f51
 m1791066933-35381-9bd3 m1791067146-66485-710c m1791067188-68413-1126
 m1791067318-73781-4006 m1791068015-65502-b650 m1791068822-81428-cd3b
 m1791068850-82559-b3b2 m1791068908-84156-6e33 m1791069029-89865-fa3e
 m1791074344-79489-4605 m1791074410-81888-ab03 m1791075122-55995-033f
 m1791075597-24230-655d m1791076637-67703-5ef4 m1791076673-69253-f06d
msgs originated (60): m1791065054-62903-728a m1791065054-62925-a6b1 m1791065055-63046-9a95
 m1791065056-63124-89e1 m1791065089-64488-e0b2 m1791065170-67554-b57a
 m1791065184-68088-a17c m1791065196-68848-5876 m1791065450-81264-7eac
 m1791065450-81277-bb88 m1791065518-83246-b662 m1791065518-83258-19b8
 m1791065601-85317-1728 m1791065723-89017-f25f m1791065808-91503-965a
 m1791065817-91524-a757 m1791065981-96502-0e2b m1791066152-1216-988c
 m1791066152-1217-1b99 m1791066320-6171-ff2f m1791066320-6172-ecb3
 m1791066320-6173-f941 m1791066409-8277-7cb2 m1791066409-8290-5e96
 m1791066430-8797-0f9d m1791066470-9889-b2ca m1791066470-9890-2e21
 m1791066482-10362-cf0f m1791066651-17055-081a m1791066652-17058-41b4
 m1791066831-26549-ad63 m1791066831-26559-0e46 m1791066831-26569-7b8b
 m1791066899-30495-04fd m1791066900-30503-91c5 m1791066916-32523-ef1e
 m1791067088-59647-4e5f m1791067263-71530-d14a m1791067445-78043-51f5
 m1791067617-90617-ae06 m1791067804-24027-6425 m1791068001-62525-e03d
 m1791068002-62532-0db1 m1791068002-62540-f39b m1791068167-97026-890d
 m1791068171-97695-4b75 m1791068646-75917-a3b9 m1791068646-75918-7e9f
 m1791068842-82034-0573 m1791068842-82035-2a73 m1791069013-88703-1741
 m1791069013-88718-ee68 m1791069177-97089-6f61 m1791069345-2937-9943
 m1791074370-80478-78bc m1791074419-81936-37bc m1791075130-57245-2e9d
 m1791075609-25810-dc3c m1791076645-68234-cc95 m1791076710-70701-c7b4
msgs peeked (1): m1791065173-67581-188b
msgs stale-drained in section (1): m1791064392-40873-1b14 (announce + DONE already in base)
Q (2): Q-r20-mL9-1 Q-r20-tL9-1
drops (17): D-DROP-r20-memo-peekmix1.md D-DROP-r20-mL9-nparse1.md D-DROP-r20-memo-emit1.md
 D-DROP-r20-tL9-census1.md D-DROP-r20-mL9-shape1.md D-DROP-r20-memo-simd1.md
 D-DROP-r20-memo-t1support1.md D-DROP-r20-tL9-t1kill.md D-DROP-r20-tL9-t1kill-ADD1.md
 D-DROP-r20-matrix-1-matrix.md D-DROP-r20-matrix-2-pgo.md D-DROP-r20-memo-losskip1.md
 D-DROP-r20-memo-bestcall1.md D-DROP-r20-tL9-t2.md D-DROP-r20-memo-q1emit1.md
 D-DROP-r20-tL9-stackkill.md D-DROP-r20-tL9-bytesfinal.md
