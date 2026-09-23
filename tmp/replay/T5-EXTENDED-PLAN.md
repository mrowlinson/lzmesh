# T5-EXTENDED-PLAN — T5-EXTENDED execution plan (GREEN LANDED)

Date: 2026-09-17. Lane: replay (wall-lift planner). PLAN ONLY, zero executions.
Reads (4): T5-REPLAY-R1 full + VERDICT-R31-SUPPLEMENT full +
ENCODE-BATTERY-PLAN full + MAILBOX tail (#96 L~4411-end, 30 lines).
FORBID honored: no main LZMESH, no evidence, no .c. No commits.

Authority update vs T5-REPLAY-R1: R8-GREEN LANDED (supplement §1,
11/11 DIRECT, arithmetic re-checked), P0 CLOSED (campaign-pool),
G6 GO (11/21). T5-REPLAY-R1 steps 1-2 SATISFIED. #96 mailbox tail is
PRE-supplement (10/21 HOLDS formally, R8 6/11 carried-as-#87-stated) —
STALE on R8/P0/G6; supplement governs. ENC-BATTERY-PLAN §0 tension
RESOLVED: DIVERGENCE-R8 11/11 IS the GREEN record, PRE-BAR-0 met.

## 1. Scope

Core (T5-EXTENDED proper, ONE verdict, battery NOT fuzz, host+recon only):
- TC1 ~72 accept legs: port==oracle byte-exact (ret==olen + out-sha).
- TC2/B2/over-long <200 legs: frozen-count both-refuse (Q8 30/30),
  CC accept-where-counts-match (Q12 14/14), floors both-refuse (Q13 3/3).
  B2 expectation both-refuse post-Q8 — never the old both-accept line.
- Freeze/o79 legs: freeze cmp-silent + o79 6/6 (TRUE-79B legs need the
  62880B vector — gap stands, run if landed else recorded gap).
- Escape-31 / tag-11 / 12-cell extension legs pinned (tag-11 r2 ACCEPT
  EXISTS per Q7; filed expectations stand).
- Standing guards in-run: REV-8 8/8 both-refuse, PINSET-R12 124 (90/90
  scorer), M38 unit 933/0 same-freeze (cheap confirmatory).

NOT in core: fuzz (R11/R12 GREEN, never re-fuzz); sim legs (IOS-R4
179/179 DONE, host port_cli + recon only); T5-FROZEN (~100 port
redrives, ZERO oracle, pre-lift hygiene, separate verdict);
S5.2/TRAIL/COMP/wrap/M12/MTF/N35/o53/O32/primes/Q7-followups (riders
or carried); T5-full remainder + R22-direct + COMP-R10 direct
(fold-or-carry at staging, never silent).

6 riders (same wall-lift window, SEPARATE verdicts, separate bars):
- R-T5FULL: T5-full remainder legs (triage lists at staging).
- R-WRAP: first wrap probes anywhere (#53/#58 STANDS, zero probes to
  date; credit ONLY M23 T6 7/7). Wrap finding never re-opens core.
- R-S52: S5.2 sweep-132+126 (audit-owed pair leg with core).
- R-COMP: COMP-R10 direct fold (long-owed direct leg).
- R-Q15R: Q15 probe-half remainder (gap-i 9-pair + F4 + F3 + Q13-1B
  WATCH + tc14 + R50-F4 skew) ONLY if still unrun at wall-lift.
  GREEN-landed update: AFTER-GREEN now SATISFIABLE — standalone
  Q15-ROUND preferred; rider is fallback, never first choice.
- R-U18S: u18 p33..56 skew probe (cheap, parent decides).

## 2. Sequencing vs M39-merge + enc-battery + v3 + FROZEN

DONE (GREEN landed): (a) TAIL-REGRIND GREEN — R8 11/11 sole P0 closer;
(b) R31-supplement post-GREEN — P0-close → G6/G5/dec98→99 graded HERE,
11/21. T5-EXTENDED never gated either; neither gates T5 now.

Order forward (coordinator owns dates; each gate GREEN before next):
1. T5-FROZEN hygiene (~100 port redrives, ZERO oracle) any time NOW —
   post-GREEN, pre-lift; may share the M38 dec-freeze artifact with (4).
2. M39 enc-merge (parent-sanctioned; B0 pins BOTH hashes + 262577B/7413L;
   staged from FROZEN pack9-state bytes, never current lane; B1-B6
   re-green on merged tree). M39-PLAN §5.
3. ENCODE battery on the M39 merged tree (77x14938x4 = 59752 cells +
   180 adv; bar per enc-plan §3: DEC=0 + strict ENC narrowing <16794 +
   per-class budget + COMP>=13746 + NONDET=0). Fresh grind, never cited.
4. T5-EXTENDED at wall-lift on the post-regrind M38 DEC freeze
   (port_cli 549d27ab, 1928L/70901B) — INDEPENDENT of (2)/(3):
   decoder legs run on the dec freeze; enc-only merges never invalidate
   decoder legs. If ANY merge touches the dec tree: re-freeze + FULL
   re-run of (4) (+ (1) if shared artifact). Never splice freezes.
5. v3-adopt INDEPENDENT (never a T5 or battery blocker): SPECAMEND
   v3-compile parent-side (Slip-1 L329 lit_run + Slip-2 L327/L328
   rest-255; L330/331/332 UNCHANGED; S3.13 re-confirm) + decoder/
   testlane S3.10 audit + non-u33/u35 arm audit. v2 FROZEN until compile.
   Baseline legs run FIRST pinned to v2; S3.10-affected legs (e5/h1-class
   + u33/u35-arm shapes) re-run post-compile with v3 expectations.
   Spec version recorded per leg; mixed-version GREEN claim INVALID.
6. Folds: triage fold at next triage; verdict-grade fold at first
   post-wall-lift verdict (R32+); audit check at next audit; derivation
   row rides next H-packet (additive, merger applies).

Never: gate P0-close on T5 (already closed); cite enc-merged (P9-NO-CLAIM
until M39+B1-B6); cite v3-adopted pre-compile (v2 FROZEN); splice v2/v3
legs into one GREEN claim; conflate FROZEN (no oracle) with EXTENDED
(oracle legs) or PACK1-COUNT-REPLAY at P4 (packer chain).

Supplement-owed pins vs T5: the 4 tail pins (N4 reconcile, N5 acceptance,
N8/F2 reconfirm, second-vendor twin) are follow-ups, never re-opening,
never T5 gates. N8/F2 note may corroborate floors legs but T5 floors
legs grade on their own both-refuse bar.

## 3. Oracle/port needs + wall-lift gates

Needs (staging runner confirms each first-hand; missing = HOLD):
- Port DUT: M38 freeze port_cli 549d27ab (1928L/70901B) + R23 resume
  recipe + R8 GREEN record (11/11 + ENC==16794 + COMP==45.2% EXACT).
- Oracle: live oracle at wall-lift + pin 60080c8a no-drift check per run.
- Corpus (sealed lanes): TC1/TC2 bytes; Q8 30-shape census + replicas.json;
  Q12 CC-14 + FZ-3 vectors; Q13 floors F1/F2/F3 + C1/C2; Q15 p/q/r/s/t
  goldens (rider R-Q15R redrive, expectations = golden bytes); gap-i pairs
  if probed; 62880B vector if landed else recorded gap.
- Guards: PINSET-R12 124 + score_r12.py (90/90); PINSET-R14 13/13 + hold-keys
  superseded note; M36-T5 filed legs (rebuild transient vectors from filed
  text per T5-FROZEN recipe; unrebuildable = recorded gap).
- Spec: SPECFINAL-v2 §3.10 L325-344 FROZEN text + SPECAMEND-R1 v3 candidates
  flagged-not-applied + S3.13 status; version recorded per leg.
- Triage: OPEN-FIXES T5 rows + T5-full remainder list + R22-direct +
  COMP-R10 direct debts + Q15-remainder status + per-round budget-cap ruling
  (oracle decode budget for ~200+ core legs + riders — ruling BEFORE staging).
- Audit: never-cite set current at staging (R37-ERRATUM refuse-side cites;
  12/12-accepts ban; T4-split hygiene; N5 wording; G21 value-diff) + A60
  carry-overs affecting decode legs.
- Packer: NOTHING (decoder-side run). Record the exclusion at staging.

Wall-lift gates (ALL must hold or run does not start):
- W1: post-GREEN M38 dec freeze verified (sha pre-build, binary frozen
  post-build same tree; no post-freeze edits — mix voids all proofs).
- W2: oracle live + pin no-drift + budget-cap ruling filed.
- W3: corpus/vectors staged per list above (or gaps pre-recorded).
- W4: run is parent-sanctioned LONG-run (R23-FLUSH4 pattern: frozen binary
  + recipe + anchors + resume). Storm-runners cannot satisfy.
- W5: spec version pinned per leg-plan (v2 baseline first; v3 legs only
  post-compile with v3 expectations).

## 4. Pass bars

Per-leg expectations (both trees live+recon unless noted):
- Accept legs (TC1, CC-where-counts-match, tag-11-r2, o79): port ret==n +
  bytes==oracle byte-exact. Verdict-match alone NOT enough.
- Refuse legs (frozen-count over-long, floors, REV-8, escape-31-shape):
  both-refuse (oracle rc10-empty + port ret0/rc10, zero bytes).
- Asymmetry = finding: oracle-ACC/port-REF is P0-shape (reopens decode-0
  at G6, never G16 — G16 B2-only per R28); port-ACC/oracle-REF is fail-open
  (P1-track per Q8). Either STOPS the GREEN claim for the affected leg.

Core GREEN bar (ONE freeze, single run):
- G1 TC1 all IDENT byte-exact.
- G2 over-long <200 all agree per class rules (caveat CLOSE — G2 already
  GO, never a flip; a failed leg = recorded finding, P0-vs-P1 per Q8).
- G3 freeze cmp-silent + unit 933/0 same-freeze.
- G4 REV-8 8/8 + PINSET 90/90 + o79 6/6 all green.
- G5 0 asymmetric legs.
- G6 oracle pin no-drift + run log complete (rc/len/sha per leg).
- Reopen on: any row/shape/pin delta outside expected sets, freeze mix,
  oracle drift, corpus/seed change, spec-version mislabel on any leg.

Rider bars (each filed at staging; separate verdicts):
- R-T5FULL: all listed remainder legs meet per-leg expectations; 0 asym.
- R-WRAP: probes executed + cross-legs recorded; finding opens wrap rows
  only (never T5 rows); bar = legs-run-complete, verdict grades outcome.
- R-S52: sweep-132+126 pair legs meet filed expectations; 0 asym.
- R-COMP: COMP-R10 direct legs meet filed expectations; 0 asym.
- R-Q15R: golden bytes reproduced (decoder-side redrive); any delta =
  finding, never silent. Skipped-clean if Q15-ROUND already ran standalone.
- R-U18S: skew probe complete + recorded; verdict grades.
- A rider RED never re-opens core; a core RED never closes riders.

## 5. Gaps + risks (owed, not divergences)

- 62880B TRUE-vector absent (oldest gap): o79 TRUE-79B legs conditional;
  o79 6/6 still gates regardless.
- M36-T5 transient vectors rm'd: rebuild from filed text; unrebuildable =
  recorded gap, never skipped silent.
- M35-T5 12/12 unreproducible-rest + u254 unprobed: never evidence either
  direction (T4-split hygiene); cheap confirmatory only if bases re-granted.
- #53/#58 wrap: zero probes anywhere; R-WRAP carries first legs; oracle
  cross-legs still owed regardless.
- Budget: per-round oracle ruling BEFORE staging (coordinator).
- Storm: LONG-run only; storm kills turns >~3min — stage + flush fast.
- Small-cap INFO (port-looser trunc-prefix, P0-opposite): lane-owned record;
  T5 legs use full-cap verdicts (cap31 pinned as artifact).
- T5-full remainder + R22-direct + COMP-R10 direct: fold-vs-carry at staging.
- #96-stale risk: any runner citing #96's "R8 6/11 / P0 formal" lines must
  be corrected to supplement (11/11 GREEN / P0 CLOSED campaign-pool).

## 6. Never-cites (this plan)

T5-FROZEN-as-EXTENDED / EXTENDED-as-FROZEN; fuzz-as-replay; sim-legs-in-T5;
G2-flip-on-replay (caveat close only); P0-close-on-T5 (regrind-closed);
enc-merged (P9-NO-CLAIM until M39); v3-adopted-pre-compile (v2 FROZEN);
v2/v3-spliced-GREEN; 12/12-accepts; floors-unprobed / predicted-diverge
(REFUTED, Q13); CC-untested (Q12-tested); wrap-proven (M23 T6 7/7 only);
R8-6/11-as-current (supplement 11/11 GREEN governs); #96-P0-formal
(supplement P0-CLOSED governs); 64/18-or-earlier-as-current.

READS: 4/4 hit (T5-REPLAY-R1, VERDICT-R31-SUPPLEMENT, ENCODE-BATTERY-PLAN,
MAILBOX tail #96). 1 write (this file). No LZMESH/ contact. No commits.
