# LANE-R3-LAND (Round-3 land: union-dec SHIP, 2 kills, gates green)

verdict: PROGRESS-SHIP-uniondec | base: lanes/lane-4 @969b3e5cf (verified, drift 0)
land branch: lanes/r3-land | box: LOCAL land + verify (Air gates by r3-gate lane)
style: terse, numbers-first.

## 0. HEADLINE

- SHIP x1: union-dec (mixdec replay fast paths + 9/10 textdec-V1 force-inlines,
  mechanical union, dec.c +186/-85): text L9/L5/L1 dec +43.0/+43.0/+43.4%,
  mixed L5 dec +37.2%, all SEP, 0 slower anywhere. Criterion smashed.
- KILL x2 (NOT merged, verdicts recorded here): textdec-solo (rule-kill:
  zeros enc -32.8/-48.8/-50.0% SEP-slower; its wins live in union) +
  enc9-F1 (no-effect kill: 0/24 SEP solo, allunion==uniondec).
- SUBSUMED x1 (not merged separately): mixdec-solo (contained in union;
  union-vs-mixdec all-24 OVERLAP).
- Landed dec.c md5 1b83ad31 = staged var-uniondec-dec.c byte-identical
  (cmp clean) = Air-gated pin. enc.c untouched (1cdcc2a9).
- Q/A: 0 filed in R3 (no lane abandoned a cell; memo consumed prior answers).
- NEXT R4: post-R3 matrix re-rank (parent-run) + enc-L9/L5 new bets (F1
  dead) + decode residual after +43% (tails/call-cost taken; next scope?).

## 1. Merges (real, local-only, NEVER push; solos NEVER merged)

base 969b3e5cf -> lanes/r3-land:
- 6aa097fa fast-forward lanes/r3-memo (HINT-R3-DEC + beds + MEMO-R3)
- a698d5aee merge lanes/r3-gate (a699d53d: Air adjudication ev +
  staged var-*.c + r3gate.sh + LANE-R3-GATE.md)
- (this commit) r3-land: uniondec verbatim + this report + land-gate ev (-f)
Gate merge auto-clean, 0 conflicts (neither branch touches port/src).
NOT merged: lanes/r3-textdec (3e18a208, V1 force-inline +33/-22),
lanes/r3-mixdec (43c5888c, replay fast paths +157/-67),
lanes/r3-enc9 (741d61e79, F1 flood-guard +41/-5). Branches kept for
attribution; solos' bytes live on only via the union file.
Byte proof: base dec dcfcb883 -> landed 1b83ad31; cmp(staged, landed)
IDENTICAL; staged == lanes/r3-gate blob 1b83ad31 == Air VAR-PIN-OK.

## 2. Air verdicts (n=70/70, r3gate session, zeros excluded except kills)

Criterion: SHIP = >=1 top-5 cell SEP-faster >=5pp + 0 SEP-slower anywhere.
Top-5: text L9/L5/L1 dec, mixed L9 enc, mixed L5 dec.

| variant | bytes NEW | units def/sca | top-5 SEP-faster (pp) | slower | verdict |
|---|---|---|---|---|---|
| textdec-solo | 0 | 1076/0, 1076/0 | text dec +47.1/+48.0/+47.5, mixed L5 dec +35.4 | 4 (zeros enc) | KILL (rule) |
| mixdec-solo | 0 | 1076/0, 1076/0 | text dec +43.9/+44.3/+44.4, mixed L5 dec +35.4 | 0 | SHIP-SUBSUMED |
| union-dec | 0 | 1076/0, 1076/0 | text dec +43.0/+43.0/+43.4, mixed L5 dec +37.2 | 0 | SHIP (landed) |
| enc9-F1 | 0 | 1076/0, 1076/0 | none (0/24; mixed L9 enc -2.1 OV) | 0 | KILL (no effect) |
| all-union | 0 | 1076/0, 1076/0 | same as uniondec | 0 | SHIP-REDUNDANT |

Attribution (solo vs union, uplift vs base, SEP unless noted):
text L9/L5/L1 dec: textdec +47.1/+48.0/+47.5 vs mixdec +43.9/+44.3/+44.4
vs union +43.0/+43.0/+43.4; mixed L5 dec: +35.4/+35.4/+37.2.
H2H: union-vs-mixdec ALL 24 OVERLAP (|u|<=2.1) = identical;
allunion-vs-uniondec ALL enc OVERLAP = enc9 adds nothing;
union-vs-textdec text dec -2.7/-3.4/-2.8 SEP (marginally under V1
solo), zeros enc restored to base (+49/+95/+95/+105 SEP vs solo).
Reading: force-inline IS the decode win; mixdec replay surgery adds
~nothing on top (union ~= solos); enc9-F1 local prescreen (+41/-5)
did NOT reproduce on Air. textdec zeros-enc kill = one-binary
code-layout artifact (41us->61us L0, 21us->41us L1/L5; Apple-side
control OVERLAP; union binary carrying same 9 hunks clean) — but
rule is rule: SEP-slower anywhere = KILL. Wins ship via union.
Full session gates in LANE-R3-GATE.md §3 (SLOT/TREE/CORPUS/VAR pins,
6/6 builds rc=0 warn 0, ORACLE-GATE 24/24 x7, 0 EGATED/VOID).

## 3. Land-gate proof (land worktree, first-hand)

- build: rc=0, warnings=0 (-Wall -Wextra).
- smoke (tier smoke vs fresh oracle_probe): 1232 cells, fail_cells=0, PASS.
- units: default 1076 PASS / 0 FAIL / 6 XFAIL / 6 XPASS; scalar 1076/0/6/6.
  Exact parity with gate's uniondec + base lines.
- FULL battery landed-vs-base (e00/e01/e05/e09, seeds 17):
  base 12784 cells PASS 0 rows (1500.0s) / land 12784 cells PASS
  0 rows (963.9s); newfixed land/full: base_rows=0 var_rows=0
  NEW=0 FIXED=0.
- tree after land: port/src/lzmesh_dec.c md5 1b83ad31 (pinned above).

## 4. Kill records (so nothing is re-litigated)

- textdec-solo (lanes/r3-textdec @3e18a208): V1 replay force-inline,
  local A/B text dec -33/-36/-35%, FULL 12784 NEW=0, FAIL-parity
  482/482. Air: decode wins real (+47pp) but zeros enc -32.8/-48.8/
  -50.0% SEP = rule-KILL. 9/10 hunks ship inside union (dist_resolve
  hunk dropped per rule — mixdec deletes that function). Do not land
  solo; do not re-propose without a layout-neutral rebuild + re-gate.
- enc9-F1 (lanes/r3-enc9 @741d61e79): flood-guard pos0-slot load
  elision, bytes GREEN (FULL/HOLD/FRESH 18800 DIV=0), mechanism in
  binary (__text -408B). Air: 0/24 SEP, mixed L9 enc -2.1 OV.
  KILLed for no effect; local prescreen timing was jitter (box load
  150-195, control +28.5% jitter). L9-enc needs a new bet, not F1+.
- mixdec-solo (lanes/r3-mixdec @43c5888c): replay fast paths, local
  mixed dec +26-38%, FULL NEW=0, diff-fuzz 4000/4000. Gate-SHIP on
  its own numbers but byte-contained in union (11/11 MIXDEC markers
  verified in staged union). SUBSUMED, not a loss.

## 5. Q/A + mailbox

0 R3 questions filed (all 5 lanes; enc9 report explicitly "no cell
abandoned"). HINT-R3-DEC consumed HINT-R2-DEC sec2 (L0-guard CLOSED),
ANSWER-r2decode-1/2 (reproduced @969b3e5cf), HINT-P10-SYMDEC,
LANE-R2-ENC9 sec7. No mailbox writes by this land (nothing to file).

## 6. NEXT (R4, for parent scheduling)

1. Post-R3 matrix re-rank (parent-run air_matrix.sh; pins move to the
   R3 land SHA): decode gaps were -76..-83%, union banks ~+43pp on
   text dec — re-rank before any new decode bet.
2. enc L9/L5 flagship: F1 dead, need fresh mechanism bets (flood
   path re-mine; HINT-R3-DEC reader cap +1-3% says look beyond
   per-sym shaves).
3. Decode residual: replay call-volume + lit/memcpy + V1 inlines all
   taken; next scope needs a new census (match/len histogram tails?
   NEON bulk widening past 0.4%?).
4. Prune: R3 worktrees pruned by this land (branches kept); r3gate
   var files remain staged under port/bench/air/r3gate/ for audit.

## 7. Evidence (this branch; local-only, never push)

- tmp/r3land/: build-{land,base}.log, smoke.log, units-land-{default,
  scalar}.log, bat-{base,land}-driver.log, bat/{base,land}-full/
  (summary.json + findings.jsonl), newfixed.txt. bins/ + oracle_probe
  + dec.base/dec.landed excluded (rebuildable/redundant).
- Merged: tmp/hints/HINT-R3-DEC.md + tmp/r3memo/ (memo) + tmp/r3gate/
  + tmp/r3gate-local/ + port/bench/air/r3gate/ (gate).
