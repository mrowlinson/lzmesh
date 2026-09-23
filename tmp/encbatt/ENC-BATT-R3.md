# ENC-BATT-R3 — oCOMP/pRAW minimal repros + root causes + fixes/amendments (EXEC)

Date: 2026-09-18. Lane: ENC-BATT (execution). Confinement: LZMESH-cleanroom
only; zero main-LZMESH contact. No commits. Builds on ENC-BATT-R2 (77 seeds,
47,740 cells, 6,198 ENC_DIFF, zero every other bucket).

## 1. RESULT (headline)

- Minimal oCOMP/pRAW repro per selector: e00 s01-n43-alphabet (n=43),
  e01 s63-n45-period (n=45, p16), e05/e09 s64-n26-period (n=26, p4).
  All four byte-level-diffed (oracle bytes fully parsed vs spec).
- Root causes (all four): e05/e09 = PORT-BUG (u12_slots_clean veto on a
  head-mismatched cross-head alias — layout byte-exact, gate wrong) →
  FIXED (FIX-A). e01 = SPEC-GAP (L1 take needs P0-insert model) → amendment
  R3-A1 filed. e00 = PORT-COVERAGE, spec-complete (L0 litonly-HUF shape
  missing) → work item R3-A2 filed.
- Bonus in-class fix: p64-PMAX gap (u18 PMAX 56 cap; 45 cells x e01/e05/e09)
  → FIXED (1-line PMAX64, 135/135 byte-identical).
- Battery deltas (CONFIRMED §6, exact match): e05 1086->1025 (-61: 16
  FIX-A + 45 p64), e09 1093->1032 (-61), e01 1896->1851 (-45 p64; FIX-A
  L1-no-op confirmed empirically), e00 2123 unchanged. Total ENC_DIFF
  6198->6031 (-167). Zero new buckets, zero flips outside R2 fail-set.
- L1 probe-model finding (R3-A1 evidence): L1 S=0-take ⟺ P0-inserted
  (proven: 5 alias-free cells MISSED clean-singleton slots → S=1 takes;
  s63 + synthetic fww.bin HIT aliased slots → S=0 takes); replacement is
  FWW not LWW at L1-h1 (LWW refuted ×2); P0-predicate OPEN (n/p/hb/ml/
  floors/TIER/G4/alias all ruled out, 888-cell pilot).

## 2. MINIMAL REPROS (oCOMP/pRAW, smallest per selector)

Files: `tmp/encbatt/r3-min-e{00,e01,e05,e09}.bin`. Selector form eXX (full).

### e05/e09: s64-n26-period (n=26, p=4, unit ca d4 f9 05)

- Oracle (27B COMP): tag=01 ds=26 bo=16 fo=16 blklen=26
  modes=0x248 (lit RAW, tok REPEAT, len REPEAT, dist REPEAT)
  tc=1 lc=1 litc=4 dc=1. Body: lit=ca d4 f9 05, tok=f4
  (V1=3 esc, mc=20 new), len=00 (lit-extra p-4=0), dist=03 (d=4 sb0).
  Footer bytes[16:26]=48 02 01 00 01 00 04 00 01 00. +END.
- Port (32B RAW): tag=00 ds=26 + input + END. First-diff byte 0.
- Oracle hex: `011a00000010001000cad4f905f4000348020100010004000100ff`
- e09 identical input/output (same cell).

### e01: s63-n45-period (n=45, p=16)

- Oracle (44B COMP): tag=01 ds=45 bo=28 fo=33
  modes=0x248 tc=1 lc=1 litc=16 dc=1. lit=first 16 (unit exact),
  tok=fb, len=0c (lit-extra p-4=12), dist=0f (sb1/low7, d=16 suf=0).
  lanes[28:33]=02 01 00 00 08: lane0=0x02 (suf0 + PAD1 file-bit m=1
  SET per S5.6 RULE-PAD1) + index 01 00 00 08 (ib=1, S3.3).
- Port (51B RAW). First-diff byte 0.
- Oracle hex: `012d0000001c0021008efdd4733ace3eeca51028ecbc838d4bfb0c0f020100000848020100010010000100ff`
- 405 smaller e01 ENC_DIFF cells precede it (all COMPvCOMP/oRAW/pCOMP);
  this is the first oCOMP/pRAW at e01.

### e00: s01-n43-alphabet (n=43, k=2 {0x1e,0xa0})

- Oracle (44B COMP): tag=01 ds=43 bo=11 fo=33
  modes=0x004a (lit HUFFMAN, tok REPEAT, len REPEAT, dist RAW)
  tc=1 lc=1 litc=43 dc=0. tok=c0 (lit3-esc/rep0/ml2, S3.13),
  len-extra=0x27=39 (43-4 rest, Q5), lit-HUF lanes bytes[11:33]
  (22B: table+bits+index over 2 symbols: 0x1e×26, 0xa0×17).
- Port (49B RAW). First-diff byte 0. TIER-1 D=43>33 keep; TIER-2
  outpos=43<=43 boundary-keep (S5.3 <= keeps).
- Oracle hex: `012b0000000b002100c02709000000100020008400402c40207075341a111101204a00010001002b000000ff`
- First e01... first e00 ENC_DIFF overall (tried=1): no e00 fails below 43.

## 3. ROOT CAUSES

### 3a. e05/e09-min: u12_slots_clean mismatch-alias veto (PORT-BUG, FIXED)

- Port locus: `lzmesh_u12_slots_clean` (src/lzmesh_enc.c), called from
  `lzmesh_u12_want` <- `lzmesh_u4_want_comp` <- `lzmesh_encode`.
- Probe (`probe_r3`): period=4, floors ok, rep2 dead ×3, layout ok
  (modes=0x248 bo=fo=16 — EXACT vs oracle), comp_keep=1 (TIER-1+TIER-2+
  Q1+Q18 all pass), but slots_clean=0 → want_comp=0 → RAW.
- Veto source: query h2-5B at p=4 reads slot 0xd1; insert i=2 h1-7B
  aliases it (CROSS-head: 7B-head vs 5B-head). Old rule: any i>=1
  alias → veto. But heads differ at byte 0 (f9 vs ca): under head
  verification (correctness-required — unverified slot reads corrupt
  on every hash collision) the alias can only MISS; oracle took d=4
  via h1+h3 (both sole-writer-{0}).
- Spec cite: S5.7/S5.8 (finder heads 7B/5B/3B, hash consts, take
  codes; candidacy moot when all live probes agree — see §4 soundness
  case). No spec change needed: the port gate was sufficient-not-necessary.

### 3b. e01-min: L1 single-probe slot MISS-or-q0 underdetermined (SPEC-GAP → R3-A1)

- Port locus: `lzmesh_u18_slots_clean` L1 arm (h1-only) — veto on h1
  alias {0,9} (same-head 7B, prefix 0, both hb). Layout exact
  (bo=28 fo=33 modes=0x248), comp_keep=1. want_comp=0 → RAW.
- Oracle took (d=16,S=0) exact-shape. At L1 the h1 probe is the only
  port-modelled probe and its slot is last-written (LWW) by i=9
  (mismatched) → port cannot prove the take. FIX-A's hit-rule keeps
  the veto (correctly: no alias-free probe at L1).
- Deeper (§5 R3-A1): L1 take-at-p ⟺ P0-inserted; replacement FWW;
  P0-predicate OPEN. Full evidence + experiments filed, no port change.

### 3c. e00-min: no L0-nonrun emit path (PORT-COVERAGE, spec-complete → R3-A2)

- Port locus: `lzmesh_encode` level-0 arm = runs-only (u10 litonly-run
  / u16 multi); ALL shape wants (u12..u35) exclude level 0
  (S5.7c "L0 no finding"); u10 requires is_run (lit-REPEAT 1B);
  u35 (lit-HUF) is L1-only.
- Oracle L0 shape is fully spec'd (S5.7c L0 row tc1/dc0/litc==ds +
  S5.5 mode tests + S3.7/S3.8 Huffman + S5.6 pads) — this is
  S5.9.a-blessed non-parity, not a spec gap.
- Blocking math: lit-RAW L0 single-block has fo=11+n>n — TIER-1 can
  NEVER pass; lit-REPEAT impossible (non-run). So L0-nonrun-COMP ⟺
  lit-HUF ⟺ the blocked Huffman lane/bit packer (want_comp seam
  comment). Fix = new L0-litonly-HUF u-shape reusing u4 core +
  u35-pack1 (NOT minimal → work item R3-A2, §5).

### 3d. In-class extra A: p64-PMAX gap (PORT-BUG, FIXED)

- All 45 "no-period-2..56" fails per e01/e05/e09 = battery p=64
  periods (p-choice 64 > U18_PMAX=56). Oracle: single-token P-SUF
  COMP 93/97B (sb3 d=64: low=7,suf=0,dsym=0x1f); port RAW.
- Root: arbitrary PMAX=56 cap ("sb<=2 kept"); emit path already
  handles sb≤7 (lane0 1B + PAD1 + btab(1,k)=0 rule). Fix: PMAX 56→64.
  Verified 135/135 byte-identical (all corpus p64 × e01/e05/e09).

### 3e. In-class extra B: L1 +1-delay COMPvCOMP ×5 (REMAINING, R-002-adjacent)

- s45-n27-p4, s61-n41-p8, s36-n48-p8, s39-n58-p8, s06-n60-p16 @e01:
  port COMP (S=0 shape) vs oracle COMP (S=1 shape: litc=p+1, take
  (d=p,S=1), bo/fo +1). E.g. s45: oracle litc=5 dist=03 (d=4,S=1).
- Root: P0 NOT inserted (R3-A1 §5) → S=0 MISS → take at p+1. Same
  P0-predicate unknowns as R3-A1; port fix rides A1 resolution.
  (NOT oCOMP/pRAW — both COMP — reported as adjacent remaining.)

## 4. FIXES LANDED (in-tree, uncommitted)

### FIX-A: head-aware slots relaxation (u12+u18; u15 inherits via u12)

Rule (per hb, per live query): an i>=1 aliasing insert is IGNORABLE
iff common-prefix(insert head, query head) < 3 (min-length window);
prefix>=3 → veto. PLUS ≥1 alias-free live query per hb whose slot's
SOLE writer is the same-head i=0 insert (guaranteed (d=p,ml)
candidate). L1 collapses to old rule minus the i0-absent hole
(strictly safer; provably zero behavior change on R2-identical and
R2-fail L1 cells — see report body notes).

Soundness case (replacement-agnostic × sharing-agnostic ×
verify-tolerant): (1) head match correctness-required (else every
hash collision corrupts; S5.8 ext-start + Q31 word-heads); (2) <3
prefix dies below L5/L9 fresh floor 3 under word-verify AND
extend-from-0 (periodic: extension past a mismatched head dies at
first differing byte); min-window conservative vs u64 word-compare;
(3) sole-writer hit reads q=0 under ANY replacement (singleton set)
and verifies (same head, periodic-identical bytes); (4) all other
live probes yield MISS or the identical (d=p,ml) → candidacy moot →
take=(d=p,ml) proven; (5) no takes before p on exact-periodic input
(extension (P,S<P) dies at byte 0 unless P==S); (6) +1/lazy/backext
claims inherited unchanged from u12/u18 (pre-existing); (7) P0 =
pre-existing U12-P0 assumption (unchanged exposure); (8) dual-hb
posture unchanged (proof required under both). L1: single probe →
mismatched-alias still vetoes (no hit probe) — s63 stays RAW by
design (R3-A1).

Verification before landing: H1 (regress-risk: current-accept +
identical + no-hit-probe) = 0/888 shape cells × L5+L9; H2 (FIX-A-new:
oracle shows EXACTLY predicted header+footer) = 16+16, H2bad = 0.
u18 emit byte-identity pre-proven on clean cells (2/2 full-byte).

Effect: e05/e09 min repros → IDENTICAL (27B); H2 lists 16 period
cells/level fixed (9 u12 + 7 u18). u33_take2_clean untouched
(exact LWW rule, e5-proven, different shape).

### PMAX64: u18 range 9..56 → 9..64 (sb3)

One #define + comment/doc updates (U18-PMAX retired). sb3 (d57..64)
flows through the general dist-split + lane0 rule; verified 135/135
byte-identical in-corpus (p64 × e01/e05/e09; p57..63 same-sb same-code).

### Files changed

- `tmp/portrepo/src/lzmesh_enc.c`: +`lzmesh_u12_head_prefix` helper;
  rewrote `lzmesh_u12_slots_clean`, `lzmesh_u18_slots_clean` bodies
  (FIX-A); `LZMESH_U18_PMAX` 56→64 + 7 comment/doc touch-ups.
- `tmp/portrepo/tests/unit/test_m32_slots_fixa.c` (NEW, maintained
  layout, public-API-only, mirrors test_m16/test_m21 conventions):
  7 byte-identity pins (FIX-A u12/u18 + PMAX64 × levels, all with
  roundtrip + determinism) + 2 XFAIL (R3-A1/A2 pending cells).
  `make unit` green (new test 7/0/2; full gate fail=0, XFAILs only).

## 5. AMENDMENTS / WORK ITEMS FILED (spec lane; SPECFINAL untouched)

### R3-A1 (SPEC AMENDMENT, S5.7c): L1 take-position rule + FWW + P0-predicate

Proposed spec text (append to S5.7c L1 row; grade PROBABLE):

"L1 first-take position (ENC-BATT-R3, PROBABLE): on exact-p-periodic
non-run input with floors+G4+TIER passing, the L1 take sits at P=p
(source 0) iff position 0 was hash-inserted (P0), else at P=p+1
(source 1). Basis: 888-cell corpus pilot (883 S=0 incl 4 h1-aliased;
5 S=1, all alias-free). Corollaries: (a) S-VIS-as-chain-membership
(v0=anchor=1, 0 never VIS) CONTRADICTS 883 S=0-takes — RESTRICT S-VIS
to S≥1 or restate as insert-fate; (b) L1-h1 same-head replacement is
first-write-wins, not last-write-wins (s63-n45: h1 writers {0,
9-mismatched}, take reads 0; synthetic fww.bin unit
414243501f73edad9e414243a54dca18: h1 {0,9-matched-pf3} + h3
{0,9-matched}, take S=0 — LWW predicts S≥1/MISS on both; h2 clean on
both keeps 3-probe+LWW formally alive — see (d)); l1fastB min-length-7
keeps the L1 probe h1-7B single; (c) probe-count (1 vs 3) is
port-irrelevant given per-position insertion-fate (M1≡M2 on P shapes;
FLAG if freshfrac gates per-head); (d) TENSION with Q26 h1-LWW interim
(cross-head collision winner — different question, KEPT OPEN) and
u33's L5-LWW take2 proof (level-dependent replacement possible —
FLAG). OPEN (R3-A1-P0): the P0-predicate. RULED OUT over 888 cells: n,
p, ml, hb(n), hb(n-p), floors, TIER-1/2, G4-rep, h1-alias topology
(S=1 ⟺ NONE of: (27,4),(41,8),(48,8),(58,8),(60,16) share any of
these exclusively). NEXT: P0-predicate hunt — (i) content-feature
pilot (head-hash ranges, unit entropy) on the 888; (ii) same-(n,p)
S=0/S=1 twin hunt; (iii) targeted all-dirty-both-hb construction
(brute-force unit bytes for h1+h2+h3 collisions; kills 3-probe+LWW
iff S=0-take) — construction protocol proven by fww.bin (dual-hb
h1-collision + planted ABC/9 self-similarity, found in <300k tries).
Port rule usable once P0 predicted: L1 u12/u18-slots accept-iff-P0
(FWW makes aliases harmless — sound given P0)."

Evidence artifacts: p0pilot3.py (888-cell pilot), fww.bin input +
matrix (this report §3e/R3-A1 notes), L1FAST_B.md (min-7, in-tree
prior), tmp/encbatt/r3-min-e01.bin (s63).

### R3-A2 (PORT-COVERAGE WORK ITEM, spec-complete — NO spec change)

"L0-litonly-HUF shape (S5.9.a; covers 2071 e00 cells): observed oracle
shape (s01-n43-alphabet, k=2 {1e,a0}): tc=1 dc=0 litc==ds tok=0xC0
(S3.13) len-extra=n-4 (Q5) lit-HUF lanes modes=(HUF,REP,REP,RAW)
(S5.5/S2.5) pads per S5.6. Construction: new u-shape reusing u4
Huffman core (package-merge/w23/Kraft/canonical) + u35-pack1
(lit-bit-cost, S5.5 rollback bits<8n, index pack, PAD1/B-TAB pads)
with L0 parse (no finder; tc1/dc0/litc==ds; Q18 litc≠0) + comp_keep
gates (TIER-1 D>fo; TIER-2 outpos<=n — e00-min sits ON the boundary
43<=43). Notes: lit-RAW L0 provably TIER-1-impossible (fo=11+n>n);
oracle L0 RAW→COMP onset n=43 for k=2 (sweep per texture owed by
implementing lane); multi-block L0 (u16 M12) stays runs-only (R2-T5
52 cells separate). Verify: e00 battery cells + byte-identity pins."

## 6. RE-RUN RESULTS (R2-equivalent full battery, post-fix)

Command (same 10-shard layout as R2):
`battery.py --oracle ./oracle_probe --port ./port_cli --out
results/encbatt-r3/shard<off> --tier full --seeds <n> --seed-offset <off>
--selectors e00,e01,e05,e09` (≈7721 shard-seconds total, ~13 min wall).

- **47,740 cells, 6,031 ENC_DIFF (-167 vs R2)**; every other bucket
  still ZERO (DEC_DIFF/ENC_ZERO_ASYM/DEC_ZERO_ASYM/CROSS_FAIL/
  ROUNDTRIP_FAIL/ORACLE_BAD/NONDET/CRASH/TIMEOUT all 0).
- Per-selector: e00 2123 (unchanged, predicted) | e01 1896->1851 (-45)
  | e05 1086->1025 (-61) | e09 1093->1032 (-61). EXACT match to §1
  predictions (FIX-A 16×2 + p64 45×3 = 167).
- Flip-analysis vs R2 fail-set: FIXED 167 (ALL pattern=period:
  period/e05 61 = 16 FIX-A + 45 p64; period/e09 61 same; period/e01 45
  = p64 only — FIX-A L1-no-op CONFIRMED empirically); REGRESSED 0
  (no R2-identical cell flipped to DIFF; H1=0 holds at battery scale).
- Repro re-runs: e05/e09 min → IDENTICAL (27B); e01-min still
  oCOMP/pRAW (by design, R3-A1); e00-min still oCOMP/pRAW (R3-A2).
- `make unit` green incl new test_m32 (7/0/2); build warning-free.

## 7. REMAINING CLASSES + NEXT LEGS

- oCOMP/pRAW residual (predicted): e00 2123 (2071 A2 + 52 T5-u16),
  e01 ~1851 (1141-? sparse repchain gaps (finder/general-COMP) + 402+402
  e05/e09 sparse + alphabet/textlike general-COMP + 4 L1-no-hit (A1) +
  5 L1-delay-COMPvCOMP (A1-adjacent)), e05 ~1025, e09 ~1032.
  Dominant residual = general-COMP coverage (S5.9.a architectural:
  alphabet/textlike/sparse need S5.3/S5.4/S5.8 general machinery),
  NOT gate conservatism.
- R2-L1 T4 (u23 tok_eq fold, MODES-only COMPvCOMP) still open —
  out of R3 scope, still the cheapest remaining fix.
- Next legs (rev R2 §6): L1 T4 fix; L2 R3-A1 P0-hunt (spec lane);
  L3 shape-coverage map (u19-assertion audit + hard-REPEAT verify
  ride along); L4 T5 u16 past 65535; L5 G8 fullrun; L6-L9 as R2.

## 8. ARTIFACTS

- Report: this file. Repros: `tmp/encbatt/r3-min-e{00,e01,e05,e09}.bin`.
- Tooling (tmp/encbatt, R2 convention): minrepro_r3.py (minimal
  oCOMP/pRAW scan + header/footer parse), hunts3.py (H1/H2 FIX-A
  safety hunts + shared slots/layout/oracle helpers), resid3.py
  (R2 period-fail veto histogram), l1probe3.py (L1 h1/h3 matrix
  hunt), p0pilot3.py (888-cell take-pos pilot), probe_r3.c/probe_r3b.c
  (in-port gate walks; built to /tmp, not committed).
- Fix snapshot: `tmp/encbatt/lzmesh_enc.FIXA.c` (post-FIX-A pre-PMAX).
- Battery: `tmp/portrepo/results/encbatt-r3/` (10 shards + logs).
- Unit test: `tmp/portrepo/tests/unit/test_m32_slots_fixa.c`.
- FWW discriminator: `tmp/encbatt/r3-fww.bin` (matched-alias synthetic;
  unit bytes also in §5/R3-A1).
