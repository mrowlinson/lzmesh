# ENC-TRIAGE-R9 — adjudication of the R8→R9 −12 ENC delta

Lane: R9-ENC-TRIAGE. Wall: RUN-R9 + DIVERGENCE-R9 + DIVERGENCE-R8 + M39-LOG +
MAILBOX-tail + round9 slice logs/checkpoints/findings (read-only) + single-cell
confirms vs filed pins. R8 findings/checkpoints, corpus manifest, oraclecache:
OUT OF WALL. No commits. No LZMESH/ contact.

## Verdict: ADOPT-R9-pins

Adopt R9 as the M39-era ENC baseline: ENC 16782, COMP-match 13758/30432
(45.18%), per-sel e00 4515 / e01 4391 / e05 3930 / e09 3946, E1 16020 /
E2a 0 / E2b 654 / E2c 108, DEC 0, ADV 0. The −12 is a designed pack9-arm
narrowing, fully explained, zero contamination on every in-wall check.
M38-era 16794 pin SUPERSEDED (decoder-only bar; M39 merged pack8+pack9 ENC
by design, M39-LOG carried the fullrun as owed gap — R9 IS that regrind).
Confirmatory R8-failset diff owed to a granted lane (names the 4 inputs,
live-confirms the 12 closed vectors) — NON-BLOCKING, see Gaps.

## 1. The 12 flips (wall-permitted granularity)

Runner-reported cross-round shape (from out-of-wall round8 logs;
consistency-verified in-wall, not independently re-derived):
- Narrowed seeds: s35 / s41 / s55 / s75, −3 each. Other 73 seeds R8-identical.
- Per-sel: e01 −4 (4395→4391), e05 −4 (3934→3930), e09 −4 (3950→3946),
  e00 EXACT (4515→4515).
- Per-(seed,sel): one closure per non-e00 sel in each narrowed seed.

Forced structure (4×−3 = 3×−4 = −12 admits exactly one shape): **4 distinct
battery inputs (one per narrowed seed) × 3 selectors (e01/e05/e09) = 12
cells.** Each of the 4 inputs closed on ALL THREE non-e00 sels — the same
fire-pattern as the M39 sweep (24 periods × 3 sels + 1 text × 3 sels).
Exact input IDs/shapes need the R8-failset diff (out of wall; owed lane).
RUN-R9 closed_cells scan: no single (family,size) isolates the 12 →
per-seed inputs differ, consistent with corpus randomness (each seed mints
different input instances; 12 of 59752 hit pack9-arm-routable shapes).

R9-side in-wall recounts (this lane, findings.jsonl + checkpoints):
- rows 16782; per-sel e00 4515 / e01 4391 / e05 3930 / e09 3946 ✓
- s35 217 / s41 218 / s55 195 / s75 214 ✓ (= runner R8-implied +3 each)
- RAW-shaped (p==n+6) 16020 = E1 ✓; p>o 16032 / p<o 723 / p==o 27 ✓
- checkpoints 77, findings-sum 16782, cells-sum 59752 ✓
- buckets {ENC_DIFF: 16782}, checks {ENC: 16782}, zero other rows ✓

## 2. Genuine-close vs suspect — all 12 GENUINE, zero suspect

Every flip is E1-class RAW→COMP-identical (port now byte-identical to the
cached oracle COMP bytes). Evidence per closure group (all 4 inputs share it):
- (a) E1-only: E1 −12 (−4 per non-e00 sel); E2a 0; E2b/E2c counts, per-sel
  splits,-firstdiff@5, shapes, bo-fo ALL R8-exact. No partial-match weirdness.
- (b) Selector pattern matches M39 arm behavior EXACTLY: fires on e01/e05/e09,
  never e00 (sweep: e00 byte-identical; battery: e00 4515 exact).
- (c) Oracle-validated in the strong sense: closed ≡ port bytes == cached
  oracle bytes; cache pins HELD (zips mtime/size == R8, 112/112 live==cache
  slice-1 audit, 16782/16782 supplemental live re-encode). Sweep exemplars
  additionally Apple-oracle-decode-validated 75/75 byte-exact.
- (d) COMP-match +12 exactly compensates ENC −12 (13746→13758); oracle totals
  COMP 30432 / RAW 29320 R8-exact; tag census closes (616+28596+13758 /
  16674+108 = 59752).
- (e) Slice cum R8-exact until first narrowed seed, then monotonic
  0/0/0/0/0/−6/−6/−9/−9/−9/−12 — steps land exactly on slices holding narrowed
  seeds; no oscillation, no reopenings anywhere.
- Suspect count: 0. No flip needs a non-arm explanation; magnitude gap vs the
  75-cell sweep is corpus composition (sweep = 234 crafted periodic/text
  cells; battery = 59752 mixed cells, 12 arm-routable), not a miss.

Masked-churn bound: counts alone can't exclude E1 closure+reopening pairs,
BUT any reopening must be E1 (every other class/cut R8-exact), the sweep
showed ZERO reverse deltas (75 RAW→COMP, 0 COMP→RAW, boundaries p32/p33
exact), slice cum is monotonic, smallest-repros + floor-check byte-identical.
Churn implausible; R8-diff lane closes it formally (non-blocking).

## 3. Contamination check — all triggers NEGATIVE

- DEC 0 (summary buckets ENC-only, dec_triage 0 rows, triage_pre non-ENC 0) ✓
- ENC 16782 < 16794, narrowing direction = designed (pack9 arms ADD matches) ✓
- E2a 0; E2b/E2c exact ✓
- e00-exact HOLDS (4515; all e00 cuts incl. smallest/floor byte-identical) ✓
- COMP UP (+12) ✓
- Oracle/cache pins HELD (112/112 + 16782/16782; DUT sha pre+post match,
  runner-reported B0) ✓
- Resume mismatch 0 (resume chain 0/7/…/70 continuous) ✓
- Unexpected moves: NONE — 73 seeds R8-identical, zero reopenings, zero
  non-ENC rows, zero ADV findings, smallest-live + floor-check + OPIN-pinned
  lens byte-identical.
- Single-cell confirms (this lane, R9 DUT vs filed pins): smallest-e01
  s00-n000025-zeros-v1 → 26B sha c53ce7231d468d90 EXACT; smallest-e09
  s12-n000025-zeros-v1 → 26B sha c560c707f3947a75 EXACT. 2/2 byte-exact.

M39-prediction match: C5d sweep predicted RAW→COMP narrowings confined to
new-arm shapes on e01/e05/e09 with e00 untouched and zero reversals.
Battery R9 shows exactly that signature at corpus scale (−12). Direction ✓,
selector-confinement ✓, e00-untouched ✓, zero-reverse ✓.

## 4. Gaps (owed, non-blocking)

1. Exact identities of the 4 closed inputs (IDs/shapes/sizes) — needs
   R8-failset diff; granted lane owns.
2. Fresh live-oracle re-confirm of the 12 closed vectors (closed ≡
   port==cache; cache pins held; live leg owed for completeness).
3. Runner-reported-from-out-of-wall items (consistency-verified here, direct
   re-derivation owed to granted lanes): R8 per-seed/per-(seed,sel) counts,
   B0 DUT-sha pin, M39-LOG unit/table claims carried second-hand.

## 5. Pin record (adopted)

ENC 16782 | COMP 13758/30432 (45.18%) | e00 4515 / e01 4391 / e05 3930 /
e09 3946 | E1 16020 (e00 4515 / e01 3875 / e05 3807 / e09 3823) / E2a 0 /
E2b 654 (e01 458 / e05 98 / e09 98) / E2c 108 (e01 58 / e05 25 / e09 25) |
DEC 0 | ADV 0 | cells 59752 | oracle COMP 30432 / RAW 29320.
DUT: bin-port-r9-1709-128248 (M39 merge tree, sha 0a062fed runner-reported).
