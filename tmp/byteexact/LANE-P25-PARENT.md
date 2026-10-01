# LANE-P25-PARENT (parent landing report, Thu Oct 01 2026)

## Wave verdict: PROGRESS-no-safe-trim — PEEK family KILLED with proof, 0 ship, diet re-aimed

P25 closes the PEEK-trim diet round: FULL-corpus pin sweep (63,920 cells)
finds NO SAFE TRIM in any of 3 shapes (full 399 / nc 381 / cw 126 DIV,
all e09), independently re-derived 624/624 cell-agree by the diet lane,
TC-residual closed (TCEXT 5 DIV incl NEW s47 5th cell), take-predicated
trims killed by PEEK-SHADOW. 0 diet variants built, 0 FULL gates spent,
0 Air consumed. landed: merges 35426c38 (diet) + c6643c8f (memo), 0
conflicts; filing 2c19f425 (Q1/Q2 + A-p24fixed-3 disk-identical); this
report; lane-4 FF to tip, port/ == base EXACT (diff empty, proven
below). memo2 sidecar still live, rides P26-land. NO public push
(port/ unchanged).

## PINCELLS: 399/381/126 DIV + Tier-B + shadow (verify: PASS)

- Sweep (LOCAL, bytes/counts only): 63,920 cells (FULL 57,904 + HOLD
  3,008 + FRESH 3,008 x e00/e01/e05/e09); gates probe==cli IDENT
  63,920/63,920, bench 5/5 IDENT, PROVENANCE EXACT (text-e09 19/95501
  PEEK live, takes PEEK 17, takes-join +94 = sel-0 rule, agreed).
- Verdict: full NOPEEK DIV 399 (363 FULL + 19 HOLD + 17 FRESH, fresh-seed
  live CONFIRMED); NC DIV 381 SUBSET; CW DIV 126 SUBSET; overlap cur-only
  273 / both 108 / chal-only 18 (named); readers rd4>0 in 624 e09 cells
  (alphabet 268 / textlike 243 / sparse 113); 225/624 benign (served==0).
- Tier-B (93 cells): 847 live = 730 cur / 111 hw / 6 r0w, 569 served;
  served takes sel 4/5/7 only (zero rep), legs h1/h2/h3, dist 2..35 med
  8, len 3..87 med 7. Text-19: 17 curwin + 2 hwin live (both hwin serve
  takes — narrow trim dead on text alone). DIV<=>served>0 holds 92/93.
- PEEK-SHADOW (new): s2002-n1025 DIVs with served==0 — sub-threshold
  peek win W(41,h1,len7/dist7) loses take-gate but shadows len20/dist20
  (first-diff take#2 base(42,19,20) vs nopeek(41,20,20)). Take-predicated
  trims unsafe too. Guard channel (i5_flood `!=0` unhooked reads): 0/399
  guard-only DIVs — empirically void, structurally open (audit ASKed).
- Live lists (rd>0, e09): SPAN 1,070 / LAZYPRE 1,473 / FLOOD 2,323 cells;
  e05 G6 DIR 5,467 / SPAN 1,910 / PM 891 / WIN 29; bench exact text-e09
  SPAN 12367/676160, LAZYPRE 2938/92906, FLOOD 49225/737180 live/dead.
  Trim LAST order stands (FLOOD feeds 76.6% takes). e00/e01 unhooked.

## Diet: 624/624 independent re-derive + TCEXT s47 (verify: PASS)

- Independent probe (own NOPEEK knob from base sources, port/ untouched,
  0 warnings, knob-off byte-identical): 624-row matrix, memo-vs-mine
  agree 624/624 on ALL 3 shapes (full 399 / nc 381 / cw 126 DIV);
  knob-off 624/624 IDENT (probe neutral); roundtrip 399/399 DIV cells
  dec(base)==dec(nopeek)==input (real re-encodes); benign 225/225 IDENT
  under full removal; canon text-256k (79169) + mixed-128k (32708) both
  DIV under full NOPEEK (outs match q5 SMOKE bytes EXACT).
- TCEXT (skip rep-win peeks at ANY cdist vs stock cdist>19): DIV 5/624 =
  4 memo-named near-rep-live cells (s24-n49 s35-n513 s66-n128 s70-n64
  alphabet-e09) + s47-n65537-alphabet-e09 (NEW 5th; memo full/nc/cw all
  DIV, mine agree). TC's far-only boundary EXACTLY right; residual is
  load-bearing, untrimmable by duel outcome.
- Kills banked: global trim (399 incl HOLD 19 + FRESH 17) / duel-shaped
  (nc/cw SUBSETs, nc-only 0 cw-only 0) / take-predicated (shadow case
  re-derived DIV) / TC-residual (5 DIV). Base `make test` GREEN (api
  41/41, roundtrip 152/152, cli smoke 9/9, ROOT-TEST-GREEN).

## Mailbox + sidecar + NEXT

- Q1 (predicate-hunt: DIV-vs-benign features, shadow scope, narrowest
  shadow-aware rule) + Q2 (s47 drill, flood-guard hook audit, SPAN prize
  sizing): filed, cmp-verified, OPEN-carried to P26 (no same-wave
  answers at diet finalize; memo async).
- ANSWER-p24fixed-3 (399 blockers, Tier-B, fresh-live): was disk-only,
  now filed (this land). A1/A2 already on lane-4.
- NEEDS: N1 MOOT (no variant; 624-cell matrix adjudicates); N2/N3' UNUSED
  (0 Air slots both lanes); N3 anchor reused (p24-fixed job24a 45.33).
- memo2 sidecar (lanes/p25-memo2 @ base, live — EXCLUDED from this land,
  worktree untouched): rides P26-land on completion.
- NEXT P26: SPAN-discipline prize sizing (coverage, not offset) +
  flood-guard hook audit per Q2; LAZYPRE rules from live lists after;
  FLOOD trim LAST. PEEK family CLOSED — never re-propose PEEK trims in
  any duel/outcome/take-predicated shape.

## Land proof (first-hand, this worktree)

- base lanes/lane-4 @ 365a3343 (tip verified, drift 0); memo2 @ base.
- merges 35426c38 + c6643c8f: real merges, diet+memo ONLY, 0 conflicts
  (zero file overlap pre-checked); port/ diff vs base EMPTY both merges.
- filing 2c19f425: 3 files cmp-identical to main-disk bytes, `git add -f`
  (tmp/ ignored); lane-4 FF to tip; port/ diff vs base EMPTY at tip.
