# ENC-BATT-R2 — 77-seed full-tier encode battery (EXEC)

Date: 2026-09-18. Lane: ENC-BATT (execution). Confinement: LZMESH-cleanroom
only; zero main-LZMESH contact. M39 frozen in-tree (enc pin re-verified
`0a4122e0…` exact). No commits.

## 1. RESULT (headline)

- **47,740 cells** (77 seeds x 155 inputs x 4 selectors), tier full.
- **6,198 ENC_DIFF (13.0%)**; **zero every other bucket**: DEC_DIFF 0,
  ENC_ZERO_ASYM 0, DEC_ZERO_ASYM 0, CROSS_FAIL 0, ROUNDTRIP_FAIL 0,
  ORACLE_BAD 0, NONDET 0, CRASH 0, TIMEOUT 0.
- Meaning: port bytes ALWAYS valid + oracle-decodable; divergence is
  pure encoder-choice (shape/gate/mode), never corruption. Port is an
  **S5.9.a non-parity encoder** (narrow shapes + RAW fallback; general
  COMP blocked per `lzmesh_encode` header comment: scheduler/R-100/
  R-002/HDRBIT). R1-G1's "ENC_DIFF=0 bar" is REFUTED as a near-term bar;
  §6 re-bars per class.
- Wall ~18.5 min (10 shards x ~1090 s parallel); CPU ~3 h.

Command (10 seed-shards, xargs -P10):
`battery.py --oracle ./oracle_probe --port ./port_cli --out
results/encbatt-r2/shard<off> --tier full --seeds <n> --seed-offset <off>
--selectors e00,e01,e05,e09`, offsets 0..71 covering seeds 0..76.

## 2. TABLES

### 2a. Per-selector (11,935 cells each)

| sel | fails | pass% |
|-----|-------|-------|
| e00 | 2123  | 82.2% |
| e01 | 1896  | 84.1% |
| e05 | 1086  | 90.9% |
| e09 | 1093  | 90.8% |

### 2b. Pattern x selector fails (cells counted once per failing cell)

| pattern  | e00  | e01  | e05 | e09 | note |
|----------|------|------|-----|-----|------|
| alphabet | 468  | 390  | 312 | 319 | oCOMP/pRAW mostly |
| period   | 408  | 54   | 61  | 61  | e00: L0 never-COMP non-run; e01+: oCOMP/pRAW gaps |
| run      | 52   | 0    | 0   | 0   | ALL e00 n>=65536 (T5) |
| sparse   | 887  | 1141 | 402 | 402 | small-size STRUCT + COMPvCOMP |
| textlike | 308  | 311  | 311 | 311 | oCOMP/pRAW (T1) |
| random   | 0    | 0    | 0   | 0   | both RAW always, even 262144 |

Failing sizes: min 24, max 262144, 66 distinct sizes. Sizes <24: zero fails.

### 2c. Per-seed x selector fail counts (155 cells/seed/sel)

```
s00 e00=27 e01=24 e05=18 e09=18   s26 e00=28 e01=27 e05=12 e09=12
s01 e00=30 e01=25 e05=15 e09=15   s27 e00=28 e01=22 e05=13 e09=13
s02 e00=28 e01=26 e05=15 e09=15   s28 e00=26 e01=23 e05=15 e09=15
s03 e00=25 e01=25 e05=10 e09=10   s29 e00=25 e01=23 e05=14 e09=14
s04 e00=29 e01=23 e05=13 e09=14   s30 e00=27 e01=23 e05=14 e09=15
s05 e00=27 e01=23 e05=13 e09=13   s31 e00=25 e01=25 e05=15 e09=15
s06 e00=26 e01=25 e05=12 e09=12   s32 e00=29 e01=24 e05=16 e09=16
s07 e00=25 e01=22 e05=11 e09=11   s33 e00=30 e01=25 e05=15 e09=14
s08 e00=26 e01=23 e05=13 e09=13   s34 e00=29 e01=24 e05=13 e09=13
s09 e00=30 e01=25 e05=17 e09=18   s35 e00=29 e01=24 e05=12 e09=12
s10 e00=27 e01=21 e05=16 e09=16   s36 e00=25 e01=25 e05=12 e09=12
s11 e00=26 e01=23 e05=13 e09=13   s37 e00=23 e01=27 e05=17 e09=17
s12 e00=28 e01=25 e05=15 e09=15   s38 e00=31 e01=24 e05=13 e09=13
s13 e00=31 e01=25 e05=13 e09=13   s39 e00=27 e01=25 e05=12 e09=12
s14 e00=29 e01=24 e05=15 e09=15   s40 e00=26 e01=24 e05=12 e09=12
s15 e00=32 e01=26 e05=16 e09=16   s41 e00=26 e01=25 e05=14 e09=14
s16 e00=30 e01=27 e05=17 e09=18   s42 e00=29 e01=23 e05=12 e09=12
s17 e00=25 e01=25 e05=15 e09=16   s43 e00=26 e01=25 e05=16 e09=16
s18 e00=27 e01=23 e05=13 e09=13   s44 e00=31 e01=25 e05=14 e09=15
s19 e00=25 e01=27 e05=15 e09=15   s45 e00=27 e01=25 e05=13 e09=13
s20 e00=29 e01=25 e05=15 e09=14   s46 e00=30 e01=28 e05=18 e09=18
s21 e00=30 e01=26 e05=16 e09=15   s47 e00=23 e01=20 e05=11 e09=12
s22 e00=31 e01=26 e05=17 e09=17   s48 e00=24 e01=25 e05=18 e09=18
s23 e00=24 e01=23 e05=11 e09=11   s49 e00=29 e01=25 e05=13 e09=13
s24 e00=30 e01=24 e05=14 e09=14   s50 e00=26 e01=23 e05=14 e09=14
s25 e00=26 e01=25 e05=14 e09=14   s51 e00=25 e01=27 e05=14 e09=14
s52 e00=30 e01=25 e05=15 e09=15   s65 e00=25 e01=25 e05=15 e09=15
s53 e00=25 e01=23 e05=12 e09=12   s66 e00=26 e01=25 e05=14 e09=14
s54 e00=26 e01=23 e05=19 e09=19   s67 e00=26 e01=27 e05=15 e09=16
s55 e00=26 e01=22 e05=12 e09=13   s68 e00=26 e01=20 e05=12 e09=12
s56 e00=32 e01=21 e05=13 e09=13   s69 e00=33 e01=32 e05=16 e09=16
s57 e00=32 e01=23 e05=12 e09=12   s70 e00=27 e01=27 e05=15 e09=15
s58 e00=28 e01=28 e05=16 e09=16   s71 e00=24 e01=22 e05=9  e09=9
s59 e00=27 e01=23 e05=15 e09=15   s72 e00=28 e01=26 e05=12 e09=12
s60 e00=25 e01=24 e05=13 e09=13   s73 e00=32 e01=28 e05=17 e09=18
s61 e00=28 e01=27 e05=14 e09=13   s74 e00=27 e01=26 e05=16 e09=16
s62 e00=30 e01=24 e05=14 e09=15   s75 e00=31 e01=25 e05=14 e09=14
s63 e00=28 e01=25 e05=18 e09=18   s76 e00=28 e01=27 e05=11 e09=11
s64 e00=26 e01=26 e05=13 e09=13
```

All 77 seeds hit; e05/e09 agree within 1/seed nearly everywhere.

### 2d. Divergence-class histogram (1200 systematic every-5th sample)

| size class | oCOMP/pRAW | oRAW/pCOMP | same-tag COMPvCOMP |
|------------|------------|------------|--------------------|
| n<65       | 223        | 27         | 196                |
| n<5K       | 457        | 0          | 23                 |
| n<66K      | 204        | 0          | 0                  |
| n>=66K     | 70         | 0          | 0                  |
| TOTAL      | 954 (79.5%)| 27 (2.2%)  | 219 (18.2%)        |

400-sample subclass (small-size-heavy file order): STRUCT 328; MODES-only
tok 6; rest HDR+MODES+COUNTS+BODY (COMPvCOMP tokenization divergence).

## 3. MISMATCH TRIAGE (top 5)

### T1. oCOMP/pRAW — port RAW fallback (79.5%, ARCHITECTURAL, S5.9.a)

- Eg: textlike n=10000 e05: oracle COMP 1948B vs port RAW 10006B;
  n=100000 e09: 17673B vs 100006B; period fails at e01+ all oCOMP/pRAW.
- Cause: port `want_comp` covers narrow shapes only (runs, p-periodic,
  rep-chains u19..u35); everything else -> u1 RAW by design (S5.9.a
  non-parity). General COMP blocked (scheduler/R-100/R-002/HDRBIT).
- Spec: S5.9.a blesses; fix needs S5.3/S5.4/S5.8 general machinery.
- Port locus: `lzmesh_encode` seam comment + `lzmesh_u4_want_comp`.

### T2. oRAW/pCOMP small-size band (2.2%, SPEC-GAP R-100 + narrow speculation, S5.3)

- Eg s00-n29-sparse e01 (nonzero 0x72 @pos20): oracle RAW 35B, port COMP
  26B (`01 1d…0f00 0f00…modes 0x40 counts (2,1,3,0)`).
- Position sweep (n=29 e01, single 0x72 @pos): oracle RAW iff pos in
  14..23; COMP (24-30B) elsewhere; port COMP everywhere. Size sweep
  (1-nonzero @1): e01+ oracle RAW->COMP at 24 (both sides agree on
  boundary); e00 oracle RAW->COMP at 43, port RAW always (L0 runs-only).
- Port `comp_keep` says KEEP (D=29>fo=15 TIER-1; outpos=25<=29 TIER-2;
  Q1/C6 ok; litc=3 Q18 ok) — gates implemented exactly, oracle disagrees.
  NOT a gate-form refutation: gates take speculative-parse inputs and
  oracle's speculation is unobservable when it takes RAW. This is R-100
  ("fo model generally open") + port narrow-shape speculation.
- Next: R3 CR bisection of RAW band (pos/len/value limbs).

### T3. COMPvCOMP tokenization divergence (~17%, ARCHITECTURAL, S5.7/S5.8)

- Eg n=29 e01 pos13: oracle COMP fo=17 counts (3,1,2,2, dist=2) vs port
  fo=16 counts (2,2,3,0, dist=0). Pos24: oracle (2,2,6,0) vs port
  (2,1,3,0). Port signature (2,2,3,0)/(2,1,3,0) recurs across sample.
- Cause: port shape-emitter parse != oracle general finder/chooser
  (oracle finds matches, dist>0; port rep-chain shapes emit dist=0).
  R-002 finder-skip open on oracle side too.
- Port locus: u19..u35 layout fns. Fix = general finder (S5.8), post-R-002.

### T4. MODES-only tok REPEAT-vs-RAW (PORT-BUG, S5.5) — fixable now

- Eg s17-n24-sparse e01: 24B in, both COMP 25B, ONE byte differs (byte 14:
  oracle 0x48 vs port 0x40) = tok mode REPEAT vs RAW @tok_count=1
  (len_count=1 REPEAT on both sides — port inconsistent across streams).
- Root cause PROVEN: `lzmesh_u23_layout` (SHAPE-R12B, line ~3299)
  hardcodes `modes_pack(RAW, mlen, RAW, RAW)` — never folds tok all-equal.
  (`mode_trivial` itself is spec-correct; u21/u27/u29/u30 fold correctly.)
  Probe (`probe_want`) confirms u23 fires on this input, want_comp=1.
- Audit owed: u19 hard-RAW justified by "k>=2 tokens differ" assertion
  (line ~2641) — needs a counterexample hunt; u12/u18/u33/u35 hard-REPEAT
  (fine iff tc==1 always — verify against shape defs).
- Fix: port u21-style tok_eq fold into u23; expect MODES-only class -> 0.

### T5. e00 large-run RAW (52 cells, DOCUMENTED LIMIT, S5.4/S6)

- ALL run fails: e00, n in {65536,65537,100000,262144}: oracle multi-block
  COMP (79B/157B) vs port RAW (n+6).
- Cause: port u16 L0 multi path covers n<=65535 only ("above stays RAW",
  want_comp comment). u9/u10 run shapes pass everywhere else (run 4096
  e00/e05 byte-identical; run 21/22 both identical incl TIER-2 boundary).
- Fix: extend u16 scheduling past 65535 (S5.4 caps + S6 multi-block).

## 4. NOTES

- random 0 fails: both sides RAW at ALL sizes (262144 included) — port
  RAW fallback is byte-exact vs oracle RAW; TIER-2 veto yields RAW and
  RAW total>n is legal (n22 precedent), so no tension with S5.3.
- e05 ~= e09 everywhere (counts within ~1%): lazy levels share divergence;
  L1-vs-L5/L9 split visible only in sparse (e01 1141 vs e05/e09 ~402:
  oracle L1 RAW-band wider than lazy levels').
- No NONDET (6198 cells x re-encode both sides): oracle deterministic on
  all battery inputs incl RAW-band edges.
- Battery DEC_P cross-check (oracle decodes port COMP) passed on all
  6198 diff cells: port COMP bytes are oracle-parseable (S4 conformance
  of port emit holds even where S5 parity fails).

## 5. ARTIFACTS

- `tmp/portrepo/results/encbatt-r2/shard{0,8,16,24,32,40,48,56,64,71}/`
  (summary.json + findings.jsonl + vectors/); shard logs `shard<off>.log`.
- Tooling (this dir): `triage_r2.py` (merge), `classify_r2.py` (footer/
  body locus), `dir_r2.py` (STRUCT direction sampler), `tab_r2.py`
  (pattern/seed tables), `probe_want.c` + `probe_want` + `s17.bin`
  (u23-fire proof).
- Shard cells/fails: s0-7 4960/625, s8-15 4960/658, s16-23 4960/661,
  s24-31 4960/630, s32-39 4960/640, s40-47 4960/635, s48-55 4960/639,
  s56-63 4960/655, s64-70 4340/572, s71-76 3720/483. Sum 47740/6198.

## 6. NEXT LEGS (order)

- L1: T4 fix (u23 tok_eq fold + u19-assertion audit + u12/u18/u33/u35
  hard-REPEAT verify) + resmoke; re-bar MODES-only -> 0.
- L2: T2 CR bisection (RAW-band pos/len/value/level limbs) -> R-100 input.
- L3: shape-coverage map: which (pattern,size,period) cells fire which
  emitter (u12/u15/u18/u33/u35 periodic gaps incl 97B-oracle cases).
- L4: T5 u16 L0 multi-block past 65535.
- L5: G8 fullrun 59752-cell campaign (ENCODE-BATTERY-PLAN) after L1.
- L6: G3+G4 vendor (tests/fuzzenc + Makefile fuzz-enc + ASan/UBSan re-run).
- L7: G6 twobuild re-run. L8: G7 port-enc-on-sim. L9: G5 pinned vectors.
- Re-bar: STRUCT oCOMP/pRAW tracks general-COMP progress (S5.9.a),
  NOT 0-gated; gate 0 only MODES-only + agreed-shape cells.
