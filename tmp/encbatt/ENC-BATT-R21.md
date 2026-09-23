# ENC-BATT-R21 -- ARCHITECTURAL batch 6: btab-land + s63 + overmap (EXEC)

Date: 2026-09-18. Lane: ENC-BATT (execution). Confinement: LZMESH-cleanroom
only; zero main-LZMESH contact. No commits. Follows ENC-BATT-R20 (COMPLETE
233L: 47,740 cells, 3,935 ENC_DIFF, FIXED-22 vs R19, REGRESSED-0; FIX-N
landed; ANCHOR Q28-mapped; OVER u21-ID + no-gate; BTAB/S63/OVERMAP staged).

STATUS: COMPLETE (FIX-O + FIX-P landed + unit green + battery
47,740 cells, 3,841 ENC_DIFF, FIXED-94 vs R20, REGRESSED-0).

## 1. RESULT (headline)

- R20 READ FULL; verdict ADOPTED (COMPLETE-233L) + R20 section 7 taken as
  orders (ARCH batch 6: BTAB-land + S63 + OVERMAP). R19/R18 READ FULL
  (202L/187L), R17-R13 READ for §legs avoid-list (VIS/FLOOR/KEEP,
  FINDER/TAKE/BACKEXT/COST, TIER/TERM/LAZY, BLK/TAB/PARSE, GAP3 fits/
  boundary/neighbor + T2 — no repeats). RESUME.md READ (wall rules).
- R20-verify: 233L, STATUS COMPLETE, closed tail (ARTIFACTS §8); covers
  ANCHOR + U35CERT/U35BTAB + OVER + FIX-N + unit + battery + diff.
  No retry. R21 target was ABSENT at dispatch: fresh R21, no duplicate.
- Baseline: R20 47,740 cells, 3,935 ENC_DIFF (e00 137 / e01 1,799 /
  e05 996 / e09 1,003); zero every other bucket. Pass 91.76%.
- R21 legs (R20 §7 order, all NEW families): ARCH-BTAB (land (b'')
  exact decline: legacy AND any-fire; predict +3) + ARCH-S63 (s63
  lengths/qm-rung root-cause via rung-pin + token decode) +
  ARCH-OVERMAP (exhaustive single-spike (n,pos) keep-boundary map x
  L1/L5/L9 -> u21-tighten land candidate).
- Offline-first: every land validated on tooling copies built from the
  CURRENT source (content anchors — R20 line-anchored builders went
  stale after FIX-N shifted lines +5; first r21bprime build vetoed
  everything until re-anchored). Real enc.c edited ONLY for lands.
- `make unit` green required (m30-E XFAIL KEPT). Failset diff vs R20:
  FIXED / REGRESSED / same-key moves, exact counts.
- RESULT: FIX-O LANDED (u35 exact BTAB decline; +3 anchored AGREE, 7
  synthetic FIX, 0 regress) + FIX-P LANDED (u21 single-spike keep
  veto; 91 predicted FIX, 0 contrast moves, map-exact). S63 ROOT-CAUSED
  (rung q10-vs-q9, force-q9 agrees; NO LAND — QM-refit territory).
  Battery COMPLETE; §6 FILLED.
- Pass%: 91.95% (43,899/47,740; R20 91.76%).

## 2. FIXES APPLIED (this round: FIX-O + FIX-P landed; 1 leg recorded)

### U35-BTAB (FIX-O): LANDED in tmp/portrepo/src/lzmesh_enc.c

- Staged by R20 (combo 22/23). Rebuilt (b'') copy on FIX-N base with
  content anchors (line-anchored build broke: FIX-N +5 lines made the
  decline patch clobber `m = c & 7u`, vetoing everything — caught by
  s63 firing check, fixed, revalidated).
- Copy validation: s20/s12/s60 AGREE byte-identical; s63 still DIFF
  (lengths bug, unaffected); s02-n59 still RAW (rep veto, by design);
  synthetic 7 FIX / 0 REGRESS / 68 neutral; anchorB2 control unchanged.
- Fix (4 edits): legacy (L,kk) decline REMOVED from layout_inner +
  u35_bprime_decline helper (decline iff legacy-listed AND any lane
  would fire by (lastL,kk)) + exact checks in u35_want (layout l0=1)
  and emit_inner l0=0 path. L0/u36/u36m/tryq untouched (l0=1 already).
  s58-class (listed+firing) unaffected by construction (never declined).
- One new -Wunused-parameter (l0) fixed with (void)l0; build clean.
- Predict: FIXED=3 (s20/s12/s60 e01). Battery decides.

### U21-OVERMAP (FIX-P): LANDED in tmp/portrepo/src/lzmesh_enc.c

- Map (r21overmap.py, 5,082 rows: n=25..64 x pos x vals{1,200} x
  L1/L5/L9, all single-spike): CC=4750, OVER=290, RR=42, oC-pR=0.
  Values perfectly symmetric (145/145 — val irrelevant, matches R20
  battery: values uniform).
- Boundary (exact): oracle-RAW zone = single-spike & head<=23 &
  tail<=8 (all levels; L5/L9 OVER contiguous, no holes) + L1-n=25
  pos[6,21] (minimum-n margin collapse; no CC inside). V3 veto:
  236 vetoed map rows, 6 apparent CC violations all (n=25,pos=23)
  u29-owned byte-AGREE passing cells (u21=0 there, veto moot — SAFE).
- L1 holes (tok=3 vs port tok=2, n=30-32 pos 20-22): decoded oracle
  takes FRESH (d=7, ml=6, DIST=06) at P=tail-start (S=P-7, ml capped
  at 6 by the spike itself). Take window P in [21,n-9] (tail>=9):
  all holes have tail>=9, excluded by tail<=8. Fresh-take P-edge 21
  etiology OPEN (recorded; R22: S>=14? keep-margin?).
- RR anomaly SOLVED (port-correct): n=25 pos 10/11/13/14 = TIER-2
  veto (both runs esc, eb differ -> lenB=2 -> fo=16 -> 26>25);
  pos=9/12 fire (lenB=1 -> fo=15 -> 25<=25). TIER-2 working as
  designed; oracle RAW at both (margin collapse at minimum n).
- Copy (V3) validation: battery OVER-125 predicted-FIX 91 (e01:37,
  e05:27, e09:27); CONTRAST 995 moves 0. Map-exactness programmatic:
  236 vetoed rows, 0 true violations (6 u29-owned passing, moot).
- Fix (2 edits): u21_over_veto helper (single-spike zero-bg scan,
  O(n); H=23 uniform; n25 clause) + veto call in u21_want after
  rep-floor, before keep. Multi-spike + non-u21 rungs unaffected.
- Predict: FIXED=91 (74 OVER... see §6). Battery decides.

### S63 (lengths/rung bug): NO LAND (root-caused; QM-refit territory)

- Rung-pin (copies A=L-1, B=L, N=tree): Q L=10 ok0=ok1=1 rdata
  7243/7237 n2=26 down=0 (port picks q10). Copy A (q9) AGREES
  byte-identical; B/N 956 diffs. Oracle uses rung 9.
- Root cause: R6b TREE picks UP (data-loss 6 > 2) but oracle goes
  DOWN (q9). Totals TIE (1021=1021) -> candidate narrow clause for
  QM lane: total-tie -> DOWN (tree says UP). Threshold family:
  CLOSED to encbatt (R13-R15); fix belongs to QM refit with the
  260-cell dataset. Specimen: n=1024, nsym=162, L=10, dLoss=6,
  n2=26, tie-1021.
- Token decode (hole-class method established): DIST/len/esc
  anatomy recorded in §notes for QM lane.

### Not landed / record-only

- R20-ANCHOR/U35CERT/U35BTAB/OVER (stand; BTAB/OVER landed here).
- R16-SUB sparse (WONTFIX stands). R16-QM-GAP3 residue (S63 handed
  to QM lane with specimen + tie-DOWN hypothesis; no encbatt refit).
- T2 PARKED. PAD CLOSED. R3-A1/R2 (spec lane).

## 3. VERIFICATION BEFORE BATTERY

- `make port_cli`: rebuilt clean, zero warnings (FIX-O + FIX-P).
- `make unit`: exit 0; 956 PASS-lines (950 PASS + 6 XPASS); fail=0
  all suites; 13 XFAIL (== R20); m30-E XFAIL KEPT (identical line).
- Source state: FIX-L + FIX-M + FIX-N + FIX-O + FIX-P in
  tmp/portrepo/src/lzmesh_enc.c. md5 aff13e9b... (was fe6b9203).
  Diff vs R20 base = FIX-O (decline->exact) + FIX-P (u21 veto) ONLY.
- Smoke: s20 portlen 101 (= oracle, was 106 RAW); s63 portlen 1021
  (still diff, expected); (25,23) still u29-agree (veto moot).

## 4. FIX-VS-SPEC LEDGER (rev R20 section 4)

| Item | R20 disposition | R21 disposition |
| R4-A4 (Huffman limit rule) | s63 scent to R21 | rung q10-vs-q9 ROOT-CAUSED (force-q9 agrees); tie-DOWN hypothesis to QM lane; NO encbatt refit |
| R5-A5 (E-B6 degenerate meta) | CLOSED by FIX-G | unchanged |
| R4-A3-L1 (L1+ B-TAB emission) | (b'') staged R21 | FIX-O LANDED (exact decline; +3 predicted) |
| R3-A1 (L1 P0-insert model) | Q28 + tail-min 6 | fresh-take P-edge 21 open (R22); d=7/ml6 hole anatomy delivered |
| R2 L3-L9 / e01-e09 general COMP | -22 via FIX-N | -3 BTAB, -91 OVER predicted; take-shape + keep-model still missing |
| R16-SUB sparse-subopt (~106) | WONTFIX stands | record-only this round |
| R16-QM-GAP3 (2+75) | unchanged | s63 specimen handed to QM lane (tie-DOWN); no legs |
| R20-ANCHOR/U35CERT | NO LAND / FIX-N | unchanged (no refits; avoid-list honored) |
| R21-BTAB (exact decline) | — (new) | FIX-O LANDED (3 anchored + 7 synth, 0 regress) |
| R21-S63 (rung bug) | — (new) | q9-vs-q10 root-caused; NO LAND (QM territory) |
| R21-OVERMAP (u21 veto) | — (new) | FIX-P LANDED (91 predicted, 0 moves, map-exact) |

## 5. RESIDUAL NOTES (R21)

- Failset shape (pre-battery): 3,935 = 2082-? ... recount post-battery
  (OVER-125 -> ~34; O35-only 7 -> 4; see §6).
- FIX-O blast radius: u35-L1 want/emit only (decline exactness).
  Newly-firing cells all P0-lanes (anyfire=0 required); oracle (same
  table) also P0 -> agree (barring qm-lengths risk; battery proves).
- FIX-P blast radius: u21_want single-spike veto only. Multi-spike,
  non-u21 rungs, u29-owned passing cells all unaffected. Vetoed map
  cells: 236 rows, 0 true violations.
- S63 handoff (QM lane): force-q9 agrees; tree inputs (L=10,
  rdata0=7243, rdata1=7237, n2=26, down=0); totals tie 1021;
  hypothesis total-tie->DOWN; specimen vector s63-n1024 e01.
- Hole anatomy (spec lane): L1 fresh (d=7,ml=6,DIST=06) at P in
  [21,n-9]; P-edge 21 unexplained; keep-margin 2-take-loses vs
  3-take-wins scent (general-comp scheduler input).
- T2: PARKED (no byproduct; residue stands). PAD: CLOSED. SUB: WONTFIX.
- Tooling on disk: tmp/encbatt/r21*.py (bprime, bpval, s63, overmap,
  overv, overv3, diff) + r21work/ (bpval/overmap/unit/diff logs,
  enc-{bprime21,s63A/B/N,overv,overv3}.c + binaries, shard scripts).
- Plan order executed: (1) verify R20 + PARTIAL-1; (2) BTAB copy
  (line-anchor break -> content anchors) + validate + land FIX-O;
  (3) S63 rung-pin + decode + close; (4) OVERMAP + holes + RR +
  V2/V3 copies + land FIX-P; (5) unit + battery + failset diff.

## 6. RE-RUN RESULTS (FINAL -- R21)

Command (same 10-shard layout as R2-R20):
`battery.py --oracle ./oracle_probe --port ./port_cli --out
results/encbatt-r21/shard<off> --tier full --seeds <n> --seed-offset <off>
--selectors e00,e01,e05,e09`
(10 shards 0/8/16/24/32/40/48/56/64/71, all summary.json present;
port_cli built 23:02 from FIX-O+FIX-P source, shards finished
23:39-23:52 same day — battery ran on landed code, no re-run.)

- Cells: 47,740. ENC_DIFF: 3,841 (R20: 3,935; -94). Every other
  bucket zero (single-bucket findings files). Pass 91.95%.
- By selector: e00 137 (=), e01 1,759 (-40), e05 969 (-27),
  e09 976 (-27). Deltas split exactly: e01 -40 = -3 BTAB + -37
  OVER; e05/e09 -27 each = OVER only (matches §2 predicts).
- vs R20 failset (r21diff.py, key=(input,selector)): FIXED 94 /
  REGRESSED 0 / SAMEKEY-DIFFBYTES 0 (zero port-byte moves on
  surviving cells — both lands surgically clean).
- FIXED set == predicted 94 EXACTLY: 3 BTAB (s12-n128, s20-n100,
  s60-n128 alphabet e01; oracle-len 116/101/116, port was 134/
  106/134 RAW-gated) + 91 OVER sparse (e01:37, e05:27, e09:27;
  all port-len 26 COMP vs oracle RAW 31-37). Full list = r21diff
  output (94 FIXED lines, 0 REGR).
- e00 residual 137 = sparse 106 + textlike 30 + alphabet 1
  (unchanged shape vs R20; e00 untouched by both lands).
- R21 residual by (selector,family): e01 alphabet 364 / sparse
  1075 / textlike 311 / period 9; e05 alphabet 312 / sparse 346
  / textlike 311; e09 alphabet 319 / sparse 346 / textlike 311.
- O35-only remaining: 4 (s02-n59-alphabet rep-veto still DIFF
  o59/p65 both rounds + s17/s65-n4097 + s40-n9999 NCAP).
  BTAB-gate 3/3 cleared.
- `make unit` (post-battery re-run): exit 0; 950 PASS + 6 XPASS
  = 956 PASS-lines; 13 XFAIL (== R20); 0 FAIL. m30-E XFAIL KEPT
  (`shaper12cd-L0 E n=315`, identical line).

## 7. REMAINING CLASSES + NEXT LEGS (R22 orders)

- R21-BTAB (FIX-O): LANDED + VERIFIED (FIXED == predicted 3,
  moves audit 0). CLOSED.
- R21-OVERMAP (FIX-P): LANDED + VERIFIED (FIXED == predicted 91,
  moves audit 0). Residual open: L1 wide-zone (tail 9-14,
  head<=19, 34 cells) + P-edge 21 etiology (fresh-take/
  keep-margin research) -> R22 leg 1 input.
- R21-S63 (rung bug): handed to QM lane (tie-DOWN hypothesis). Next:
  none encbatt (threshold family closed).
- R21-T2 (residue ACCEPTED): PARKED. R21-SUB: WONTFIX. PAD: CLOSED.
- R22 = ARCH batch 7 ORDERS (all new families, no repeats):
  leg 1 ARCH-FRESHVIS (fresh-take S-side anchor map: d=7 window,
  P-edge 21 etiology, S>=14? hypothesis; land-or-close a P-edge
  clause) + leg 2 ARCH-TAILREP (tail-aware rep veto for
  s02-n59-alphabet class: run>=5 at chain-VIS with tail>=6;
  predict +1 o59/p65 + census of run-tail class) + leg 3
  ARCH-U33 (SHAPE-E5 coverage/emit census, last unmapped rung;
  map-then-land). Datasets: r21work/overmap.log +
  r20work/anchorB3.log. Avoid-list: VIS/FLOOR/KEEP, FINDER/TAKE/
  BACKEXT/COST, TIER/TERM/LAZY, BLK/TAB/PARSE, GAP3 fits,
  BTAB-decline, u21-keep-veto (all landed/closed).
- R3-A1 P0-hunt (spec lane, has d=7 anatomy); R2 L3-L9 (scheduler);
  e01/e05/e09 general COMP (scheduler); nz<=5 M==5 qm clause still
  zero-sample (kept symmetric).

## 8. ARTIFACTS

- Report: this file (COMPLETE; PARTIAL-1 scope, PARTIAL-2
  BTAB-land, PARTIAL-3 both-lands+unit, COMPLETE = §6 battery +
  §7 R22 orders; updated in place).
- Battery: `tmp/portrepo/results/encbatt-r21/` (10 shards + logs +
  shards.txt; findings.jsonl per shard). R20 dir = baseline.
- Source: FIX-L + FIX-M + FIX-N + FIX-O + FIX-P (md5 aff13e9b...;
  FIX-O + FIX-P-only diff vs R20).
- Tooling: `tmp/encbatt/r21*.py` (7 scripts) + `r21work/` (4 logs,
  6 enc-copy pairs, shard scripts).
