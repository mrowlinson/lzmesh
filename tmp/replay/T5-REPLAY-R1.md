# T5-REPLAY-R1 — wall-lift T5 replay plan (replay lane, plan only)

Date: 2026-09-17. Lane: replay (wall-lift planner). Reads: MAILBOX tail
(#92 L4221-4265 + #91 context), REFRESH53-NOTES full, OPEN-FIXES head
(refresh53/54) + tail history, AUDIT-R57 full. No .c. No evidence. No main
LZMESH. No commits. Zero executions — this file stages the plan; runners,
verdict, triage own all grading.

## 0. One-line shape

T5-EXTENDED = fixed-vector battery redrive on the post-regrind M38 freeze
vs live oracle at wall-lift. Battery, NOT fuzz. No sim legs. Core closes
the G2 single-source caveat (G2 already GO — caveat close, never a flip).
Riders share the wall-lift window under separate verdicts, never conflated.

## 1. What T5 replays (scope)

Core (T5-EXTENDED proper, one verdict):
- TC1 ~72 accept legs: port==oracle byte-exact (ret==olen + out-sha).
- TC2/B2/over-long <200 legs: frozen-count both-refuse (Q8 30/30 rule),
  CC accept-where-counts-match (Q12 14/14 rule), floors both-refuse
  (Q13 3/3 rule). B2 expectation is both-refuse post-Q8 — never cite the
  old both-accept prediction.
- Freeze/o79 legs: freeze cmp-silent + o79 6/6 (TRUE-79B legs need the
  62880B vector — gap stands, legs run if vector lands, else recorded gap).
- Escape-31 / tag-11 / 12-cell extension legs with pinned expectations
  (tag-11 r2 ACCEPT EXISTS per Q7; escape-31/tag-11/12-cell as filed).
- Standing guards inside the run: REV-8 8/8 both-refuse, PINSET-R12 124
  (90/90 scorer), M38 unit 933/0 same-freeze (cheap confirmatory).

Explicitly NOT in core:
- Fuzz: no new mutants, no pools, no seeds. FUZZDEC-R11/R12 already ran
  GREEN; replay re-proofs transient single-source legs, never re-fuzzes.
- Sim legs: iOS sim-DUT re-green is DONE (IOS-R4 179/179); no sim legs
  ride T5-EXTENDED. Host port_cli + recon only.
- T5-FROZEN (~100 port redrives, ZERO oracle, hygiene leg): separate
  experiment, runs BEFORE wall-lift, may share the freeze artifact.
  Never conflate FROZEN (tree re-proof, no oracle) with EXTENDED
  (oracle legs at wall-lift) or PACK1-COUNT-REPLAY at P4 (packer chain).
- S5.2 sweep-132+126, TRAIL/R12CD re-compare, COMP-R10 fold, wrap-rerun
  79B, M12, MTF V1/V2, N35, o53/B1, O32, primes, Q7-followups: riders,
  see §1b. T5-full remainder + R22-direct + COMP-R10 direct debts:
  fold-or-carry decision at staging, never silent.

§1b Riders (same wall-lift window, separate verdicts, separate GREEN bars):
- R-T5FULL: T5-full remainder legs (triage lists at staging).
- R-WRAP: first wrap probes anywhere (#53/#58 STANDS — zero wrap probes
  to date; credit ONLY M23 T6 7/7). Rider verdict only; a wrap finding
  never re-opens T5-EXTENDED core.
- R-S52: S5.2 sweep-132+126 (audit-owed pair leg with T5-EXTENDED).
- R-COMP: COMP-R10 direct fold (long-owed direct leg).
- R-Q15R: Q15 probe-half remainder (gap-i 9-pair + F4 + F3 + Q13-1B WATCH
  + tc14 + R50-F4 skew candidate) ONLY if still unrun at wall-lift;
  preferred AFTER REGRIND-GREEN, oracle-probes-independent, may precede.
- R-U18S: u18 p33..56 skew probe (R50-F4 Q-item, cheap, parent decides).

## 2. Inputs needed from sealed lanes (staging checklist)

Staging runner confirms each line first-hand; any line missing = HOLD,
never substitute, never invent.

- compverify: M38 freeze port_cli 549d27ab (1928L/70901B) + R23 resume
  recipe + R8 GREEN record (11/11 + ENC==16794 + COMP==45.2% EXACT when
  filed); oracle pin 60080c8a no-drift check; N4/N5/N8/F2 dispositions.
- queryprobe: TC1/TC2 corpus bytes (sealed); Q8-ANSWERS 30-shape census +
  replicas.json; Q12 CC-14 + FZ-3 vectors; Q13 floors F1/F2/F3 + C1/C2;
  Q15 p/q/r/s/t inputs+outputs (decoder-side redrive of Q15 goldens as
  rider R-Q15D, expectations = golden bytes); gap-i pairs if probed.
- testlane: PINSET-R12 124 + score_r12.py (90/90); PINSET-R14 13/13 +
  hold-keys superseded note; M36-T5 filed legs (47/47+8/8+o79+43/43 —
  transient vectors rm'd, rebuild from filed text per T5-FROZEN recipe);
  62880B vector if landed, else gap recorded.
- packer: NOTHING (decoder-side run). pack9-state enc (R14 DUT
  262577B/0a4122e0) is NOT a T5 input; u34-hold 13/13 is NOT a T5 gate.
  Record the exclusion at staging.
- spec: SPECFINAL-v2 §3.10 L325-344 FROZEN text (baseline semantics) +
  SPECAMEND-R1 v3 candidates flagged-not-applied (Slip-1 L329 lit_run,
  Slip-2 L327/L328 rest-255) + S3.13 re-confirm status. Record spec
  version per leg.
- triage: OPEN-FIXES T5 rows (audit-owed S5.2/T5-EXTENDED) + T5-full
  remainder list + R22-direct + COMP-R10 direct debts + Q15-remainder
  status + budget-cap ruling (coordinator, per-round).
- audit: never-cite set current at staging (refuse-side cites ONLY per
  R37-ERRATUM; 12/12-accepts ban; T4-split hygiene; N5 wording;
  G21 value-diff) + A56/A57 carry-overs affecting decode legs.

## 3. Pass/fail gates

Per-leg expectations (all legs, both trees live+recon unless noted):
- Accept legs (TC1, CC-where-counts-match, tag-11-r2, o79): port ret==n
  + bytes==oracle byte-exact. Verdict-match alone is NOT enough.
- Refuse legs (frozen-count over-long, floors, REV-8, escape-31-shape):
  both-refuse (oracle rc10-empty + port ret0/rc10, zero bytes).
- Asymmetry = finding: oracle-ACC/port-REF is P0-shape (reopens decode-0
  at G6, never G16 — G16 is B2-only scope per R28); port-ACC/oracle-REF
  is fail-open direction (P1-track per Q8 precedent). Either STOPS the
  GREEN claim for the affected leg; verdict owns the row.

GREEN bar (core, ONE freeze, single run):
- G1 TC1 all IDENT byte-exact; G2 over-long <200 all agree per class
  rules above; G3 freeze cmp-silent + unit 933/0 same-freeze; G4 REV-8
  8/8 + PINSET 90/90 + o79 6/6 all green; G5 0 asymmetric legs;
  G6 oracle pin no-drift + run log complete (rc/len/sha per leg).
- ANY nonident/refuse-asymmetric REFUTES the replayed leg: the G2
  single-source caveat leg FAILS (recorded as finding, P0-vs-P1 per
  Q8 precedent; G2 color already GO, verdict owns the call).
- Reopen on: any row/shape/pin delta outside expected sets, freeze mix
  (post-freeze edit voids all proofs → fresh freeze + full re-run),
  oracle drift, corpus/seed change, spec-version mislabel on any leg.
- Riders gate separately: each rider has its own GREEN bar filed at
  staging; a rider RED never re-opens core, a core RED never closes
  riders. Wrap-rider findings open wrap rows, never T5 rows.

## 4. Sequencing vs enc-merge + v3-adopt

Order (each gate GREEN before the next starts; coordinator owns dates):
1. TAIL-REGRIND GREEN (R8 11/11: FULL 59752 DEC=0 + ENC/COMP EXACT +
   RAW-89 + N4/N5/N8/F2 + fresh unit + twobuild). Sole P0 closer. TOP.
2. R31 verdict (P0-close → G6/G5/dec98→99; Q11-grade; DIRECT folds;
   ~98% re-derive). T5-EXTENDED never gates R31.
3. T5-FROZEN hygiene run (~100 port redrives, ZERO oracle) any time
   after (1); may share the freeze artifact with (5).
4. Enc-merge timing parent-owned (no enc-merge artifact in-wall as of
   R53; pack9-state enc = R14 DUT, not a merge record). T5 decoder
   legs are INDEPENDENT of enc-merge: run (5) on the post-regrind M38
   dec freeze. If any merge touches the dec tree, re-freeze + re-run
   (4)→(5) in full; enc-only merges never invalidate decoder legs.
5. SPECAMEND v3-compile parent-side (Slip-1 L329 + Slip-2 L327/L328;
   L330/L331/L332 UNCHANGED; S3.13 re-confirm) + decoder/testlane
   S3.10 audit (bug shapes `+255+u32` / absolute-255-5B) + non-u33/u35
   arm audit. v2 stays FROZEN until compile lands.
6. T5-EXTENDED at wall-lift: baseline legs run FIRST pinned to v2
   semantics; S3.10-affected legs (lit_run/rest-255 shapes: e5/h1-class
   + u33/u35-arm shapes) re-run post-compile with v3 expectations.
   Spec version recorded per leg; mixed-version runs are INVALID
   (re-run, never splice).
7. Folds: triage fold at next triage (numbering coordinator-confirms);
   verdict-grade fold at first post-wall-lift verdict (R32+); audit
   check at next audit (fresh number); derivation row rides next
   H-packet (additive, merger applies).

Never: gate P0-close on T5-EXTENDED; run (6) before (1) GREEN (frozen
pair must be post-fix); cite enc-merge as done (P9-NO-CLAIM stands);
cite v3-adopted before compile (v2 FROZEN stands); splice v2/v3 legs
into one GREEN claim.

## 5. Gaps + risks (owed, not divergences)

- 62880B TRUE-vector absent (u6x gap 1, oldest): o79 TRUE-79B legs run
  only if the vector lands; else recorded gap, o79 6/6 still gates.
- M36-T5 transient vectors rm'd: rebuild from filed text (T5-FROZEN
  recipe); any unrebuildable leg = recorded gap, never skipped silent.
- M35-T5 12/12 unreproducible-rest + u254-value/shape unprobed: never
  evidence either direction (T4-split hygiene); cheap confirmatory only
  if bases re-granted.
- #53/#58 wrap: zero probes anywhere. R-WRAP carries the first legs;
  compverify-grade 7/7 + oracle cross-legs still owed regardless.
- Budget: oracle decode budget for ~200+ core legs + riders needs the
  per-round ruling BEFORE staging (coordinator).
- Storm: wall-lift run is parent-sanctioned LONG-run only (R23-FLUSH4
  pattern: frozen binary + recipe + anchors + resume); storm-runners
  cannot satisfy. S-D style re-grind precedent applies on any re-run.
- Small-cap INFO (port-looser trunc-prefix, P0-opposite): lane-owned
  record; T5 legs use full-cap verdicts (cap31 pinned as artifact).
- T5-full remainder + R22-direct + COMP-R10 direct: staging decides
  fold-vs-carry per debt; no silent drops.

## 6. Never-cites (this plan)

T5-FROZEN-as-EXTENDED / EXTENDED-as-FROZEN (distinct experiments);
fuzz-as-replay (battery only); sim-legs-in-T5 (host+recon only);
G2-flip-on-replay (G2 already GO — caveat close only);
P0-close-on-T5 (regrind-gated only); enc-merged (P9-NO-CLAIM);
v3-adopted-pre-compile (v2 FROZEN); v2/v3-spliced-GREEN (re-run);
12/12-accepts (T4-split hygiene); floors-unprobed / predicted-diverge
(REFUTED, Q13); CC-untested (Q12-tested); wrap-proven (M23 T6 7/7 only);
64/18-or-earlier-as-current (G21-65/18 latest at R53 wall).
