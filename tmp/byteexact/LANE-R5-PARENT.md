# LANE-R5-PARENT (R5 land: ranking + flagship HOLD; PROGRESS)

verdict: PROGRESS (ranking landed, flagship fully-gated NO-SHIP) | base: lanes/lane-4 @af5324c8
branch: lanes/r5-land | worktree: tmp/wt-r5-land
style: caveman. fragments. numbers-first.

## 0. HEADLINE

- SHIPS: 0. ranking bench-only (771 files, port/src untouched).
  flagship QBR HELD (narrowed bar missed, see sec2).
- Ranking: 24/24 adjudicated (23 SEP/1 OV), EXACT recompute,
  oracle 24/24 green. top-3 all enc: mixed L9 -77.4%,
  text L9 -75.6%, mixed L1 -74.9%. mixed-L5-dec CONFIRMED
  (925.93 vs R4-opt 929.38 -0.4%, runs 912-947 tight).
  S19 subsumed. 8/8 R4 levels within 0.4%. 0 regressions.
- Flagship R5-QBR +173/-15: bytes 18800 DIV=0 (FULL/HOLD/FRESH
  rerun first-hand 12784/3008/3008 all 0) + smoke 12/12 IDENT +
  units 1076/0 x2 parity (default+scalar, fail 0 warn 0) +
  Air L9-only n=25: text +1.6% SEP, mixed +2.6% OV, 0 slower.
  narrowed SHIP needs mixed >=5 rel-pts SEP. mixed +2.6 OV.
  NO-SHIP. gap-share: mixed +0.59pp, text +0.39pp. both <5
  either convention. unambiguous.
- Memo: NOT merged (bed-only, resident, no merge rec).
  r5-falsify out of scope. ignored.
- Q/A: 2/2 filed+answered in-wave, both consumed-as-kill.
  global diff 0 (238/238 paired).

## 1. COLLECTION (committed-only; 3/3 clean, 0 uncommitted)

| lane | SHA | verdict | port delta |
|---|---|---|---|
| r5-regate | 6feed0ade | RANKED 23/1 | air_matrix.sh pins only |
| r5-flagship | 04a59855b | SHIP-CANDIDATE | enc.c +173/-15 |
| r5-memo | 2b4eeb5b7 | resident beds | census flags (bed-only) |

- Worktree dirt audit 3/3 clean (status empty). rev-parse match.
- Uncommitted: NONE on lanes. main dirt (9408 paths, Sep-24
  files) untouched, does not exist for this land.
- r5-falsify cb56e2787 (h2-end1 moot) out of R5 scope. ignored
  (R4 c2push precedent).

## 2. GATES (flagship narrowed R5 experiment, first-hand)

### bytes: PASS (rerun local, fresh CLIs)

- base enc f4cc2699 (= R4 pin) vs new f4d60b9a. dec 5fa2dea5
  both (untouched). bins differ (299784/299752).
- FULL 12784 DIV=0 (63.7s) + HOLD 3008/0 (12.6s) + FRESH
  3008/0 (13.0s) = 18800 DIV=0. div.tsv header-only x3.
  matches committed summaries EXACT (cells/div).
- smoke 12/12 IDENT base-vs-new (text 138269/82232/79704/79169;
  mixed 87875/34181/32799/32708; zeros 79/27/27/27). pins hold.
- committed smoke log: NONE (doc-only). FULL subsumes (same
  corpus+selectors, 18800 cells). accepted.

### units: PASS (rerun local, both trees, CLI-built)

- base default 1003 sum / 1076 ^PASS, fail 0, warn 0.
  flagship committed default same 1003/1076 EXACT.
- base scalar 1003/1076, fail 0. flagship committed scalar
  same EXACT. parity x2 first-hand.
- lane-doc "1033/0/6/6": TYPO. actual 1076 ^PASS (R4 1076
  matches) / 1003 sum. xfail 6 / xpass 6 hold. gate passes
  on parity, not the typo.
- CLI-build note: `make unit` alone skips 9 CLI-edge tests
  (m19-cli-cap 7 vs 16). land rebuilt port_cli first both
  trees. parity on full 16.

### Air affected-cells (L9-only, n=25, committed TSVs): PASS as evidence, FAILS ship bar

- scope: BENCH_LEVELS=9, 6 cells (text/mixed/zeros L9 enc+dec).
  RUNS=5 REPS=5, AB-interleaved, pin taskpolicy-t0l0 uniform.
- GATE.log: 10/10 PASS, load1 1.21 flat, rows 30/30 (6x5).
  builds warn 0, enc md5s base f4cc2699 / new f4d60b9a.
  quiet box (Backblaze idle per lane; load1 confirms).
- recompute from committed TSVs: cmp1 (n=15) EXACT + cmp2
  (n=25) EXACT (diff empty vs committed cmp1/2.txt).
- cmp2 (n=25/25): text L9 enc +1.6% SEP (4.419-4.486 vs
  4.495-4.563, opt faster). mixed L9 enc +2.6% OV (base
  65.48-67.37 vs opt 67.22-69.25, overlap 67.22-67.37).
  dec +0.3/+0.0 OV. zeros +0.0 OV. 1 SEP-faster, 0 slower.
- cmp1 (n=15): mixed +3.1% OV (touching), text +1.8% OV,
  0/6 SEP. same direction x2 runs (mixed +3.1/+2.6).
- scope gap (carry): u37_best r0 path + parse hoists touch
  L1/L5 enc too (rep_r0 all levels, slot_r0 L5/L9, cutlive
  L1/L5/L9). prescreen L9-only MISSED L1/L5 enc. moot for
  NO-SHIP (no risk shipped). R6 must gate L1/L5 if QBR
  revisits. recorded S21.
- PMU (committed branch-cells.csv, counts only): retired
  branches -5.39%/rep, taken -4.25%/rep (load-immune).
  __text -2112B (-0.9%). 0 new calls. mechanism consistent
  with +2-3% (not +5%).

### narrowed verdict: NO-SHIP (HOLD)

- rule: SHIP iff 0 SEP-slower affected + mixed-L9-enc >=5
  relative pts SEP.
- 0 slower: HOLDS (1 SEP-faster, 5 OV, 0 slower).
- mixed >=5 SEP: FAILS. +2.6% OV (touching, honestly OV).
  run1 +3.1% OV same story. not SEP, <5.
- gap-share cross-check (vs fresh ranking medians):
  mixed +2.6 rel = +0.59pp (-77.41% -> -76.82%).
  text +1.6 rel = +0.39pp (-75.59% -> -75.20%).
  run1 mixed +3.1 rel = +0.70pp. all <5 either way.
- conventions: R3/R4 pp==relative (union-gate uplifts called
  pp verbatim). R2-regate pp==gap-share (delta-pp column =
  port-vs-apple gap diffs). quoted BOTH above. fails both.
- disposition: HOLD (bytes-green + units-parity + 0 slower +
  consistent +2-3% signal). carry QBR + touch-point + L1/L5
  gap. NOT killed (correct, prized-but-small). S21.

## 3. RANKING (regate 6feed0ade, first-hand read)

- 24/24 adjudicated: 23 SEP, 1 OV (zeros L0 dec, floor,
  n=62/70). cell-by-cell identical verdicts to R1/R2.
  0 SEP flips. zeros cells floor artifacts (never quoted).
- top-5: mixed L9 enc -77.4% (#1) | text L9 enc -75.6% (#2) |
  mixed L1 enc -74.9% (#3) | text L9 dec -72.1% (#4) |
  text L5 dec -71.8% (#5). top-3 now ALL enc (decode fell
  out after R3+R4).
- decode jumps (R3 x R4 compound, all SEP): text dec
  +11.2/+11.2/+11.8pp (1.66x closes: R3 +43% x R4 +16%).
  mixed dec +9.9/+12.1/+12.7pp (1.41x/1.54x/1.52x; L5:
  R3 +37.2% x R4 +11.9% = 1.54x closes).
- enc nudges (R4 enc5): text L5 +1.0pp (+2.7%, R4 gate +2.8
  SEP matches). mixed L5 +1.1pp (+3.6%, R4 gate +2.7 OV;
  level 106.93 vs R4-opt 107.02 within 0.1%).
- flat: L9/L1 enc +0.1/+0.4pp. L0 +0.1/+0.6pp (R2 store
  wins hold). text L0 enc +3.5pp (wide-band noise).
  zeros L0 enc -2.4pp (apple edge jitter, floor).
- mixed-L5-dec CONFIRMED: fresh 925.93 (850-984) vs R4-opt
  929.38 = -0.4%. per-run 912-947 all 10, run2 912.41
  in-family, NO outlier. 8/8 R4 levels within 0.4%
  (mixed L1 dec EXACT 833.33). OV was artifact. S19 CLOSED.
- gates: SLOT-OK, TREE-PIN-OK (R4 md5s), CORPUS-PIN-OK 3/3,
  BUILD-MATRIX-OK 0 warn, ORACLE-GATE 24/24 (sha 1e627ce5
  == R1/R2), quiet try-0 (load1 1.37), 10/10 runs 168/168
  rows both sides, bytes IDENT=9 DIV=3 X-OK=12 XB=0 all runs
  (DIVs byte-identical x10 to R1/R2), recompute EXACT-24/24
  (recompute5.py = R1 verbatim, checker EXACT).
- files: 771 (air_matrix.sh pins R2->R4 + LANE doc +
  matrix ev 767 + recompute). bench-only proven (port/src +
  include + tests untouched).

## 4. GRADE

- rule: PROGRESS iff ranking committed AND flagship committed
  fully-gated verdict.
- ranking committed: YES (6feed0ade, 771 files, sec3).
- flagship fully-gated: YES (bytes + units + Air all gated
  first-hand, verdict NO-SHIP/HOLD adjudicated sec2).
- GRADE: PROGRESS (no ship; ranking + verdict landed).
- bank: STAYS (progress made; R6 seeds sec9).

## 5. Q/A MAILBOX (2/2 filed + answered; force-added here)

| Q | need | A verdict | consumed |
|---|---|---|---|
| r5flag-1 | both-hit census | mixed 39/22113 (0.176%), text 134/32620, mixed-L5 40/22281; transfer 212/212 Y + 1 NA | YES (E3 reorder killed, scope tiny) |
| r5flag-2 | margin/peek filter | max win clen 24 mixed / 14 text; LAW h-win <=> sbmg>0 AND r0-lost (0/30673 contra); peek==duels 5590; post-win extends 0; histay 146/146 | YES (clen-filter killed, prize ~0.005%) |

- global diff 0 at land (238/238 Qs paired; 3 answers
  without Q are pre-existing p10-AIR notes, not Qs).
- Sep-24 files untouched in main dirt, not landed here.

## 6. KILLS / CARRIES (SKIPPED.md landed alongside)

- KILL-at-land: NONE (HOLD carries, not kills).
- CLOSE S19 (mixed-L5-dec re-gate): SUBSUMED by ranking
  (CONFIRMED above, no outlier, 8/8 within 0.4%).
- CLOSE S20 (R4 flagship opener): R5 flagship RAN (QBR,
  held below bar). see S21 for carry.
- OPEN S21 (R5 QBR hold): +173/-15 enc-only, bytes 18800/0,
  units parity x2, PMU -5.4% branches, Air n=25 text +1.6%
  SEP / mixed +2.6% OV / 0 slower. fails narrowed >=5pts
  SEP. L1/L5 enc affected-but-untested (prescreen L9-only).
  kills banked: clen-filter (~0.005%), E3 reorder (0.176%),
  cuts-scan (ncut=0). reopen: >=5pts L9 mechanism, or QBR +
  L1/L5 gate if bar lowers. src lanes/r5-flagship @04a59855b.
- nits: flagship lane-doc "1033" typo (actual 1076/1003,
  sec2). committed smoke log none (FULL subsumes). BSD
  `paste -sd+` usage error in regate job log (R1/R2 same,
  cosmetic).

## 7. MEMO (lanes/r5-memo @2b4eeb5b7: NOT merged)

- 70 files, bed-only. 2/2 answers (sec5) + census fwd-port
  (EXACT 3way, markers 13/75) + decres-probe repair (8
  mirrors, transfer 104/104 EXACT) + S18 pads map + PMU
  smoke. flag-off FULL 57904/0 PASS (2270s, findings empty).
  smoke 1232 PASS. copy-bytes 12/12. R2 counts EXACT.
- no merge recommendation (verdict RESIDENT). rule: merge
  ONLY if zero behavior delta proven AND memo recommends.
  beds are not ship code. left on branch + referenced.
  reusable for R6 via checkout.

## 8. LAND RECORD

- land: FF lanes/r5-land -> lanes/lane-4 (docs-only; port/src
  == af5324c8 EXACT md5 f4cc2699/5fa2dea5; SHAs in reply).
- files: port/bench/air/air_matrix.sh (pins R2->R4) +
  tmp/byteexact/LANE-R5-REGATE.md + tmp/matrix-r5regate/
  (ranking, 771 files) + tmp/byteexact/LANE-R5-PARENT.md
  (this file) + tmp/{queries,hints/answers}/ (2+2 wave
  files, force-added) + tmp/SKIPPED.md (S19/S20 close,
  S21 open). NO port/src change. NO tmp/r5flagship/ merge
  (HOLD evidence stays on flagship branch). NO memo merge.
- README: NO FOLD (code-identical, R4 tables current; regate
  uses in-process Apple vs README piped-Apple, not mixable;
  port medians within run noise; see sec3). verified, not
  changed.
- export: port/release/export.sh from tip twice-identical
  (tree-sha256 in reply) + public push (gh clone -> cp ->
  commit -> push; clone-verify TREES-IDENTICAL). bench
  script pins sync (air_matrix.sh R2->R4) + r3gate/r4land
  if public behind.
- public SHA: in land reply (mirror commit after push, or
  IDENTICAL-no-push if public already current).
- cleanup: r5 claims NONE (no CLAIM-r5* or air-slot in main;
  flagship/regate released theirs). R5 worktrees KEPT
  (r5-flagship, r5-regate, r5-memo, r5-land). all other main
  dirt + Sep-24 files untouched.

## 9. NEXT (R6 seed)

1. mixed-L9-enc flagship, round 2. QBR banked (+2-3% real,
   PMU-proven). need >=5pts mechanism (take-identity 12-15%
   says index work changes takes; emit-side 10.9x branch gap
   untouched; 39-row both-hit pins recorded). gate L1/L5 enc
   alongside L9 (u37 shared).
2. mixed run-spread source (why L9 bands touch 67.22-67.37).
   tighter box or bigger n if bar nears.
3. enc0 L0 + enc9text F2 stays carried (S17/S18). no new data.
4. memo census reusable as-is (r5-memo branch).
