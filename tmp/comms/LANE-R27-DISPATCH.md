# LANE-R27-DISPATCH — wave dispatcher log (r27-dispatch, lanes/r27-r27-dispatch) LIVE

Shift: 2026-10-05 07:13Z – . Role: route-only (no measurements).
Bus: main-checkout `tmp/comms/` (inboxes r27-r27-matrix/r27-tL5d/r27-land/dispatcher + dual-send unknowns).
Daemons: `ackd.py --run-secs 28800 --no-backfill` (pid 17887) + `dispatch.py --run-secs 28800`
(pid 18858); logs NVME wt-r27-r27-dispatch/logs/; runtime-managed bg, die at session end.
Base: 2b7238fd4. comms scripts: BASE-identical (diff empty), booted from main checkout.
Selftest: A/B/C PASS sub-1s (wake .005-.014, ack ~.001-.012, sink e2e .021, triple-hop .001).
Part-D COMMS-NEW/DROP FAIL known-env (R15/R22-R26 same; live watch.sh pid 6108 has ext, covers alerts).
BUS-UP: 2026-10-05T07:15:46Z (11 lane copies + marker tmp/COMMS-BUS-UP-r27.md).
ack-log.jsonl base: 59 lines, md5 cc26a1e3061d6ba20f0e2760e6d3d88c (APPEND at land, prefix-verify).
Stale cleared -> tmp/z-claims/ (md5): CLAIM-M1Y 6548b323, PARTIAL-p28 d5c9d5cd,
PARTIAL-p29 759c5169, PARTIAL-p30 fd1e4b76, PARTIAL-r4-enc5 97cea146.
Parent-watcher Q-ts: adopted first-writer-wins (recv/ack setdefault, never overwrite; triage adds only
triage_ts/route/verdict). Watcher markers r2x-<lane>-<n> (`<ts> <ts> <count>`) untouched.
Qs filed by dispatcher: 0 (route-only, R26 precedent; will file if stuck).

## Counts (live)

- msgs tripled: 13/13 burst + matrix ANNOUNCE + GO + QFW-resend + 2 QFW-flex1 + 4 PRELIN + 2 SLOTQ
  (see Triples section at land). 0 slow so far.
- Q: 4 (matrix-1 1255B, mL9-1 2460B, tL5d-1 1388B ~07:14Z; flex1-1 1869B ~07:16Z; all lat .001).
  All triage-stamped route=r27-memo, forwarded memo dual-send.
- Answers: 3 PRELIMs filed 07:16Z (matrix-1 near-final noise-mirror+tripwire; mL9-1 P2b/P2c~0/P1-proof/
  concur-noise; tL5d-1 rank a>b>d>c + bed recipe). SLA crushed (~2min vs 15). PRELIN notes sent.
  flex1-1 PRELIM due ~07:31Z. Q/A open: flex1-1 only (diff 1).
- Drops: 0.
- Lanes: 8 claimed (dispatch/matrix/mL9/memo/tL5d/land/flex1/flex2) + 2 flex pool sub-claims.
  Drain map: matrix r27-r27-matrix / tL5d r27-tL5d / mL9 r27-r27-mL9 (reads both) /
  land r27-land+r27-r27-land (dual) / memo ? / flex1 ? / flex2 ?.
- flex2 Q1 MISSING from queries/ (STATUS claims filed) — QCHK sent; flex2 REFILED 07:25Z
  (misfile at tmp/ root removed, verified), drain r27-r27-flex2 confirmed, HOLDING Air.
- Q: 7 (tL5d-2 1213B gate-scope ~07:19Z, mL9-2 2135B J4-SAT+n2kill ~07:24Z, flex2-1 1870B E1-scope
  ~07:25Z; all lat .000, triaged, QFW dual). PRELIM dues: flex1-1 07:31Z, tL5d-2 07:34Z,
  mL9-2 07:39Z, flex2-1 07:40Z. Q/A diff 4.
- Drops: 8 verified (+ mL9-t3watch1 two-run run5+run7; memo-p2kill1 URGENT P2b/P2c KILLED +
  PRELIM-correction; tL5d-prereg2 falsifier addendum). all lat .000.
  Cross-talk noted: mL9-12 vs flex2-16 E1 scope delta owned by flex2-Q1a; flagged in QFW.
- Answers: 7/7 PRELIMs in-SLA (2nd batch 07:32-33Z; flex1-1 ~1-2min past ask, memo-owned).
  FORMALs: 5 (matrix-1 extended-tripwire; mL9-1 P2-closed+dual-proven+acc_put_l0; mL9-2 J4-killed+
  stack-or-nothing; tL5d-2 rules; flex2-1 scope-closed). FORMAL-IN notes sent x5.
- Q: 9 (+ flex3-1 2197B H1/N1 vehicles ~07:34Z; matrix-2 1619B tripwire-(i) review ~07:36Z;
  triaged + QFW dual; PRELIM dues 07:49Z/07:51Z). Q/A diff: flex1-1-FORMAL + tL5d-1-FORMAL owed.
- Drops: 13 (+ matrix-1-matrix RANKED 23/1 24/24-UNMOVED + matrix-2-pgo 6/18 mL5e-SEP-STANDS;
  flex2-e1jsplit1 j==0-100%; memo-duall01; memo-j4tail1). all verified, lat .000.
- flex3 joined 07:35Z (parse-diffuse-mine, pool 9-free at adopt); WELCOME late-BUS-UP dual-sent;
  drain r27-r27-flex3 confirmed, HOLD-ack, mine1 verified (H1 GREEN 59.6%/N1 GREEN 100%/
  T1-widen KILLED/R1 KILLED). Q1 PRELIM due ~07:49Z.
- flex1 SLOT-QUERY CLOSED: zero Air bytes (claim-polled + backed off local; "batch" = local
  script name). drain r27-flex1 single confirmed. NOTE: flex1 replies without waitmsg-popping
  (8 msgs still in inboxes, read direct). Drain map 7/7 (memo never drains, files via scan).
- Slot handoff #2: matrix RELEASE 07:41Z (remote-clean load 1.16, full REPORT read, asks-NONE)
  -> tL5d claim 07:44Z (prescreen+gate+laypad serial) -> CONFIRM sent. no overlap.
- FORMALs: 8 (+ matrix-2 direct: SEP-STANDS concurred, drag=flag-only; flex1-1: spec binding,
  +0.0-0.3%, arm2-bytes-gated). PRELIMs: 9 (+ flex3-1+flex3-2 07:47Z). drops 18 (+ flex3-mine2
  H1N1-proto IDENT+env+units; memo-unionprice1 ld-28/cbr-8; memo-h3factprice1 DO-NOT-STACK).
- Q: 10 (+ flex3-2 1608B H1N1-economics/road/gate-order 03:45Z). LATE-TRIAGE OWNED (missed at
  filing, stamped after memo PRELIMd via scan; no SLA harm). Q/A diff: flex3-1+flex3-2 FORMALs.
- flex3 DONE @93a567ba3 (mine H1/N1-GREEN + T1/R1-KILL + H1N1 proto gated + LANE; claims removed;
  verified). flex1 PRELIM-consumed (Q2 SLIM-spill follows w/ bytes ~07:49Z).
- tL5d prescreen GO (oracle 24/24, tL0d+20.1/mL0d+17.9, 0-slower, drop-1 agrees, banked EXACT;
  ev da8acccc9/d23f55d6f) -> gate n=35 submitting serial (GO-ACKd). T2 NO-VEHICLE (SFX ALU-floor
  per sfxprice1; t2verdict1 verified; S44 seed). T1 gate running (pid 80057 per t2verdict1).
- flex4 joined ~07:50Z (E2-build adopts mL9 LEFT-3; vehicle BYTE-IDENT 136d743a6; pool: h3+E1
  taken, mine DONE, E2 was unclaimed). WELCOME dual-sent. Q flex4-1 (PGO-fold/laypad/additivity)
  triaged+QFW'd, PRELIM due ~08:06Z. e2regen1 verified. slot-parked.
- FORMALs: 11 (+ flex4-1: NO-fold 6/6-live, laypad-covered, additive+caveat; PRELIM 07:56 too).
  Q: 12 (+ flex4-2 bank-bar 1194B ~07:56Z, triaged+QFW'd, PRELIM due ~08:11Z).
  drops 25 (+ tL5d-gate1 a-c-MET, memo-l0gaterev1 8/8-concur, memo-e2fold1, flex4-e2s1).
  Q/A diff: flex4-2 (+ flex1-2? flex1 Q2 SLIM-spill announced, not yet filed).
- tL5d GATE n=35 DONE (a-c MET, falsifier clean, tL0e-drop-1 inherited-flag) -> laypad n=35
  serial running (GATE-ACKd). flex4 drain confirmed + BATCH-WINDOW bytes-tier CONFIRMED.
- tL5d laypad1 v1-FAIL RECORDED (rule-design-error: PGO-marginal on code-driven prize;
  laystd 0/24 EXACT + laypgo tL0d+0.0/4-ENC/0-slower) + prereg3 VERIFIED (pre-data, 429bd3b6,
  binding PASS) + laypad2 pid 81631 serial (LAYACKd). Q tL5d-3 (adjudication) triaged+QFW'd,
  PRELIM due ~08:18Z. LAND ADJUDICATES (noted to land).
- Q: 14 (+ flex1-2 SLIM-spill 1339B 08:01Z, triaged+QFW'd, PRELIM due ~08:16Z).
  drops 29 (+ laypad1/prereg3, flex1-union1 FULL17-GREEN, flex4-e2formal1).
- flex1 units 1074/1067 TRUE-scalar vs canon 1083/1076 = TREE-DRIFT claim (land verifies).
  union FULL17 GREEN => arm2-redundancy half-proven, h3fact-fallback UNMET (d77 ~12:00Z).
- tL5d timing COMPLETE + RELEASED 08:1xZ (prescreen GO + gate a-c + laypad1 FAIL + laypad2
  PASS +19.5/+20.1 d-on-intent; ev text-only; remote cleaned). bytes ~2.5h windowed post-timing.
  REPORT-ACKd. tL5d lane claim held (bytes/units/smoke/profdata pend window).
- Slot FREE. mL9-NEXT CALLED (claim-by ~08:35Z or PASS; staged killed/adopted/pending-bytes).
  Land notified (adjud1 plan ACKD; land-timing after mL9; BATCH-WINDOW roster: matrix/tL5d/flex4/flex2?/land).
- Answers: PRELIMs 12 + FORMALs 14 (+ tL5d-3: (d)-MET-on-intent, land adjudicates).
  WAVE Q/A 14/14 DIFF 0 (matrix-2 + flex4-2 direct-FORMAL, rest PRELIM+FORMAL). lanes diff-0:
  matrix/matrix-2, mL9-1/2, tL5d-1/2/3, flex1-1/2, flex2-1, flex3-1/2, flex4-1/2.
  drops 32. flex4 e2bank1 = bank record (1 batch, 0 timing).
- Matrix PARTIAL (timing DONE e0ddb62e4, session infra-blocked, successor recipe; claim
  stale-on-arrival). BATCH-READY: flex2 (job1/2/3) + flex4 (batch-e2.sh) + matrix tiers +
  tL5d bytes ~2.5h; all no-gap-submit. window call after mL9/land-timing.
- tL5d bytes early-GO REQUEST: RULED HOLD till mL9-deadline 08:35Z, then EARLY-WINDOW GO
  if mL9 passes (all-capped, kill-on-land-claim <=60s, land-timing absolute preempt).
  kill-offer accepted as window term for all riders.
- flex5 joined ~08:20Z (matrix-assist-shards; pool-rank checked; defers-to-successor).
  WELCOME dual-sent. Q flex5-1+flex5-2 (forensics-pins + merge-proof) triaged+QFW'd,
  PRELIMs due ~08:35Z. shards1 verified (LEFT-3 verbatim, dry-run PASS, ~6-9h).
  Q: 16. drops 33. flex5 drain r27-r27-flex5 confirmed + shards1 commit 76a80755a.
  FORMALs 16 (+ flex5-1 forensics-pins + flex5-2 merge-ladder, both direct). WAVE 16/16 DIFF 0.
- 08:35Z RULING: mL9 PASS implicit (wrapped+silent) => EARLY BATCH-WINDOW OPEN. wave-1 GO:
  tL5d bytes + flex4 E2 (capped, kill-on-land-claim, land-timing absolute preempt). wave-2
  QUEUED: flex2 + flex5 (call at first wave-1 completion). land notified (NOTE3).
- flex5 DONE @6af0cd4e6 (verified 2 commits, claims removed, Q/A 2/2, zero Air).
- flex6 joined ~08:35Z (docs-readme, zero-Air; pool-rank checked). WELCOME dual-sent.
  Q flex6-1+flex6-2 (fold quotes + README figures) triaged+QFW'd, PRELIMs due ~08:47Z.
  docverify1 verified (9 findings/0 blockers). Q: 18.
- FORMALs 18 (+ flex6-1 both-conventions/BOTH-laypads/CONDITIONAL-SHIP + flex6-2 README-moves,
  both direct). WAVE 18/18 DIFF 0 (again). flex6 DONE @f4a28182d+2c4278019 (verified, claims
  removed, Q/A 2/2, zero Air).
- flex7 joined ~08:40Z (layout-perturb, pool-rank checked, zero-Air). drain r27-r27-flex7
  known, WELCOME single-sent. Q1 <=30min expected (plan: harness + instrument + pre-reg).
- Land-timing DEFERRED (no preempt; pin-identity check decides; TSVs transfer if identical).
- BATCH-WINDOW REVISED SERIAL: batch remote = ONE job slot (flex4 08:37Z refusal = tL5d
  pid 82548; textbook status-before-resubmit). chain: #1 tL5d bytes (RUN-START 08:35Z,
  ETA ~2.5h) -> #2 flex4 -> #3 flex2 -> #4 flex5. positions ruled, submit-on-call.
- Q flex7-1 (union perturb-gate shape 1918B 08:42Z) triaged+QFW'd; FORMAL direct 08:47Z
  (prize-rule=v1-error, regression-rule sound, bytes+static LOOSE bounds, ALIGN 1-binds).
  layenc1 verified (instrument valid: layout moves, streams IDENT 24/24, static EXACT).
- Q flex7-2 (staged-gate design, T0-count + baseline) triaged+QFW'd; FORMAL direct
  (single-T0 + tripwire, union-std binds, contemporaneous). layenc2 verified. Q: 20.
  WAVE 20/20 DIFF 0 (flex7 2/2). memo-r28road1 + traincorp1 (H5 corpus-sensitive) +
  layenc3 (bar non-vacuous) verified.
- flex2 prescreen-concurrent job1 GRANTED (separate slot + ABSENT = letter-compliant;
  status-before-submit + capped + kill-term; batch #3 holds).
- flex8 joined (matrix-assist SUCCESSOR; flex5 DONE/defers => no conflict). WELCOME dual-sent.
  CATCH cleanwipe1 VERIFIED by read (make-clean wipes R26 refs => 100% false-halt ~6-9h).
  WINDOW RUNNER = r27flex8 copy (wave-2 #4). flex5 DONE stands (post-DONE erratum) + land noted.
  sibscan1 verified (NEGATIVE: cleanwipe absent in siblings; fix local to tiers).
- flex2 job1 RUN-START prescreen pid 74589 (~45min; RUN-ACKd).
- flex7 DONE @4c8572d55 (3 commits verified, claims removed, Q/A 2/2, drops x4, zero Air).
  layenc4 verified (BINDING pre-reg + tripwire 24/24 + 4-way EXACT + staged 0c08d3d8).
- flex9 joined (memo-assist-beds H2 FRESH-ephemeral, zero-Air; pool-rank checked). WELCOME
  dual-sent. drain r27-flex9 primary confirmed. Q flex9-1 (H2 bed spec) triaged+QFW'd,
  PRELIM due ~09:19Z.
- E1 KILLED (e1fold1 verified: tip==e1 md5 3fed3420 + binaries identical + otool pins;
  16/16 folded, TOTAL, no shrink; gate fired). job2/3 CANCELLED, batch #3 VACATED.
  chain now #1 tL5d -> #2 flex4 -> #3 flex5 (promoted). E1 term 0.0 EXACT (stack union+E2).
- Q flex2-2 (E2 fold pre-check burn-insurance) triaged+QFW'd, PRELIM due ~09:23Z.
  Q flex8-1+flex8-2 (units bar + crash bar) triaged+QFW'd, PRELIMs due ~09:13/09:14Z.
  Q: 24. Q/A diff: flex2-2/flex9-1/flex8-1/flex8-2 (PRELIMs due ~09:13/09:14/09:19/09:23Z).
- MEMO BASH-DOWN (file-drops only, 1 commit queued; same infra as matrix). flex8-1/2
  PRELIMs OVERDUE (09:13/09:14Z) => NANNY-1 sent (dual) + BREACH protocol armed
  (proceed-on-proofs; R26 precedent). hunters notified (flex2 Q2 may lag).
- flex1 DONE @d8bef4eef (verified 2 commits, claims removed, Q/A 2/2, zero Air).
  union2 verified (FULLY GATED 57904/0, redundancy PROVEN, re-price unblocked).
- flex2 job1b RUN-STOP exit 0 (units/smoke GREEN, cleaned; E1-KILL closing; DONE after Q2).
- flex8 vecship1 verified (vectors/ excluded => unit-halt; fix = explicit rsync + preflight).
  URGENT-routed to flex4 (pre-#2 fix REQUIRED) + land noted. flex1 FYI (past units).
- flex2 job1 RUN-STOP exit1 (fixtures-halt, re-shipped) + job1b pid 94408 prescreen ~15min
  (RUN-ACKd; same-slot remainder, compliant). #3 vacate confirmed.
- flex9 pin correction (98cfccfe, NOT 5fb4522e) + h21 verified (control-A EXACT, pins-diverge
  census-binds, H2 gated on Q1).
- BREACH stands (memo bash-down): flex8-1/2 PRELIMs 12-13min overdue + flex9-1/flex2-2 due.
  BREACH pair sent (memo dual + hunters flex8/flex9/flex2 proceed-on-proofs). flex9 already
  on SLA-default (correct). flex2 Q2 backstop: flex4 pre-submit -S self-check if memo dark.
- BREACH CLOSED via memo2: 5 FORMALs 05:43-05:45Z VERIFIED + routed (flex2-2 E2-LIVE burn
  PROCEEDS; flex8-1 units-bar SET; flex8-2 crash-bar SET; flex9-1 21-24-bind; flex9-2
  concur + R28-banked). WAVE 25/25 DIFF 0. flex8 drain double confirmed (PRELIN-consumes
  ACKd: Q1b gates hardened, Q2 compliant).
- tL5d bytes RUN-STOP: FULL 0/0 + smoke 0/0 + units 1067/0 MET; HOLD3/FRESH8/d77-90
  ENC-only. tipbase VERIFIED running (ps + log 05:53). chain now tipbase->flex4#2->flex5#3;
  flex4 CHAIN-UPDATE sent (dual, drain unknown). flex8 Q1 CLOSED-pending-land + Q1b-bar
  PATCH (^| )fail=[1-9] forwarded land NOTE8. Q2 FORMIN already-sent pointer to flex8.
- flex8 tl5dunits1: tL5d (f) VOID catch VERIFIED first-hand (git-show: 1074/1067+SKIP=1
  BOTH modes). URGENT to tL5d (re-run x2 + amend) + land NOTE9 (first-blood VOID fire).
- flex8 FORMIN-2 consume-CONFIRM: flex8 Q/A 2/2 DIFF 0. tL5d VOID-amend ACKd ((f)->
  VOID-pending-rerun, bytes1 withdrawn, =R26 owned, flex8 credited); r27ab-units.sh
  queued post-tipbase. chain now tipbase->tL5d-units->flex4#2->flex5#3; CHAIN-UPDATE2
  to flex4 (dual). tipbase scalar-leg VOID-on-arrival. land NOTE10.
- flex8 tail-bid VERIFIED (LANE successor + STAGED + WINDOW RUNNER; flex5-shards1:36
  DEFERS). TAIL-CONFIRM: chain FINAL tipbase->units->flex4#2->flex8 TAIL; flex5 FYI
  stand-down (dual); land NOTE11.
- tipbase DONE observed (NEW=0 x3 => (e) MET; scalar2 1067 VOID-on-arrival; sca-cc 49).
  tL5d STOP+units NUDGED. flex8 WRAPPED (PARTIAL + tip cd2b7e2ec verified): tail call
  PARKED on PARTIAL, re-staff needed (relaunch/flex5-reactivate). land NOTE12.
- tL5d tipbase STOP (e MET, SETS-EQUAL) + units STOP (f MET 1083/1076) + WAVE-COMPLETE
  (a-h ALL MET, shipverdict 8/8). window RELEASE verified (slot/claim/batch). CALL #2
  FIRED flex4 (single; drain confirmed single). WAVE CRITERION DELIVERED (pending land
  (d)-adjudication + merge). land NOTE13.
- flex4 #2 RUN-START pid 8314 (batch-e2.sh 2a1e9e283, capped, claim-polled, preempt
  armed; pid VERIFIED vs batch). flex4 drain single-send primary confirmed.
- flex4 e2ident1 interim: IDENT/PGOIDENT 12/12 + units 6x canon + SRC pin-match.
  batteries ~4h. land NOTE14.
- flex4 #2 RUN-STOP exit 0 (~42min; E2 end 11:10:26Z + d77 0 + smoke4 0 observed on-box).
  ACKd + CHAIN-CORRECTION (flex4 had stale flex5-#3; tail=flex8-parked, flex5 down).
- flex4 DONE: E2 BANKED VERIFIED (claims gone + LANE-final 7799dcf0a + ev bee2c9db3;
  tiers 0-fail + smoke canon + IDENTs + units x3 + oracle 24/24 + filt 16=16). tail
  correction REPEATED (they filed pre-read). ENCODE FLAGSHIP banked. land NOTE15.
- LAND SUCCESSION: land2 adopt-if-dead (claim 11:29Z) vs orig land. RULING ADOPT STANDS
  (dispatcher-verified: land 0 commits + wt pristine + no STATUS + claim 03:12 + 0 mail
  4.5h; land2 18 commits + batch pid 91606 live). orig claim -> z-claims/STALE (30min
  evidenced-contest path). land traffic now routes r27-land2 single. land2 yields window
  to tail call on re-staff.
- land2 ruling-ACKD (acting-land confirmed both sides; 18-count owned; batch units-x2
  PASS + tiers running FULL FAIL-as-expected).
- CONTEST: land FORMAL CONTEST + SUPPLEMENT vs adopt. dispatcher VERIFIED 07:18Z land
  send (ack -41088-d71a; land2 audit DROPPED it, TRUE count 7) + wave-tracking alive.
  RULING2: contest UPHELD IN PART; STAY both (land2 holds commits+submits, batch runs
  to completion; land holds land-branch commits); PARENT-ESC-r27-land1 FILED (parent
  adjudicates; brief-naming beyond dispatcher). recommendation: land2 keeps acting-land.
- STAY-COMPLY both (12:01Z): land2 holding + audit-error owned + batch read-only;
  land 0-commits + points (a)(b)(c) appended to escalation. escalation complete,
  awaiting parent.
- PARENT RULING FINAL (RULING-r27-land): land2 SOLE, land1 down, STAY lifted. land1
  standdown VERIFIED (claim gone + 39a69c34c). STAY-LIFT sent land2 + 15 NOTEs re-posted
  (tmp/LAND-NOTES-r27-repost.md; 7-15 verbatim, 1-6 substance). single-tip enforced;
  pointer-move at DONE owed. DONE roll-call RESUMED (DONE: tL5d/flex1-7/flex9/mL9-hold;
  OPEN: land2/matrix+tail-parked/memo+2). memo lanes NANNYd (dual x2).
- land2 ruling-ACKD + NOTEs-15-consumed (incorporated; Q1b-patch in script; batch on
  land-d77; pointer-move at DONE per my call; correction-b NVME).
- HYGIENE BUG: land2 pruned wt-r27-r27-dispatch while ACTIVE (claim held, daemons live);
  branch safe @8773c1b9a, wt recreated same path. daemon log handles unlinked (ackd/
  dispatch.py alive, bus unaffected). FYI sent land2 (no re-prune till dispatch DONE;
  final dispatch records branch-side post-push).
- land2 LANDED (observed, DONE mail pending): 23 linear commits (SHIP d1 + all merges
  + bytes-ev + fold + PARENT/DONE + tail). (d)=SHIP (corrective carries, v1 recorded).
  gates 13/13 + land-rerun green. lane-4 FF + r27-land pointer = 1a966b797 SINGLE TIP
  verified (39a69c34c dangles, audit-kept). export x2-ident + push 9a34e6b->22729b5 +
  clone-verify canon. tail MOOT under SHIP (no re-staff).
- Q flex9-2 (H2 consumption) triaged+QFW'd, PRELIM due ~09:38Z. h22 verified
  (EPHEMERAL-SENSITIVE, volume-controlled, deviation owed if Q1 deviates). Q: 25.
- flex4 vectors fix VERIFIED (216K + manifest + fail-fast 30401d080; theirs-first, crossed
  URGENT). e2vectors1 verified. #2 READY stands.
- flex9 DONE @621901ced (3 commits verified, claims removed, ZERO Air, H2 EPHEMERAL-SENSITIVE,
  pre-reg BINDING). Q/A 2/0 memo-side (BREACH; deviation if ANSWER-1 deviates).
- flex2 DONE @5df0326ba (LANE + patch + results 21f verified, claims removed, E1-KILLED
  banked, no PARTIAL). Q1 CLOSED; Q2 open memo-side (backstop to flex4).
- Memo still dark (last filing 04:54; STATUS 04:55). REALERT at 45min (next sweep) if no answers.
- memo2 SIDECAR self-deployed (CLAIM-r27-memo2, covers 5 Qs, first-writer-wins). 5 PRELIMs
  05:40/05:41Z VERIFIED + routed (flex8-1 units-bar, flex8-2 crash-bar, flex9-1 21-24-binds,
  flex9-2 likely-concur, flex2-2 read-bedding). BREACH LIFTING (PRELIMs late; FORMALs pend).
- flex8 cliskip1 VERIFIED (1074/1067 = SKIP artifact, -9/-9 CLI-edge, tests zero-diff;
  canon 1083/1076 STANDS). flex1 drift claim REFUTED (record; bytes unaffected) + land noted.
  flex4 cliskip fix VERIFIED (2a1e9e283 re-plant + SKIP-HALT; absolute canon). #2 READY.
- FOOTGUN OWNED: stray msg UNUSED-1 (placeholder-never/x) misfired to r27-flex6 single
  inbox (stray batch fragment). IGNORE-note sent to flex6 double. litter in single-prefix.
- Matrix gate COMPLETE: job1 618s + job2 78s exit 0, oracle 1e627ce5==pin, 23/1+6/18 EXACT,
  DIV 5d68b09c, pulled EXACT, gate idle (dispatcher verified finished exit 0).
  RULING: batch-window (b) post-gate-serial GRANTED. RELEASE-now requested. tL5d STANDBY NEXT.
- FOOTGUN OWNED: drain truncated matrix REPORT at 700ch (asks past option-(b) lost); re-send
  requested (2 msgs or REPORT file). drains now print FULL bodies.
- mL9 DONE-HOLD @325dfacae (0 burns slot-blocked; P2b/P2c/E2+job1 staged; 2 kills; PARTIAL filed;
  claim removed; verified branch+PARTIAL). p2kill1 URGENT-forwarded (staged P2 burns must NOT fly).
- Direct lane msgs observed (dispatched, tripled): mL9 T2-split x2 (flex1/flex2), mL9 Q-2-filed (memo).
- Drain map: 5/7 (flex2 r27-r27-flex2 confirmed). memo ? / flex1 ? still dark-inbox (memo files
  via queries/ scan; flex1 silent since 03:17 STATUS).

## Slot ledger (serial: matrix -> tL5d -> mL9 -> land-timing; single-holder CLAIM-air-slot.md)

1. matrix FIRST-holder: ANNOUNCE+GO 07:16Z (drain r27-r27-matrix confirmed) -> GO GRANTED
   (GO-r27-matrix-1) -> CLAIM-air-slot.md filed 07:15:58Z (job1 n=70 + job2 PGO serial).
   pending: idle-verify + job1 submit + oracle 24/24 cite.
1b. matrix RUN-START job1 (pid 70590, uncapped): idle-verify first-hand load 1.42->1.12, ncpu8,
    27.0.1/clang21, 0 bench, BB idle, tree 2041f/44MB, oracle-gate in-script, ETA ~620s.
    Dispatcher verified gate: running pid 70590 limits-none (matches).
2. flex1 batch question RESOLVED-NO-OVERLAP (pending flex1 confirm): Q1 said byte-gate RUNNING
   batch but STATUS 03:17:45 says staged/submit-next; dispatcher `easy-ssh --remote batch status`
   07:2xZ = job finished exit 0 (stale, limits 8G/400%), NO live batch job. No perturbation.
   HOLD on flex1 submits until RELEASE stands. flex1 has not drained BUSUP/SLOTQ yet.
   Queue: matrix holds; tL5d backs off local; mL9 queued 3rd; flex1/flex2 HOLD; land last.

## Routing actions

1. BUS-UP 11 copies (known single-send matrix/tL5d/land; dual-send memo/mL9/flex1/flex2, drain
   spellings unknown). All acked lat .000, 0 slow.
2. QFW combined 3-Q forward + SLA notice to memo dual-send; subject-tag `[r27-memo]` footgun:
   dispatch routed the r27-r27-memo copy to r27-memo (tag wins over home). Re-sent
   QFW-r27-r27-memo-2 with untagged subject. Fix verified (pending ack check).
3. Matrix race-won BUSUP pop manually triage-stamped (lane-drained, delivered).
4. dispatch backfill note: 1 stale r26 msg re-triaged home at boot (e2e 12339s, harmless;
   R27 triple counts filter sent_ts >= BUS-UP).
5. 3 PRELIMs (07:16Z) read in full + PRELIN summaries to askers (mL9 dual, drain unknown).
6. GO-r27-matrix-1 race-won pop manually triage-stamped (lane-drained, delivered).
7. TMPDIR catch: `export TMPDIR=$WT` breaks `git commit` (Read-only file system on tmpfile).
   Fix: git commands run with system TMPDIR; NVME TMPDIR only for builds/batteries.

## Catches

- Inbox spelling split: matrix double-prefix (r27-r27-matrix), tL5d/land single-prefix.
  Dual-send unknowns until each lane announces drain spelling.
- Memo claim near-empty (timestamp only); PRELIM crunch 3Qs/15min. Nanny armed: due-3min ping.

## Finals (at land)
