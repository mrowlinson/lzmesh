# COMPRAW4 PREDICTIONS — committed BEFORE any encoder run
Timestamp: 2026-09-16 (pred-first, no measurements yet)
Style: terse fragments.

## Model v1 extracted from COMPRAW3.md (no re-derive, test this)
Input: TOTAL 8192B. Sea = random.Random(0xC0FFEE).getrandbits(8) per byte.
Head f5 95 9e 2c 04 1f a9 6d 30 4c c4. Island: A-run at pos P, total stays 8192.
Harness: dlopen /usr/lib/libcompression.dylib, dlsym 4 fns, NULL scratch.
Verdict: R=RAW enc 8198 (n+6). C=COMP enc 8178..8193 observed.
Gate: keep COMP iff enc<=8193 (margin>=5). No 8194..8197 kept in 299 cells.
Baseline P2000 t2 left7 (from COMPRAW3 §a/§b):
  m0 = size-7
  L = 8199-size
  enc = 8232-size
  margin = 8198-enc = size-34
  l0 = 2006, left = l0-(pos-1) = 7
  toks fixed c7 c0, t=2, l=11, d=0, bo=fo, flags 0x0, empty bitstream.
Threshold 38|39 shared e01/e05 (cost gate). First C at 39 (jump 0->5).
Holes 41/47 e05-only (parser failure, e01 keeps same input byte-identical cost).
Jitter source 1: island-run left 1..8 (±6B L/enc, match-finder hash-state, e01==e05).
Jitter source 2: suffix 2nd-match overhead (t3+l16+d1+5B bitstream, net +7B seen S47 P1994, can push over gate).
Suffix-dependent: verdict tracks SUFFIX not prefix. Poison 2657..2673 (16B, 600+ after island at P2000) flips S41/S47. No 8-mer/4-mer repeats, no runs — hash-state trigger unresolved.
Pos-dependent: flips MOVE with pos, not size-rule. R at all mod8/mod16. No alignment rule.
Sea-dependent: alt seeds => holes GONE, all C left7, e05==e01 byte-identical.
Level: e01 monotonic (single flip 38|39). e05==e09 (identical shas, holes). e00 = no match finding (docs/02 S5.7c: literals only) => predicts RAW for small islands on random sea.
e05 lazy can take WORSE tokenization than e01 fast path (3 SPLIT cells observed).

## 18 predictions (verdict + enc size, blind)
### Group A: P2000 e05, sizes 44,45,49,50,51,52,55,58,61,64,70,80 (12 cells)
Rule: baseline enc=8232-size, all COMP (margin 10..46, comfortably under gate; jitter max ~+13B cannot push 51+ over 8193 except stacked worst-case — model predicts NO flip).
| # | pos | sel | size | pred_v | pred_enc | pred_margin | pred_L | pred_m0 | note |
|---|---|-----|------|--------|----------|-------------|--------|---------|------|
| A01 | 2000 | e05 | 44 | C | 8188 | +10 | 8155 | 37 | COMPRAW3 §b already C8188 — consistency check |
| A02 | 2000 | e05 | 45 | C | 8187 | +11 | 8154 | 38 | COMPRAW3 §b already C8187 — consistency check |
| A03 | 2000 | e05 | 49 | C | 8183 | +15 | 8150 | 42 | COMPRAW3 §b already C8183 — consistency check |
| A04 | 2000 | e05 | 50 | C | 8182 | +16 | 8149 | 43 | COMPRAW3 §b already C8182 — consistency check |
| A05 | 2000 | e05 | 51 | C | 8181 | +17 | 8148 | 44 | true blind, baseline |
| A06 | 2000 | e05 | 52 | C | 8180 | +18 | 8147 | 45 | true blind, baseline |
| A07 | 2000 | e05 | 55 | C | 8177 | +21 | 8144 | 48 | true blind, baseline |
| A08 | 2000 | e05 | 58 | C | 8174 | +24 | 8141 | 51 | true blind, baseline |
| A09 | 2000 | e05 | 61 | C | 8171 | +27 | 8138 | 54 | true blind, baseline |
| A10 | 2000 | e05 | 64 | C | 8168 | +30 | 8135 | 57 | true blind, baseline |
| A11 | 2000 | e05 | 70 | C | 8162 | +36 | 8129 | 63 | true blind, baseline |
| A12 | 2000 | e05 | 80 | C | 8152 | +46 | 8119 | 73 | true blind, baseline |
All Group A: t=2, l=11, d=0, bo=fo, flags 0x0, toks c7 c0, l0 2006, left 7.

### Group B: P3000 e05, sizes 39,41,47 (3 cells)
Rule: poison 2657..2673 now in PREFIX (before island 3000..), verdict tracks SUFFIX => holes GONE. Baseline enc=8232-size, left7, all COMP.
| # | pos | sel | size | pred_v | pred_enc | pred_margin | pred_L | pred_m0 | note |
|---|---|-----|------|--------|----------|-------------|--------|---------|------|
| B01 | 3000 | e05 | 39 | C | 8193 | +5 | 8160 | 32 | hole-gone test, P2000 was C8193 |
| B02 | 3000 | e05 | 41 | C | 8191 | +7 | 8158 | 34 | hole-gone test, P2000 was R (HOLE) |
| B03 | 3000 | e05 | 47 | C | 8185 | +13 | 8152 | 40 | hole-gone test, P2000 was R (HOLE) |
All Group B: t=2, l=11, d=0, bo=fo, flags 0x0. l0 predicted 3006 (left7: 3006-(3000-1)=7). If left differs, enc shifts ±6B but verdict stays C (margin 5..13 absorbs ±6 except B01 margin+5 edge — B01 flip to R on left1..3 would be jitter miss, recorded).

### Group C: P2000 e00, sizes 39,41,47 (3 cells)
Rule: e00 level 0 = NO match finding, literals only (docs/02 S5.7c). Random sea incompressible, island run unfound => COMP attempt cannot beat 8193 => RAW fallback. All RAW 8198.
| # | pos | sel | size | pred_v | pred_enc | note |
|---|---|-----|------|--------|----------|------|
| C01 | 2000 | e00 | 39 | R | 8198 | literals-only, no island match |
| C02 | 2000 | e00 | 41 | R | 8198 | literals-only, no island match |
| C03 | 2000 | e00 | 47 | R | 8198 | literals-only, no island match |

## Scoring rule (locked pre-run)
Hit = pred_v==meas_v AND pred_enc==meas_enc (exact bytes). Verdict-only hit tracked separately.
Score x/18 exact, y/18 verdict-only.
Model CONFIRMED iff 18/18 exact. PARTLY iff verdicts mostly hold with bounded enc jitter (±6B left or +7B suffix pattern). REFUTED iff systematic misses (wrong verdicts or equation breaks).
