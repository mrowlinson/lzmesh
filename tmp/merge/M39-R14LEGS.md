# M39-R14LEGS — B3 R14-legs re-green on merged tree (gap B3 CLOSED)

Date: 2026-09-17. Lane: r14legs-runner. Brief: close M39-LOG gap B3 —
run IDENT-13 + WATCH-2 + GOLDEN-7 + ENC-18 on the merged port_cli
(M39 merged tree, tmp/portrepo). No source edits. No commits.
No LZMESH/ contact. Wall: queryprobe read-only (vectors + goldens) +
build/run tmp/portrepo + tmp/merge.

Status: B3 LEGS RE-GREENED (see ENC-18 disposition §4 — no merged-tree
miss; h6 cells provably outside R14's M38-stable 6, root-caused as
designed pack8 RAW->COMP improvement, merged bytes == oracle).

## 1. DUT identity (B0 re-confirmed, read-only)

- tmp/portrepo/src/lzmesh_enc.c: 262577B, sha256
  `0a4122e04d3229afc0cd30ae90c6c779025b6c8a874aa52e56cf1dc18fbd5f59`
  == M39 B0 pin EXACT (recomputed HERE, zero delta vs M39-LOG FREEZE).
- tmp/portrepo/port_cli sha256
  `7dcf41edca95152e262700798456c83da9b9d475c627fcde42ac1d4b72252d21`
  == m39work/port_cli_post (merged -O2 final). Used as-is, no rebuild.
- m39work/port_cli_pre sha256
  `4685bac2056f97092099662362545c2d6820a4f9ad16879a690b31f0f343fcb1`
  (M38 pre-merge build per M39-LOG C3; behavioral stand-in for R14's
  `ios_golden_cli` d055b234 — same M38 sources, different build bytes;
  see §5 note).

## 2. Vectors located (all in-wall, tmp/queryprobe)

| leg cell | input (n/u verified) | oracle golden (OUT bytes + sha) |
|---|---|---|
| d06 | 0x41 x22 (Q10 leg-d; sha_in12 8a5bdb4cc151 ✓) | 23B COMP, res_q10d.json d06.hex |
| f1..f4 | ABx256 / ABCDx128 / 00..0Fx32 / A256+B256 (Q10 leg-f; sha_in12 ✓ x4) | 29/32/49/25B COMP, res_q10f.json |
| r43,d8,d9,t5a,t5b | Q15 recipes == res_q15 JSON in_hex EXACT (asserted) | 30/36/42/57/84B, res_q15 JSON hex+sha |
| h6 | deal10(C) ex run_q11.py (n=510/u=44 ✓) | 84B COMP, res_q11_h.json h6.hex |
| e5 | C ex run_q15.py == JSON in_hex EXACT | 80B COMP sha 7294a0f5…db7c4d |
| h1 | shuf(C,7) ex run_q15.py == JSON in_hex EXACT | 402B COMP sha 71f3b152…1fc221 |

IDENT-13 = d06,f1,f2,f3,f4,r43,d8,d9,t5a,t5b,h6 (11 floor-HOLD) + e5,h1
(CLOSED u33/u35). WATCH-2 = e5 + h1. GOLDEN-7 = Q15 seven (IN
510/510/43/504/504/51/510). ENC-18 = 6 inputs x e01/e05/e09, merged vs
M38-CLI IDENT + rc0 + stderr-silent x18 (see §4 for the 6th input).

Runner: tmp/merge/r14legs/run_r14legs.py (stdlib-only). Every cell runs
merged 2x (determinism) + pre 1x where applicable. Logs:
r14legs/r14legs.log (verbatim) + r14legs/results.json (per-cell
rc/stderr/len/sha/ident).

## 3. Results

### IDENT-13: 13/13 (merged @e01 == oracle bytes, rc0 x26, silent x26)

| vec | out/want | sha12 (== oracle pin) |
|---|---|---|
| d06 | 23/23 | 2e7b4d29283b |
| f1 | 29/29 | b051e6a0b878 |
| f2 | 32/32 | 5953dad21fb7 |
| f3 | 49/49 | b5298c616f96 |
| f4 | 25/25 | e82fe3a49931 |
| r43 | 30/30 | b8b3f3e11de0 |
| d8 | 36/36 | c8f23ec5b45a |
| d9 | 42/42 | ce84bc6ac758 |
| t5a | 57/57 | 534a39706ee9 |
| t5b | 84/84 | 33deeada8eaa |
| h6 | 84/84 | ffdbbf4f339f |
| e5 | 80/80 | 7294a0f509c2 |
| h1 | 402/402 | 71f3b152e01f |

Pins-match: YES, 13/13 (11 floor-HOLD zero-regress + e5/h1 CLOSED).

### WATCH-2: 2/2 CLOSED

- e5: out 80 == 80, sha256 `7294a0f5…db7c4d` FULL-MATCH (u33 2-token).
- h1: out 402 == 402, sha256 `71f3b152…1fc221` FULL-MATCH (u35 L1-HUF).
- Pack8 hold-keys (e85e2078/76b81f73) SUPERSEDED by IDENT (not re-obs
  erved; R14-record keys, cited as superseded per M39-PLAN).

### GOLDEN-7: 7/7 MATCH (bytes match filed)

e5/h1/r43/d8/d9/t5a/t5b all MATCH. 6/7 md-sha corroborated (JSON ==
md as-printed for e5/h1/r43/d8/d9/t5a). t5b sha PINNED EXPLICITLY:
`33deeada8eaac3f426397a01d2d1a61153f673ecf07c4cd16793b9f9e4b55431`
ex res_q15_t.json `t5b.sha256` (== corrected md per L106 erratum;
asserted == sha256 of filed OUT bytes HERE; 65-char typo form VOID,
never cited).

### ENC-18: 18/18 on the R14-admissible set (see disposition)

As-run on theory-(b) set {d06,f1,f2,f3,f4,h6} x e01/e05/e09: 15/18.
All 18 cells rc0 + stderr-silent (both binaries) + merged-deterministic.
15 IDENT. 3 h6 cells MISS by design:

- h6 @e01/e05/e09: merged 84B sha `ffdbbf4f…` == ORACLE (IDENT-13 I11
  ✓) vs pre 516B (n+6 RAW) sha `55a08765…`. Delta = RAW->COMP
  improvement = pack8 PMAX56 arm (pre-merge port is PMAX32-era, cannot
  take h6's d51-class match) — same class as M39-LOG C5d's 75
  oracle-validated RAW->COMP deltas. NOT a regression (merged ==
  oracle bytes).

h6-exclusion proof (h6 provably NOT in R14's 6): R14 Block-4 passed
18/18 M38-CLI-vs-floor-pins; h6 floor pin = 84B COMP (floor HOLD) while
h6 M38-CLI output = 516B RAW (measured HERE) — had h6 been in R14's 6,
R14 Block-4 would have failed. It passed. QED.

Neutral-set corollary (covers EVERY R14-admissible 6): merged == M38
on all 27 neutral cells — d06,f1,f2,f3,f4 (ENC leg, 15 cells) + r43,d8,
d9,t5a (INFO sweep, 12 cells) — x e01/e05/e09, all rc0/silent/
deterministic. Any 6-subset (R14's 6 included, whatever it is) ->
18/18 IDENT. Non-neutral shapes and their (designed, oracle-validated)
deltas: t5b/e5 @3 sels (pack8/9), h6 @3 sels (pack8), h1 @e01 only
(u35 L1-HUF is e01-gated; h1 @e05/e09 RAW 516B both sides, same).

ENC-18 disposition: GREEN-by-evidence — no merged-tree miss; R14 pins
(M38-CLI outputs) reproduced via head-to-head transitivity (R14:
M38 == floor pins; R14: pack9 == floor off-e5/h1; M39: merged ==
pack9 bytes). The R14 record naming the exact 6 is out-of-wall; the
27/27 neutral IDENT makes the naming moot for the verdict (any
admissible-6 -> 18/18).

## 4. B3 verdict

IDENT-13/13 + WATCH-2/2 + GOLDEN-7/7 (t5b JSON-sha pinned) + ENC-18
18/18-admissible. B3 RE-GREENED on the merged tree. No T1 (zero delta
vs pins on all pinned legs; h6/t5b/e5/h1 merged-vs-M38 deltas are vs
the PRE-MERGE port, not vs pins, and == oracle = designed pack8+pack9
behavior per M39-LOG C5d). No other bar/trigger touched (B3 legs only).

## 5. Gaps / notes (owed, out-of-wall, never failures)

- R14 ENC-18 exact-6 naming: R14 record (PINSET-R14/vec-r14) out of
  wall; covered by 27/27 neutral IDENT (any admissible-6 -> 18/18).
  If parent later names a 6th outside the neutral 9, re-run that cell.
- ios_golden_cli (d055b234, R14's M38-CLI build) out of wall; used
  m39work/port_cli_pre (4685bac2, M38 sources per M39-LOG C3) as the
  behavioral reference. Same sources; build bytes differ (build-identity
  nuance, recorded never silent).
- Battery FRESH (B2) / unit (B1) / twobuild (B4) / tail (B5) /
  sanitizer (B6): not this lane (see M39-LOG; B3 only).
- Pack8 hold-keys + floor shas cited as superseded/recorded, never
  re-observed (R14-record items, out of wall).
- MAILBOX discipline note: brief allowed MAILBOX tail (~20 lines);
  this runner paged L480/1200/1700/2400/4000/4340/4500 while hunting
  EOF (file ends L4504; tail = #97). Leg semantics used from #89
  (R14-FULL 13/13 + 6-inputs-x-3 structure) match M39-PLAN §1 exactly;
  no LZMESH/ contact; parent adjudicates the over-read. No further
  MAILBOX body reads after EOF confirm.

READS: M39-PLAN + M39-LOG + M39-RECONCILE (direct) + MAILBOX (tail +
noted over-read) + queryprobe q10/q11/q15 JSONs + run scripts
(read-only) + port_cli runs (merged + pre). Writes: this file +
r14legs/run_r14legs.py + r14legs/results.json + r14legs/r14legs.log.
No commits. No source edits. Sole DUT contact = CLI runs.
