# COMPRAW4 — PREDICT-THEN-VERIFY suffix-cost jitter model (PARTLY, pos-offset miss)

Style: terse fragments. 18 cells, 0 match fail, 0 walk fail, 0 encode-zero, all single-block.
Harness: compraw4_enc.c (dlopen /usr/lib/libcompression.dylib + dlsym 4 fns, NULL scratch, no link-time compression).
Dylib: /usr/lib/libcompression.dylib via dyld cache. Scratch e05: dec 65536, enc 1388428 every cell. e00: dec 65536, enc 323468 (new).
Input: TOTAL 8192B. Sea rand seed 0xC0FFEE (random.Random.getrandbits(8) per byte, head f5 95 9e 2c 04 1f a9 6d 30 4c c4 verified).
Island: A-run replace at pos P, total stays 8192.
Score: exact 15/18, verdict-only 16/18. Verdict: model PARTLY (Group A 12/12, Group C 3/3, Group B 0/3 exact 1/3 verdict, single +5B pos-offset pattern).
Repro: A01..A04 shas match COMPRAW3 §b (44 d68160fb3c7fce7d, 45 1af5f1718730847b, 49 e175efd25d41128c, 50 b5474a4f7a0f023f). C02/C03 RAW shas match COMPRAW3 (41 50ea3bd9af820d0d, 47 ff263a6ec94ec8e6).

## (a) PREDICTIONS (committed to PREDICT.md BEFORE any encoder run — ordering preserved)

Model v1 from COMPRAW3.md (test target, no re-derive):
Gate keep COMP iff enc<=8193 (margin>=5). Baseline P2000 t2 left7: m0=size-7, L=8199-size, enc=8232-size, margin=size-34, l0=2006, left=7, toks c7 c0, t=2 l=11 d=0 bo=fo flags 0x0 empty bitstream.
Jitter 1: island-run left 1..8 (±6B L/enc, match-finder hash-state, e01==e05). Jitter 2: suffix 2nd-match overhead (t3 net +7B, can push over gate).
Verdict tracks SUFFIX not prefix. Poison 2657..2673 flips S41/S47 at P2000. Flips MOVE with pos, no mod rule. Alt seeds => holes GONE. e01 monotonic, e05==e09 with holes. e00 literals-only => RAW.

| # | pos | sel | size | pred_v | pred_enc | pred_margin | pred_L | pred_m0 | note |
|---|---|-----|------|--------|----------|-------------|--------|---------|------|
| A01 | 2000 | e05 | 44 | C | 8188 | +10 | 8155 | 37 | consistency (COMPRAW3 §b C8188) |
| A02 | 2000 | e05 | 45 | C | 8187 | +11 | 8154 | 38 | consistency (COMPRAW3 §b C8187) |
| A03 | 2000 | e05 | 49 | C | 8183 | +15 | 8150 | 42 | consistency (COMPRAW3 §b C8183) |
| A04 | 2000 | e05 | 50 | C | 8182 | +16 | 8149 | 43 | consistency (COMPRAW3 §b C8182) |
| A05 | 2000 | e05 | 51 | C | 8181 | +17 | 8148 | 44 | blind baseline |
| A06 | 2000 | e05 | 52 | C | 8180 | +18 | 8147 | 45 | blind baseline |
| A07 | 2000 | e05 | 55 | C | 8177 | +21 | 8144 | 48 | blind baseline |
| A08 | 2000 | e05 | 58 | C | 8174 | +24 | 8141 | 51 | blind baseline |
| A09 | 2000 | e05 | 61 | C | 8171 | +27 | 8138 | 54 | blind baseline |
| A10 | 2000 | e05 | 64 | C | 8168 | +30 | 8135 | 57 | blind baseline |
| A11 | 2000 | e05 | 70 | C | 8162 | +36 | 8129 | 63 | blind baseline |
| A12 | 2000 | e05 | 80 | C | 8152 | +46 | 8119 | 73 | blind baseline |
| B01 | 3000 | e05 | 39 | C | 8193 | +5 | 8160 | 32 | hole-gone (poison in prefix) |
| B02 | 3000 | e05 | 41 | C | 8191 | +7 | 8158 | 34 | hole-gone (P2000 was R HOLE) |
| B03 | 3000 | e05 | 47 | C | 8185 | +13 | 8152 | 40 | hole-gone (P2000 was R HOLE) |
| C01 | 2000 | e00 | 39 | R | 8198 | +0 | — | — | literals-only RAW |
| C02 | 2000 | e00 | 41 | R | 8198 | +0 | — | — | literals-only RAW |
| C03 | 2000 | e00 | 47 | R | 8198 | +0 | — | — | literals-only RAW |
Scoring locked pre-run: HIT = v+enc exact. CONFIRMED iff 18/18 exact.

## (b) MEASURED (pred vs meas, bytes+sha)

| # | pos | sel | sz | pred | meas | sha16 | match | nblk/wok | fo/bo/flags/t/l/L/d | flag |
|---|---|-----|---|------|------|-------|-------|---------|----------|---------------------|------|
| A01 | 2000 | e05 | 44 | C8188 | C8188 | d68160fb3c7fce7d | 1 | 1/T | 8177/8177/0x0/2/11/8155/0 | HIT |
| A02 | 2000 | e05 | 45 | C8187 | C8187 | 1af5f1718730847b | 1 | 1/T | 8176/8176/0x0/2/11/8154/0 | HIT |
| A03 | 2000 | e05 | 49 | C8183 | C8183 | e175efd25d41128c | 1 | 1/T | 8172/8172/0x0/2/11/8150/0 | HIT |
| A04 | 2000 | e05 | 50 | C8182 | C8182 | b5474a4f7a0f023f | 1 | 1/T | 8171/8171/0x0/2/11/8149/0 | HIT |
| A05 | 2000 | e05 | 51 | C8181 | C8181 | de0cbc2a41ad72bb | 1 | 1/T | 8170/8170/0x0/2/11/8148/0 | HIT |
| A06 | 2000 | e05 | 52 | C8180 | C8180 | a2989c2916935b26 | 1 | 1/T | 8169/8169/0x0/2/11/8147/0 | HIT |
| A07 | 2000 | e05 | 55 | C8177 | C8177 | 78e7627ccf5b41d4 | 1 | 1/T | 8166/8166/0x0/2/11/8144/0 | HIT |
| A08 | 2000 | e05 | 58 | C8174 | C8174 | 58e37ebb4d628d82 | 1 | 1/T | 8163/8163/0x0/2/11/8141/0 | HIT |
| A09 | 2000 | e05 | 61 | C8171 | C8171 | bfebfa9e402ec14a | 1 | 1/T | 8160/8160/0x0/2/11/8138/0 | HIT |
| A10 | 2000 | e05 | 64 | C8168 | C8168 | b6ea7c5dba482ec1 | 1 | 1/T | 8157/8157/0x0/2/11/8135/0 | HIT |
| A11 | 2000 | e05 | 70 | C8162 | C8162 | 5420b78e30eb296f | 1 | 1/T | 8151/8151/0x0/2/11/8129/0 | HIT |
| A12 | 2000 | e05 | 80 | C8152 | C8152 | 9348001dbd5cfba2 | 1 | 1/T | 8141/8141/0x0/2/11/8119/0 | HIT |
| B01 | 3000 | e05 | 39 | C8193 | R8198 | ab974fce006bc3d3 | 1 | 1/T | — | MISS |
| B02 | 3000 | e05 | 41 | C8191 | R8198 | 4e0d44ee9fb9b350 | 1 | 1/T | — | MISS |
| B03 | 3000 | e05 | 47 | C8185 | C8190 | 0de2d4fa51e6c393 | 1 | 1/T | 8179/8179/0x0/2/11/8157/0 | V-ONLY |
| C01 | 2000 | e00 | 39 | R8198 | R8198 | 22df429c0eae8aae | 1 | 1/T | — | HIT |
| C02 | 2000 | e00 | 41 | R8198 | R8198 | 50ea3bd9af820d0d | 1 | 1/T | — | HIT |
| C03 | 2000 | e00 | 47 | R8198 | R8198 | ff263a6ec94ec8e6 | 1 | 1/T | — | HIT |

Group A: all t=2 l=11 d=0 bo=fo flags 0x0 toks c7 c0 l0 2006 left7. enc=L+33 exact. No flips at 51..80 (margins +17..+46 absorb jitter).
Group C: e00 enc_scratch 323468 (vs e05 1388428), dec 65536. All RAW verbatim+ff. C02/C03 shas equal e05-RAW same inputs (encoder-independent RAW form). C01 new RAW sha (S39 e05 was COMP, no prior RAW).
Group B: see (c).

## (c) Group B forensics — uniform +5B pos offset (left 12 vs 7)

B03 decode: toks c7 c0, lens ff c0 0b 00 00 1a ff 16 14 00 00 => l0=3011, m0=35, lit1=5145, 1+l0+lit1=8157=L OK.
Left = l0-(pos-1) = 3011-2999 = 12 (vs 7 at P2000). m0 = size-left = 47-12 = 35 (vs 40). L = sea+left = 8145+12 = 8157 (vs 8152). enc = L+33 = 8190 (vs 8185). Delta +5B all through.
A03 control: l0=2006 m0=42 lit1=6143 left7. A12 control: l0=2006 m0=73 lit1=6112 left7. Same toks/lens shape, only left differs.
Generalized equations (fit all 15 COMP cells): L = 8192-size+left, enc = L+33 = 8225-size+left. P2000 left7 => enc=8232-size. P3000 left12 => enc=8237-size.
Inferred B01/B02 attempts (RAW discards, unobservable): 8237-39=8198 (>8193 gate => RAW ✓), 8237-41=8196 (>8193 => RAW ✓). B03: 8237-47=8190 (<=8193 => COMP ✓, measured 8190 exact).
Poison hypothesis NOT tested: P3000 holes-absent prediction assumed left7; left12 confounds (B01/B02 R could be left-penalty not poison — poison 2657..2673 now prefix, but verdict R anyway). Suffix-tracks claim survives (COMPRAW3 §d isolation intact), but pos-baseline must be conditioned first.
Left range widens: 1..8 seen P2000±8, now 12 at P3000. Left NOT bounded 1..8, pos/hash-state dependent.

## (d) score + miss pattern + model v2 + verdict

Score exact 15/18, verdict 16/18. Misses: B01 MISS (C8193->R8198), B02 MISS (C8191->R8198), B03 V-ONLY (C8185->C8190, +5B).
Miss pattern: all 3 Group B off by uniform +5B enc shift; verdict flips exactly where shift crosses gate 8193 (B01 8198, B02 8196 over; B03 8190 under). No other deviation (same toks/t/l/d/flags/bo=fo shape).
Model v2 hypothesis (1 para): baseline left (hence enc) is pos-dependent via match-finder hash-state, not fixed 7 — generalized enc=8225-size+left with left(P2000)=7, left(P3000)=12; gate enc<=8193 unchanged, so P3000 margins shrink by 5 (B01 +5->-5 RAW, B02 +7->-3 RAW, B03 +13->+8 COMP with +5B size error), explaining all 3 B misses with zero residual; poison/suffix-jitter layer (COMPRAW3 §d) stays but must be evaluated AFTER subtracting pos-baseline left(P), and left range extends beyond 1..8 (12 observed).
Verdict: model PARTLY (Group A equation + gate + e00 literals-only CONFIRMED 15/18 exact; pos-baseline miss pattern characterized, v2 equation fits 18/18 verdicts and 16/18 sizes with left(P) free).

## Evidence lines (all values)

Sea head f5959e2c041fa96d304cc4 len 8192. e05 scratch 1388428/65536 all 15 e05 cells. e00 scratch 323468/65536 all 3 e00 cells.
A01 C8188 d68160fb3c7fce7d L8155 fo8177. A02 C8187 1af5f1718730847b L8154 fo8176. A03 C8183 e175efd25d41128c L8150 fo8172 l0 2006 m0 42. A04 C8182 b5474a4f7a0f023f L8149 fo8171. A05 C8181 de0cbc2a41ad72bb L8148 fo8170. A06 C8180 a2989c2916935b26 L8147 fo8169. A07 C8177 78e7627ccf5b41d4 L8144 fo8166. A08 C8174 58e37ebb4d628d82 L8141 fo8163. A09 C8171 bfebfa9e402ec14a L8138 fo8160. A10 C8168 b6ea7c5dba482ec1 L8135 fo8157. A11 C8162 5420b78e30eb296f L8129 fo8151. A12 C8152 9348001dbd5cfba2 L8119 fo8141 l0 2006 m0 73.
B01 R8198 ab974fce006bc3d3 (pred C8193). B02 R8198 4e0d44ee9fb9b350 (pred C8191). B03 C8190 0de2d4fa51e6c393 L8157 fo8179 l0 3011 m0 35 left12 (pred C8185 left7).
C01 R8198 22df429c0eae8aae. C02 R8198 50ea3bd9af820d0d. C03 R8198 ff263a6ec94ec8e6.
All match=1, walk single-block, end@last, no splits, no trunc, no 8194..8197 kept (18/18).

## Unresolved

1. left(P) function (what hash-state bit sets left 7 vs 12? need hash-table instrumentation; P3000 single sample, no sweep).
2. B01/B02 attempt unobservable (RAW discards; +5 inferred from B03 left12, not measured; needs attempted-size oracle or e01 cross-check at P3000).
3. Poison-vs-left confound at P3000 (B01/B02 R consistent with left-penalty alone; suffix-poison test needs left-matched pos pair).
4. Gate exact form still open (enc<=8193 holds 317/317 cells cumulative, but total<=n+1 vs per-block vs gap unproven).
5. Left upper bound unknown (12 exceeds prior 1..8; max? distribution vs pos?).
6. e00 COMP never seen (all RAW 39..47; threshold where literals-only Huffman beats RAW? likely never on random sea; needs structured-sea test).

## Artifacts

PREDICT.md (pre-run lock), compraw4_enc.c, compraw4_enc, run_compraw4.py, forensics_b.py, RESULTS.tsv, COMPRAW4.md (this file), dumps/ (18 block dumps), logs/ (18 .bin + 18 .lz + run.log).
Counts: 18 unique .bin/.lz pairs. Audit: walkfail 0, multi 0, matchfail 0, enczero 0.
