# FRESHFRAC2 — gap-close probe (FRESHFRAC U1–U7 opens)

Style: terse fragments. Host macOS 27 Darwin 27.0.0 arm64. Selector E05 unless noted.
Harness: ff2enc.c (enc/dec/scratch/walk + optional dlopen dylib arg) → ff2enc.
Parser: ff2parse.py (walk/footer/byteregion/token/dist-sym/lanes, from 02 S2/S3 window).
Replay: ff2replay.py (RAW/REPEAT+suffix); ff2huff.py + ff2full.py (all modes + OVER clamp).
Decoder validation: 25/25 EXACT (text/a4/run/mix/rand32 × E00/01/05/09 + bigtext/rand200k/a8/period/sparse × 4 sels).
Every verdict below byte-verified (replay == input). Logs: u1/..u7/ (*_raw.log + grids).
Scratch E00/01/05/09 enc: 323468/1372044/1388428/8728460; dec 65536 all four.

## U1 — d>64 fresh-3..8 (E05). CLOSED. Filter, not minlen.
Layout: P(L distinct 0xA0+i) + CC*(d-L) + P + DD*16/200. 3-token replay typical.
Grid (d × L), token t1 (new) or LIT-shape:
- d65: L3-8 MATCH tok 21/22/23/24/25/26. dsym 18 (sb3).
- d128: L3-8 MATCH tok 21..26. dsym 27 (sb4).
- d256: L3-8 MATCH tok 21..26. dsym 2f (sb5).
- d1024: L3-8 MATCH tok 21..26. dsym 3f (sb7).
- d4096: L3 LITERAL (t0=c7/r0, t1=c7/r0 tail-as-lits, distc=0); L4-8 MATCH tok 22..26. dsym 4f (sb9).
Controls (tail-last-byte flip): all 30 LITERAL. Log u1/u1b_raw.log.
Boundary (L3): MATCH d<=4095 (4093/4094/4095), LITERAL d>=4096 (4096/4097/4100/5000/8192/16384/65535). 4 P-variants agree.
L4: MATCH d<=65535 (4096/5000/8192/16384/65535), LITERAL d>=65536 (65536/70000/1M).
L5: MATCH d<=1048575 (262144/524288/1048575), LITERAL d>=1048576 (1048576/1048577/2M).
L6/L8 @2M: MATCH. L2: LITERAL at d8/9/100/4096 (fresh-2 never).
FILTER (fresh, E05): L3: d<=4095. L4: d<=65535. L5: d<=1048575. L>=6: unbounded (to 2M tested). L2: never.
Bounds exact (4095|4096, 65535|65536, 1048575|1048576), content-independent. Matches T4 values [4096,65536,1048576] (CONSISTENCY_A heads).
Economics layer: d1-L3 LITERAL despite passing filter (3 cheap-lits tie match: must strictly pay). U1c/d logs.

## U2 — lazy threshold L-sweep d={1,8,64}. CLOSED (deferral map + cliffs).
Layout P=300: Mp (len L, dist d) @P; Mp1 (len L+8, dist 128/200) @P+1; flush ladder (recent known, M_p fresh); differential planted-vs-nocomp (5 pairs, byte-verified).
- d1: LAZY L4..60 (margin>=0! defers at EQUAL (d128-20 vs d1-20, m0=301 tok71/d1)). L3: Mp uneconomical (nocomp lit29; planted defers direct d128-11). L8 anomaly: finder takes d127-7 over d1-8 (new larger-d/older preference), then TAKES (margin+9!). No upper cutoff to 60.
- d8: LAZY L<=5 (direct d128@301, ratios>=2.6); NOLAZY L>=6 (m=8; L6-8 via ladder2, unanimous TAKE). L* 5|6. L6..14 orig-gap structural (S_q shadow spans P).
- d64: LAZY L<=7 (m=8; m-floor (1,8]@L7 (0,8]@L5); NOLAZY L>=8 incl margin to +48 (ratio 3.4!). L* 7|8.
- d64 margin sweep L20 m8..48: NOLAZY 9/9. d1 margin sweep L20 m1..8: LAZY 8/8.
- E09 spot (d1 L20/40/50): DEFERS same as E05 (D71/D7f; log u2/u2e09.log). E01: ladder breaks (fresh-min 6 > G-len 5, no-align, expected).
S5.8.3 (>39-take) REFUTED E05+E09 (d1 L40..60 defer). No smooth cost model fits d64-gap1-take@+48 (constraint for U5).
- Seed distributions (u2/u2dist.log): d1-L8 TAKE/d127×118 DEFER/d1×2; d8-L10 DEFER/d8×120; d64-L10 TAKE/d64×120 (all systematic, not chaos).
- CORR: d64-L44/45 first run measured len-43 (byte279 ladder-mod clobbered S_p for L>43; fixed: mod moved to byte299). Reran: NOLAZY 5/5 tok5=3f m300+44/+45 (appended u2/u2d_grid.log).

## U3 — rep1/2/3 minima. CLOSED.
Ladder sets slot s=200; probe [300,300+L)=X source [100,100+L). 3/3 pairs each.
- rep0: min 2. L8..2 all rep0 (tok 46/45/44/43/42/41/40 = r0 ls=L-2, lit1 gap). u3/u3b_raw.log.
- rep1: min 4. L8..4 rep1 (tok 0e/0d/0c/0b/0a). L3 NEW (21). L2 LIT (c0 lit19).
- rep2: min 4. L8..4 rep2 (tok 16/15/14/13/12). L3 NEW (21). L2 LIT.
- rep3: NEVER (L8..3 all NEW 26..21; L2 LIT). Finder probes 3 rep slots (0,1,2); slot3 write-only. Corroborated: new emitted for rep3-resident dist (U2 d8 trace t6=2d/n/d8 with 8 in rep3).
Log u3/u3_raw.log.

## U4 — suffix lane decode d=9..40 (L8). CLOSED, 32/32 formula-exact.
tok 26 (new ls6 lit0) d11..40; d9/d10 tok e6 (lit-escape, filler CC*1/2 too short for run: lit covers head+filler).
dsym/sb/suf: d9-16: 08..0f/sb1/s0; d17-24: 08..0f/sb1/s1; d25-32: 10..17/sb2/s0; d33-40: 10..17/sb2/s1.
Transitions 16|17 (suf), 24|25 (sb1|2), 32|33 (suf). dist re-resolves via lane suffix all 32. Log u4/u4_raw.log.

## U5 — gap2 + cost consts. CLOSED (floors + partial consts + hard constraint).
Layout: ladder rep0 + Mp (dc,L) @P + Mp2 (rep0,L2) @P+2 (plant [262..] / [182..]). Differential.
- gap2-rep0 floor: margin 0 (L2>=L FIRES; L2=L-1 TAKES). L10 (rep0=40): L2=9 TAKE, 10/11/12 GAP2 (tok87/r0). L20 (rep0=120): L2=19 TAKE, 20/21/22 GAP2. rep0-dist-independent (40 vs 120 same).
- gap1-rep0 floor: margin -1 (L2>=L-1 FIRES; L2<=L-2 TAKES). L10: L2=9..12 GAP1 (tok47/r0); L2=4/6/7/8 TAKE.
- Δfloor(gap2-gap1)=1 length-unit ⟺ Δpenalty 4 (4×-weighting CONSISTENT). cost(64)=11=bitlen+5 CONSISTENT for rep0-next cases (gap1: 4*9>40-11+4=33 ✓; gap2: 4*10>40-11+8=37 ✓; floors exact).
- CONSTRAINT: d64-gap1-fresh-take@+48 (U2) rules out smooth-cost extension (needs current-D-gating or finder-blindness; OPEN mechanism).
- gap2 sweep dc64 L20 L2=21..36: GAP2 8/8 (d40r, tok87). dc8 ladder blocked (G3-plant/S_p overlap, same as U2). Logs u5/.

## U6 — E00/E01 grid L3..8 × d1..8 vs E05. CLOSED. NOT same-as-E05.
Layout: [0,d+L) period-d + DD*200. 144 cells + E05 controls. Log u6/u6b_grid.log.
- E00: 48/48 LIT (tok c0: lit-escape + rep0-2 terminator; covers all). Literals-only confirmed.
- E01: fresh-min 6. L3-5 d2..8: LIT (tok c7-ish: Mp as lits + DD-run d1-match). L6-8: MATCH (toks d2:64/65/66 (lit1), d3:a4/a5/a6 (lit2), d4+:e4/e5/e6 (lit-esc)). d1 all L: REP (01/02/03/04/05/06 = r0 ls=L-2).
- E05: fresh-min 3. All MATCH (61/a1/e1-family; d2:62 lit1, d3:a2 lit2, d4+:e2.. lit-esc) except d1 REP (01..06, rep0-initial).
E00≠E05 (all-lit). E01≠E05 (min 6 vs 3; L3-5 lit).

## U7 — short match spanning block boundary. CLOSED. Never splits.
60KB text base, blk0 ds0≈32984; plant L-match (d100) straddling; iterate 6 rounds; L∈{3,5,8,20}. 24 rounds.
- Boundary ALWAYS rounds to match edges: MOVED-BEFORE (ds0==plant: match opens blk1, tok0=21/23/26/32 (new ls=L-2 lit0)) or MOVED-AFTER (ds0==plant+L: match closes blk0 (tok 61/63/66 (new lit1-2))). SPLIT 0/24.
- Same short (3/5/8) and long (20). Tokens atomic per block; budget-stop rounds to token end.
- blk0 ends with OVER-terminator (rep0-2 @ds0, clamped); blk1 tok0 @ds0. Caveat: plant ambiguous (text echoes d62/d39/d30 sometimes taken over d100 — cheaper-d preference here vs U2's larger-d preference: finder-order OPEN).
Log u7/u7_raw.log.

## Finder side-findings (for U5+/beyond, all byte-verified)
- new-for-rep3-dist (rep3 unprobed). Chain-head take post-deferral (d1@301, d8-9@301 over longer d128). Shadow preference larger-d/older (d48-8>d8-10 (98%+), d127-7>d1-8 (98%+), tie d48-3=d8-3→d48). Contradictory smaller-d case (d62/d39 over d100, U7). No static (length/dist/pos/order) rule fits all; stateful (insertion/collision?) suspected.

## Unresolved
- U2: finder head/tail/shadow selection mechanism (systematic but unmodeled). d8 M_p-lazy L6..14 structural gap (shadow spans P; L6-8 NOLAZY via ladder2 stands). d64-gap1-take@+48 mechanism.
- U5: exact d*/L*/margin* 2D staircase bounds (fuzzy: d* (48,64)@(L≥8), (?,?)@L7; margin floors only at sampled points). Fresh-next cost consts beyond rep0 cases.
- U6: E01 rep0-min below 3 (L2 untested, out of scope). E09 full grid (spot only).
- U7: terminator bytes at boundary (out-of-window, inferred OVER-shape from clamp behavior).
- Single-build validation (host only). R3.41 open.

## Files
ff2enc.c/ff2enc, ff2parse.py, ff2replay.py, ff2huff.py, ff2full.py, u1.py u1b-d.py, u2.py u2m/m2/m3.py, u3.py u3b.py, u4.py, u5.py u5b/c.py, u6.py u6b.py, u7.py; u1/..u7/ logs; CHECKPOINT*.md.
Caveats: u2b_raw.log 0B (truncated by import side-effect; data in u2b_grid.log). u*.py lack main-guards (import re-runs grids).
