# LANE-R24-LAND (land: tL5d pure-PGO SHIPPED +8.2% SEP; B1P2 + mL9 HOLD; matrix RANKED; L0 ruling closed)

base: lanes/lane-4 @add6cd20d (R23 land, tL9d D1P4+PGO SHIP +23.8 in tip).
lane: lanes/r24-land (worktree wt-r24-land, NVME). style: caveman.
grade: PROGRESS (matrix committed + both flagships fully-gated verdicts;
every number re-derived first-hand incl 12/12 tL5d + 4/4 mL9 cmps EXACT +
matrix recompute IDENTICAL + PGO cmp IDENTICAL + independent PGO
corroboration + DIV md5 byte-identical R23 + PGO retrain x2 EXACT +
PGO-IDENT 24/24 + units/smoke/tiers land-rerun on merged tree std+PGO;
4 notes, all moot; 0 voids; 0 carries open).
ships: tL5d pure-T0-PGO (gate +8.2% SEP n=35, 8 SEP/16 OV/0 slower, laypad
PASS, zero src delta, tree==tip). holds: B1P2-code (banked b9f61d10, src
NOT merged) + mL9 (V0-warmed +4.9 double-short, banked, src reverted).

## 1. VERDICTS (bar: 0 SEP-slower + >=5 rel-pts SEP flagship, rel + gap-pp)

- SHIP tL5d pure-T0-PGO (lanes/r24-tL5d @eafa50123, MERGED records+pins, zero
  src delta): T0 PGO on the R23 ship tip (no code change; profile pinned
  16683192 land-retrained x2 EXACT + recipe in tree + export PGO path).
  Air gate n=35: tL5d +8.2% SEP (827.81 -> 896.06, margin 9.56); 8 SEP all
  opt-faster (tL1e +10.2 / tL5e +4.9 / tL9e +4.0 / tL5d +8.2 / tL9d +7.9 /
  mL1e +5.2 / mL5e +5.8 / mL9e +4.3), 16 OV, 0 slower. rel-uplift +8.2pts +
  gap-share +4.5pp land-recomputed (R24 apple anchor 1519.77). PGO-stack
  math: PGO-alone +8.4 SEP n=70 (matrix-2) + B1P2 code ~+0 neutral (no
  collide; isolation 0/24). L5-neutrality HELD (all L5 OV-or-better,
  0 slower std). laypad n=35 PASS (laystd 0/24 prizeless + laypgo 12/12
  flagship +8.6 SEP, CFLAGS-only, shift proven) => prize is PGO, robust.
  tL0e -1.2 drop-1 SEP-slower: PGO-inherited (enc identical both arms) =>
  flagged limitation, not veto (R23 tL9d precedent).
- HOLD B1P2-code (lanes/r24-tL5d, BANKED b9f61d10, src NOT merged): build
  fusion + single-alloc (malloc 16->5 proven). Air gate n=35: code +2.4 OV
  / stack +6.3 OV (magnitude >= 5, bands overlap => HOLD, R23-mL9
  precedent) / iso -2.4 OV neutral. 0 slower std x3 arms. pp: rel +6.3pts
  / gap-share +3.4pp (R23 anchor; matrix exact math theirs). Seeds: R1m
  (Q3 carried) + sym-restructure + build-2 + stacking-code hunt.
- HOLD mL9 (lanes/r24-mL9 @6283d0f97, BANKED, src reverted): warmed k=7
  prescreen n=14 x2. B1 V1 diet+PGO +3.1 SEP RED (< 4.5). B1b V0 07700a11
  +PGO +4.9 SEP BUT mL0e -2.5 SEP-slower PRIMARY = veto => DOUBLE-SHORT
  HOLD, no gate. pp: V0 rel +4.9pts/gap +1.9pp; V1 rel +3.1/gap +1.2pp
  (hunter +0.8pp slips, moot). diet KILLED -1.3 PGO-collision (2nd
  instance) + huf KILLED SROA-undone x2. Warmed rig VALIDATED (falsifier
  clean x2, plateau real, opt ~119 re-derived).
- RANKED matrix (lanes/r24-matrix @32d21846b, MERGED pins+evidence):
  fresh ship-tip n=70: 23 SEP / 1 OV (zL0d floor), 0 flips, top-6 enc
  order identical. SHIP-CONFIRM tL9d (PGO arm 894.46 in gate band, opt-lo
  EXACT, rel -0.9 gap-share -0.5pp) + HOLD reconfirm mL9e (rel -0.9 /
  -0.3pp, median inside, overlap). Code leg +12.3/+5.8pp SEP. PGO reprice
  7 SEP / 17 OV (tL5d + mL9e NEW, 0 slower 15th straight). DIV md5
  5d68b09c == R12-R23 bytes. L5-neutral 6th round.
- memo (lanes/r24-memo @bc44b461c, MERGED beds+LANE+drops): Q/A 2/2 FORMAL
  +2 PRELIM in-SLA (L5 census + PGO decomposition), 3 drops (deccensus-L5
  EXACT + plateau1 + pgoclose3), bed-only, port/ zero-diff.

## 2. LAND RULINGS (RULING-PGO-SHIP applied + owed L0 item closed)

- PGO-ship ALLOWED applied: tL5d pure-PGO SHIPPED (+8.2 >= 5, 0 slower
  std). profile pinned (16683192, land reproduced x2 EXACT; Air e616e5bd
  box-differs disclosed) + recipe in tree (Makefile pgo = T0) + export
  includes PGO path (verified x2-identical).
- RULING-L0-DROP1-ENCODE (owed R23 item CLOSED): secondary-flag rule (tL9d
  precedent EXTENDED encode-side: secondary-only L0 lean + primary clean
  + inert proof + inheritance = flagged, not veto) + PRIMARY-veto ABSOLUTE
  (no L0 exception on any pre-registered primary, std or warmed) + k=7
  warmed rig VALIDATED as legitimate pre-registered primary (not mandated).
  mL9 V0 HOLD stands double-short under rule 2.
- ship-math rule: bar evaluates on PRIMARY (std-rig tL5d/matrix, warmed
  mL9 — each lane's pre-registered primary). R22-held rule moot (flagship
  ships).
- land-gate answers: ANSWER-r24-mL9-1 (Q1 validated / Q2 ruled / Q3 moot)
  + ANSWER-r24-tL5d-3 (check KEPT, carried R25 with banked B1P2).
- merge scope: matrix pins+evidence + memo beds+LANE+drops + SHIP records
  (tL5d/mL9 port records + 5 LANEs + 18 drops + 4Q + 6A + heartbeats) +
  dispatch log (ack-log APPENDED 119, prefix-verified) + land record
  (this LANE + SKIPPED S40-closed/S41 + README R24 fold + tmp/r24land/ +
  RULING + 2 land-gate answers). Banked NOT merged: B1P2 src b9f61d10,
  mL9 V0/diet (reverted), R1m (carried). Union re-measure: N/A with cause
  (zero code delta, port/src+include+tests+Makefile untouched, artifact
  identical to gated artifact, deterministic profile; land PGO battery
  verifies shipped bytes).

## 3. GATES (all land-verified first-hand; see tmp/r24land/RECOMPUTE-LOG.md)

- tL5d: 12/12 cmps EXACT (6 std + 6 drop-1, diff-clean) + pins + laypad
  shift + CFLAGS-only + WARMUP + 12/12 gates x4 arms + PGO-IDENT 24/24 x4.
- mL9: 4/4 cmps EXACT + veto values exact + diet term -1.3 + falsifier clean.
- matrix: recompute VALUES-IDENTICAL + PGO cmp IDENTICAL + independent PGO
  corroboration + DIV 5d68b09c byte-identical + oracle/build pins + top-6 +
  SHIP-CONFIRM/HOLD cells + pp all conventions.
- bytes land-rerun on merged tree: units x2 1076/6/6/0 rc0 (default +
  TRUE-scalar, 51 cc-lines, port_cli first) + smoke x2 1232/0 (oracle) +
  tiers std-self + PGO-binary ALL 0 NEW (HOLD/FRESH 3008/0 x2 + FULL 12784/0
  x2 + d77 57904/0 x2) + PGO smoke 1232/0 + PGO units + PGO retrain x2 EXACT
  + PGO-IDENT 24/24 + -S (enc 234360/58590/1022 == R23, dec 21928/5482/40).
- L5-neutrality (load-bearing): HELD wave (ship arm + matrix + PGO SEP;
  0 slower std x all arms). layout-perturb gate PASS (ship).
- export.sh FROM tip x2-identical + push public mrowlinson/lzmesh +
  clone-verify TREES-IDENTICAL + make unit (port_cli first). (see sec6)

## 4. COMMS GRADE: A (dispatch 98/98 + land-tail clean)

- dispatch R24 window: 119 rows = 98 msg + 17 drop + 4 Q; msg triples
  98/98 (land-audited); e2e ack: 94 sub-1s + 2 1-15s + 2 pre-boot 15s+
  (85s memo pair + 13s matrix pair, tripled at boot). live ack<15s 94/94.
  drop+q ack-pairs 21/21. Q/A 4/6: Q-tL5d-1/2 FORMAL+PRELIM in-SLA (diff 0,
  read first-hand); Q-tL5d-3 + Q-mL9-1 OPEN at wrap => land-gated (carried
  + ruled). Air 3 holders 0 contention (matrix -> tL5d x4 -> mL9 x2,
  claim-poll + idle-check + 60s cool-downs + RELEASEs verified). PMU 1
  window clean. 17/17 drops + 4/4 Q acked. Land consumed 5 LANEs + 17
  drops + 4Q + 4A first-hand.
- land-tail: daemons rebooted + ANNOUNCE + hb1-2 + DROP-gates1 + ruling
  notices, all sub-1s triples. answers/ re-checked at wrap (no late Q).
  0 claims live. Air NONE held by land (none needed).

## 5. EVIDENCE + CARRIES (S41 seed)

- tmp/r24land/: RECOMPUTE-LOG.md + DIV-lines.txt (5d68b09c) + land cmps
  (tL5d x12 + mL9 x4 + matrix + PGO) + md5s + land battery summaries
  (units x2 logs + smoke x2 + tiers std+PGO + PGO smoke/units).
- merged: pins + records (sec2). banked NOT merged: B1P2 b9f61d10 (+6.3 OV,
  needs separation; R1m + sym + build-2 + stacking hunt) + V0-warmed +4.9
  (needs +0.1 + mL0e shape; re-gate n=35 staged) + diet/M2 (NEVER in PGO
  stacks) + plateau re-derive per tip.
- footguns: ack-log add-ignored warning (staged state verified correct,
  no clobber) + process-substitution rejected by sh (temp-file redos) +
  update-ref bare name wrote .git/lanes/lane-4 pseudo-ref (deleted, redone
  with full refs/heads/ path; no history touched) + make pgo-unit absolute-
  PGODIR ./$t path bug (harness, binaries run direct rc0).
  none (no make clean post-merge).

## 6. SHIP LOGISTICS (export + push + clone-verify, all first-hand)

- land branch lanes/r24-land: 6 linear commits (matrix 8ba3b34bc + memo
  db6ef52ee + SHIP 6a3e9a504 + dispatch a62501a3b + record 4074eba7d +
  DONE-notice this commit). lanes/lane-4 FF'd linear, zero merge commits.
- export.sh FROM tip x2-identical: 761 files, tree-sha256 9bcecccb...
  (both runs byte-identical trees, diff -r clean). export carries R24
  README + air_matrix.sh pins + r24mL9/r24tL5d evidence + Makefile `pgo:`
  T0 recipe (PGO path); *.profdata excluded by design (pins committed as
  profdata*.md5); src pins enc 3fec8aa3/dec 0dae2df4 in export.
- push public mrowlinson/lzmesh main: 8e4329a -> d723d05 perf-r24.
  public diff exactly: README + air_matrix.sh pins + r24 evidence
  (237 files, verified in scope).
- clone-verify: fresh clone TREES-IDENTICAL vs export (excluding .git) +
  make port_cli rc0 + make unit 1076/6/6/0 rc0 (port_cli built first).
- R25 seeds: V0-warmed +4.9 (+0.1 + mL0e shape; std-rig or warmed re-gate)
  + B1P2 separation (R1m oracle bed + sym + build-2 + stacking code) +
  plateau re-derive per tip + warmed-rig standard per-lane pre-reg.
