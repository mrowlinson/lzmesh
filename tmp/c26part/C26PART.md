# C26PART — encoder/decoder boundary cliffs (clean-room black-box)
Style: terse fragments. Depth max. Numbers first.
Target: host Apple codec, macOS 27.0 26A428, via dlopen("libcompression.dylib") (shared cache; no on-disk dylib).
Harness: c26.c (this dir) — CLI enc/dec/scratch, dst prefilled 0xCC canary, full dst dumped every call.
Logs: logs/ALL_RAW.log (grids A-E), logs/SUPP_RAW.log (S1-S5, rerun fixed; run1 void, see bug note), logs/S6_RAW.log, logs/S7_RAW.log. Per-call .bin under logs/.
Scratch: E05 1388428/65536, E01 1372044/65536, E00 323468/65536, E09 8728460/65536 (enc/dec).

## Inputs (12, inputs/*.bin, deterministic)
i00 empty 0B; i01 1B "A"; i02 2B "AB"; i03 run21 'A'; i04 run22 'A'; i05 run100; i06 run1000; i07 A4096; i08 AB4096; i09 xorshift4096 (seed 12345678); i10 text5000 (repeated sentence); i11 mix100k (text50k + xorshift50k deadbeef).

## FIT (exact-fit F = ret at dst=n+64)
| input | F_E05 | sha16 | F_E01 | sha16 | E05==E01 bytes |
|---|---|---|---|---|---|
| i00 | 1 | a8100ae6aa1940d0 | 1 | a8100ae6aa1940d0 | Y |
| i01 | 7 | 12350ded0afb8066 | 7 | 12350ded0afb8066 | Y |
| i02 | 8 | d87b82e004a4325c | 8 | d87b82e004a4325c | Y |
| i03 | 27 | 080664af4562d2c2 | 27 | 080664af4562d2c2 | Y |
| i04 | 23 | 2e7b4d29283bd8dd | 23 | 2e7b4d29283bd8dd | Y |
| i05 | 23 | 6f123198315fb3fe | 23 | 6f123198315fb3fe | Y |
| i06 | 27 | afe58766242f723c | 27 | afe58766242f723c | Y |
| i07 | 27 | 5375b320a6efb8a9 | 27 | 5375b320a6efb8a9 | Y |
| i08 | 29 | 3bbe053135d48068 | 29 | 3bbe053135d48068 | Y |
| i09 | 4102 | 35b9b0c1a12a7a0b | 4102 | 35b9b0c1a12a7a0b | Y |
| i10 | 116 | 9bf24d400779c25d | 107 | 756103e231f5f9c4 | N (E01 wins by 9) |
| i11 | 50139 | 31c3bcc943c17b48 | 50135 | e6074842a3b7396e | N (E01 wins by 4) |
E01<F E05 determinism: 3/3 identical ret+sha per cell (S7). Inversion real, not noise.

## (a) Grid A — E05 enc cliff, dst in {0, F-1, F, F+1, F+8}; cells ret/dirty
| input | F | 0 | F-1 | F | F+1 | F+8 |
|---|---|---|---|---|---|---|
| i00 | 1 | 0/0 | 0/0 (=0) | 1/1 | 1/1 | 1/1 |
| i01 | 7 | 0/0 | 0/6 | 7/7 | 7/7 | 7/10 OVERSHOOT |
| i02 | 8 | 0/0 | 0/7 | 8/8 | 8/9 OVERSHOOT+1 | 8/12 OVERSHOOT+4 |
| i03 | 27 | 0/0 | 0/26 | 27/27 | 27/27 | 27/27 |
| i04 | 23 | 0/0 | 0/22 | 23/23 | 23/23 | 23/23 |
| i05 | 23 | 0/0 | 0/22 | 23/23 | 23/23 | 23/23 |
| i06 | 27 | 0/0 | 0/26 | 27/27 | 27/27 | 27/27 |
| i07 | 27 | 0/0 | 0/26 | 27/27 | 27/27 | 27/27 |
| i08 | 29 | 0/0 | 0/28 | 29/29 | 29/29 | 29/29 |
| i09 | 4102 | 0/0 | 0/4090 | 4102/4091 | 4102/4091 | 4102/4095 |
| i10 | 116 | 0/0 | 0/115 | 116/116 | 116/116 | 116/116 |
| i11 | 50139 | 0/0 | 0/49919 | 50139/49920 | 50139/49920 | 50139/49924 |
Cliff edge: EXACTLY F, all 12. dst<F -> ret 0; dst>=F -> ret F. Single-byte cliff, no partial ret.
Naive verdict: ret MATCHES naive (0 below / F at+above) 60/60 cells.
Staging vs naive: F-1 cells write F-1 TRUE-prefix bytes w/ ret 0 (S5 prefix-match 24/24 incl grid B) — naive "writes nothing on fail" REFUTED. F-1 content == output[0:F-1] exactly.
dirty<F on i09/i11: payload bytes equal to 0xCC (11 of 4102; 219 of 50139), not missing writes. ret exact regardless.
i11 F+8 dirty 49924 vs F 49920: +4 non-canary in 8 tail bytes — same tiny overshoot class as i01/i02 (see below), content TBD (bytes 50139..50146 of A_i11_d50147.bin).

## (b) Grid B — E01 same sweep; cells ret/dirty
Identical shape, all 12: 0/0, 0/(F-1), F/F, F/F, F/F except same overshoot cells:
i01 F+8 7/10 tail 0a0041; i02 F+1 8/9 tail 00, F+8 8/12 tail 00414240 — byte-identical to E05.
Same cliff? YES. Edge exactly F both selectors, 120/120 ret cells agree E05 vs E01 given per-selector F. Only F values differ (i10/i11).
Naive verdict: same as (a). MATCH ret 60/60; staging REFUTES no-write-on-fail 12/12 F-1 cells.

## Overshoot past ret (enc writes beyond ret when room allows)
- i01: +3 bytes 0a0041 (dst 15 and dstcap 65 both; beyond_dirty 3/58; rest canary). 6 runs identical (S1 t0-t2 x E05/E01) + 2 FIT files. Deterministic.
- i02: +4 bytes 00414240 (dst 16, dstcap 66; beyond_dirty 4/58). 6 runs identical + 2 FIT. F+1 (dst 9): +1 byte 00.
- i00/i03..i08/i10: zero beyond-ret writes (dirty==ret at F+1/F+8). i09/i11: +4 dirty in +8 tail (i09 F+8 4095 vs 4091; i11 F+8 49924 vs 49920) — consistent w/ fixed small overshoot, content unverified byte-wise (CC coincidences in payload, needs dedicated run w/ distinct canary — OPEN, minor).
- Hypothesis (INFERRED, weak): wide stores at stream end (header u32/u16 + tag byte assembly) not masked to ret. No evidence of input-dependent content: i01 tail 0a0041 vs i02 tail 00414240 differ by input length, stable across selectors/trials.
- Caller impact: bytes [ret, ret+4) in caller dst are clobbered on small outputs. Real, measured, deterministic.

## (c) Truncated decode, dst == N (consumed-size)
Grid C (single compressed block streams, E05): T in {1..4,8,12,16,(32),(F/2),(F-1)}:
- ALL 27 cells: ret 0, dirty 0, dst PRISTINE. T=0 controls: ret N match True 3/3.
- Naive "truncated -> 0": MATCH on ret 27/27. Stronger: zero bytes staged (compressed blocks all-or-nothing).
S2 (i11 multi-block N=100000, blks: COMP ds66268 len16396 bo16376 fo16386 / RAW ds32768 / RAW ds964 / ff):
| T | kept | ret | dirty | correct-prefix run |
|---|---|---|---|---|
| 1 (drop ff only) | 50138 | 100000 | 99781 | 100000 FULL |
| 2 | 50137 | 0 | 99780 | 99999 |
| 960 (10B into blk2) | 49179 | 0 | 98825 | 99041 |
| 970 (exact blks0+1) | 49169 | 0 | 98820 | 99036 = 66268+32768 |
| 33733 (10B into blk1) | 16406 | 0 | 66195 | 66273 = 66268+5 |
| 33743 (exact blk0 end) | 16396 | 0 | 0 PRISTINE | 0 |
S3 (i09 single raw N=4096): T=1 -> ret 4096 run 4096 FULL; T=2/3/7/100 -> ret 0, run 4095/4094/4090/3997 (= kept-5, all payload staged); T=4101 (kept 1B) -> ret 0 pristine.
S6 bisection: kept 16397..16401 -> run 66268 const (raw header 5B, no payload); kept 16402+ -> +1 run/byte. kept 49170..49174 -> 99036 const; 49175+ -> +1/byte. Raw payload streams byte-per-byte; header 5B exact.
Mechanism (INFERRED, strong — fits all 40+ cells):
- Missing-ff-only (T=1) + dst==N -> SUCCESS ret N (S4.8.a: written==capacity). 2/2 streams (multi + raw). Naive "truncated -> 0" REFUTED for T=1-at-exact-dst.
- T>=2 -> ret 0 always, but dst holds EXACT correct prefix: completed blocks fully + raw payload byte-exact (run == available payload). Compressed blocks never partially stage (scratch buffering); raw blocks memcpy through.
- kept==blk0-end pristine vs kept==blks0+1-end staged: C7 strict (fo+10 < remaining) rejects blk0 when 0 bytes follow it (16396<16396 false) BEFORE replay -> pristine; with >=1 byte following, blk0 replays then next-block read fails -> staged. Bisection edge at kept=16396/16397 confirms single-byte mechanism edge.
Naive verdicts: T=1 ret-N REFUTES naive-0 (2 cells, both kinds); T>=2 ret-0 MATCHES naive (all cells); "consumed bytes" (staged prefix) == decodable prefix exactly, 12/12 measured runs.

## (d) Empty round-trip
enc srclen0: dst0 -> 0/0; dst1/2/8 -> 1/1 hex ff (+canary intact beyond). ALL 4 selectors identical (16 cells). Naive MATCH.
dec srclen0: ret 0 dirty 0 all dst {0,1,2,64}. dec src=ff(1B): ret 0 dirty 0 all dst. Naive (empty out -> 0) MATCH 8/8. No canary disturbance anywhere: decoder never writes for empty output.

## (e) Single-byte round-trip
enc 1B "A": F=7 both sels, stream 000100000041ff (raw ds1 + ff). dst6 -> 0/6 prefix 000100000041; dst7 -> 7/7; dst8 -> 7/7; dst15 -> 7/10 tail 0a0041. Same both sels (E grid 10 cells + S1 6 runs).
"Token bytes": none — 1B input takes raw-block path, no token substream exists. Full 7 bytes above.
dec 7B stream: dst0 -> 0/0; dst1/6/7/8 -> 1/1 hex 41 (+canary intact). Oversized dst fine (ret 1). Naive MATCH 5/5.
S4 (dst=N+8, full streams i06/i10/i09): ret N 3/3, tail8 all canary — decoder NEVER overshoots (vs encoder +3/+4). Asymmetry measured.

## Verdict matrix vs naive expectation (per-cell counts)
| probe | naive | result |
|---|---|---|
| enc ret cliff | 0 below F, F at/above | MATCH 120/120 (A+B, incl dst0) |
| enc writes nothing on ret-0 | dirty 0 | REFUTED: F-1 stages F-1 true bytes 24/24 |
| enc writes nothing past ret | tail canary | REFUTED small outputs: i01 +3 (0a0041), i02 +4 (00414240), deterministic 8/8 runs |
| E01 same cliff as E05 | same edge | MATCH: edge exactly F both; F differs i10/i11 only |
| trunc dec ret | 0 | MATCH except T=1-at-dst==N -> ret N (2 cells REFUTE) |
| trunc dec dst untouched | dirty 0 | MATCH comp-only (27/27 grid C); REFUTED raw/multi (exact prefixes staged, 12/12 runs verified byte-exact) |
| empty enc | 1B ff iff dst>=1 | MATCH 16/16 all sels |
| empty dec | 0, no writes | MATCH 8/8 |
| 1B round-trip | 7B / ret1 | MATCH; + enc overshoot tail noted |
| dec overshoot | none | MATCH: tail canary 4/4 (E dst7/8 + S4 x3) |

## Unresolved / open
1. Overshoot content on large outputs (i09/i11 +4 dirty in +8 tail): bytes not isolated from CC coincidences. Needs rerun w/ distinct canary (e.g. 0xA5) + full tail dump. Minor.
2. Overshoot trigger rule: fires i01/i02 (raw ds<=2?), silent i03 (raw ds21) — boundary between ds2 and ds21 unmapped. Small sweep (ds 3..21 raw-forced inputs? threshold: n<=21 stored) would bracket. Minor.
3. T=1-at-dst==N success on single-COMPRESSED-block stream untested (grid C has no T=1-success case: i06/i08/i10 T=1 -> ret0 pristine!). NOTE asymmetry: T=1 (drop ff) on single-comp-block FAILS (C7: no byte after footer) but on multi/raw SUCCEEDS. Confirmed by mechanism; cell-level recheck done (C lines 149/159/169 ret0). Not open — recorded.
4. dst0 enc with srclen0: ret 0 (measured). NULL-pointer rules: NOT probed (crash-risk; out of scope for c26part).
5. E01<E05 mechanism (why level 1 beats 5 on text/mix): structural, out of scope. Numbers + determinism recorded.
6. supp run1 (SUPP_RAW.run1.log) VOID: srcp/srcpath bug, all S2/S3/S4 cells decoded inputs/i02_2B.bin. Rerun in SUPP_RAW.log valid. Bug class: stale loop var into helper; run_all.py verified clean (srcpath param, grep-checked).

## Files (this dir; no commits)
c26.c, c26 (built), run_all.py, supp.py (fixed), s6.py, inputs/*.bin (12), logs/ALL_RAW.log, logs/SUPP_RAW.log, logs/SUPP_RAW.run1.log (VOID), logs/S6_RAW.log, logs/S7_RAW.log, logs/*.bin (per-call dst dumps), CHECKPOINT-0..4.md, C26PART.md (this file).
Wall: LZMESH reads = KICKOFF full; 03 full; 02 L1-1001; 10 L133-298; 8 CONSISTENCY heads x20 lines. No LZMESH-doc search. No sibling mechanics. No writes outside tmp/c26part.
