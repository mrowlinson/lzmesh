# GAPF4L9 — F4-remainder: U6-short cost rule at L9 (E09)
Lane clean-room. Terse fragments. Own code only. No commits.

## Provenance
- Reads: LZMESH KICKOFF o1/l500; 03 o1/l2000 (full); 02 o1/l500 + o501/l501 (L1-1001 ONLY); 10 o133/l166 ONCE (never again). Sibling OURS GAPF4.md o1/l1000 (full). No search/grep/rg docs. No other reads.
- Writes tmp/gapf4l9/ ONLY. Pred-before-meas: PREDICTIONS.md (wave-1) + PREDICTIONS_W2.md etc BEFORE each wave's probes.
- Tools: own dlopen probe (/usr/lib/libcompression.dylib, NULL scratch), own gen/parse, lldb Apple TEXT only (TBD).

## Method (own, single-block zeros-sea)
- Builder: zeros sea n=far+32; far Q0..6 @0; Q0..7 @p=far; near Q1..L @p+1-near; p-1 0x59; tail 0x58+4z @p+8. Q distinct non-zero. Overlap constraint: plant must satisfy L<near_d (else plant overwrites Q@p — wave-1 flaw, fixed wave-2+).
- Parse own: walk (00/01/FF), footer (flags,u16 tok/len/lit/dis), byte_region RAW/REPEAT (HUFFMAN=>INVALID), dist syms + suffix lanes (LSB-first, i%8, index loads from full src per S3.3.f; empty region ok iff all sb==0), token replay + recent MTF. Intended = exact-len NEW: TAKE (far,7) vs SKIP (near,L).
- MOK every cell: declen==inlen AND memcmp==0 via own dlopen. Walk ok + sum==n + term final.
- sb via S3.11: d5 sb0, d8 sb0, d10 sb1, d1048576 sb16, d3000000 sb18.

## Wave-1 results (10 cells, 10/10 MOK, 10/10 walk, 10/10 parse, 3 clean-scored)
- BUILDER FLAW (d5 overlap): near_d=5 with L>=5 overwrites Q@p (plant s+L-1>=p). Cells L9-01,02,03,04,07,08,09 unscorable for cost (sequential plant-consume + near-take, no lazy contest). L9-10 (L4<5) clean. d10 cells (05,06) clean. Fix: assert L<near_d; near_d in {6,7,8,10} for L5/6 (sb0 via d8).
- Clean scored (3/3 H0 HIT): L9-05 SKIP (L9 len5 D-15, H0 SKIP HIT / P10 miss), L9-06 SKIP (L9 len5 D-17, H0 HIT / P10 miss), L9-10 TAKE (L9 len4 D-16 tie -12>-12 F, H0 HIT / P10 HIT). Genuine lazy contests (d10: Q intact, Q0 emitted as literal, near taken at p+1).
- Corrupted (unscored cost, MOK ok): 01 SKIP-seq, 02 SKIP-seq (NOT B35-TAKE, but different builder path — weak evidence), 03 NEITHER (intended len6 never formed), 04 NEITHER, 07 SKIP-seq (E05, invalid control), 08 SKIP-seq (E05, invalid control), 09 NEITHER (intended len7 never formed).
- Surfacing: len5 near taken sequentially at L9 (01,02,05,06) and E05 (07,08) — short-hash surfaces len5 both levels. Cost decision needs clean contest (wave-2).
- Huffman 0/10. Single COMP 10/10. enc 50-59B. L9-10 distances REPEAT (1 new dist).
- R-H0-L9: 3/3 clean. R-P10-L9: 1/3 clean. R-split/B35: untested-clean (wave-2 cells 11,12).

## Per-cell wave-1 (id meas predH0 enc mok verdict detail)
- L9-01 SKIP-seq H0-SKIP 52 mok1 (corrupt-d5; tidx1 d1048571 len5 plant-from-far, tidx2 d5 len5; unscored)
- L9-02 SKIP-seq H0-SKIP 50 mok1 (corrupt-d5; tidx1 d5 len5; unscored; B35-TAKE not replicated on this path)
- L9-03 NEITHER H0-SKIP 50 mok1 (corrupt-d5; intended (5,6) never formed; drop)
- L9-04 NEITHER H0-SKIP 50 mok1 (corrupt-d5; intended (5,6) never formed; drop)
- L9-05 SKIP H0-SKIP-HIT 56 mok1 (clean d10; tidx3 d10 len5; genuine contest, Q0 literal)
- L9-06 SKIP H0-SKIP-HIT 59 mok1 (clean d10; tidx2 d10 len5; genuine contest)
- L9-07 SKIP-seq (E05, corrupt-d5, invalid control; unscored)
- L9-08 SKIP-seq (E05, corrupt-d5, invalid control; unscored)
- L9-09 NEITHER H0-SKIP 50 mok1 (corrupt-d5; intended (5,7) never formed; drop)
- L9-10 TAKE H0-STAY-HIT 53 mok1 (clean; tidx1 d1048576 len7; tie strict> holds)

## Wave-2 results (10 cells, 10/10 MOK, 10/10 parse, 10/10 scored)
- L9-11 SKIP (B34-exact D-16 L9, H0 HIT, B34-SKIP replicates).
- L9-12 SKIP (B35-exact D-18 L9, H0 HIT, B35-TAKE NOT replicated -> B35 lottery. R-split DEAD. sb0-special DEAD (11 sb0 SKIP == 05 sb1 SKIP). 3M finder 3/3 (12,16,19), no systematic blindness.)
- L9-13 TAKE (E05 D-16, L5-blocks HIT, builder validated, B02 direction).
- L9-14 TAKE (E05 D-18, L5-blocks HIT, B05 direction).
- L9-15 SKIP (len6 D-16 L9, H0 HIT). L9-16 SKIP (len6 D-18 L9, H0 HIT, P10-tie SKIP kills P10-L9). L9-17 SKIP (len6 sb1 L9, H0 HIT).
- L9-18 TAKE (len4 D-18 L9, H0-SKIP MISS! -12>-14 T pred SKIP, meas TAKE). Only H0 miss. Bounds L9 penalty: len5-D18-SKIP (P<6) + len4-D18-TAKE (P>=2) + len5-D16-SKIP (P<4) => 2<=P<=3. L9-05 (margin3 SKIP) kills P3 => P_L9=2 (integer, same form).
- L9-19 SKIP (len7 D-18 L9 adequate HIT). L9-20 TAKE (E05 sb1, L5-blocks HIT).
- Level split CONFIRMED: L5 blocks len5 D-15/-16/-18 (P>=10); L9 skips same (P=2). E05 clean controls 3/3 TAKE.
- Scores: H0-L9 9/10 W2 (12/13 clean cumulative, miss L9-18 only). P2-L9 10/10 (7 W2 + 3 W1-clean). P10-L9 2/7. R-H0-L9 refined -> R-P2-L9 (thresh TBD W3).
- Per-cell: 11 SKIP 55 mok1 (tidx2 d8 len5). 12 SKIP 53 mok1 (tidx1 d8 len5). 13 TAKE 54 mok1 E05 (tidx2 d1048576 len7). 14 TAKE 56 mok1 E05 (tidx1 d3000000 len7, dis REPEAT). 15 SKIP 51 mok1 (tidx2 d8 len6). 16 SKIP 52 mok1 (tidx2 d8 len6). 17 SKIP 52 mok1 (tidx2 d10 len6). 18 TAKE 56 mok1 (tidx1 d3000000 len7, dis REPEAT). 19 SKIP 51 mok1 (tidx2 d8 len7). 20 TAKE 55 mok1 E05 (tidx3 d1048576 len7).

## CORRECTION sb(1048576)=17 (not 16)
- Verified in code (wave-3 log): v=1048583, f20, sb17. Step at d=1048569 (v=2^20). All far1048576 cells: Dsb one more negative than labeled (L9-05 D-16 not -15; L9-11/13/15 D-17; L9-10/26 len4 D-17 margin1). L9-05 P3-kill void (margin4); P3-kill moves to L9-29 (margin3 exact, sb0-near). B34-exactness: W2 11/13 are D-17; TRUE D-16 (far sb16 d1000000) in W4 35/36.

## Wave-3 results (10 cells, 10/10 MOK, 10/10 parse, 10/10 scored)
- L9-21 SKIP (len6 D-9 L9; P2-thresh6-STAY MISS; H0 HIT) => len6 NOT short at L9.
- L9-22 SKIP (len6 D-10; same) => len6 not short (2 cells).
- L9-23 SKIP (len5 D-13; P2-STAY MISS; H0 HIT) => len5 NOT short at L9.
- L9-24 SKIP (len5 D-14; same) => len5 not short (2 cells).
- L9-25 TAKE (len4 D-17; P2-STAY HIT; H0-SKIP miss) => len4 short, margin1 blocked.
- L9-26 TAKE (len4 D-17; same) => len4 short (2 cells; +L9-10/18 = 4 len4-TAKE).
- L9-28 TAKE (len3 D-18 both-STAY geometry HIT; extra tidx1 d6 len3 ignored).
- L9-29 SKIP (len5 D-15 margin3; P2-SKIP HIT; P3-tie-STAY killed) => P3 DEAD (sb0-near exact).
- L9-30 TAKE (E05 len6 D-9; L5-blocks HIT; L5 thresh6 holds at small delta).
- L9-27 surfaced (single len3 d10 L9; tidx1 d10 len3 found) => len3 surfaces at L9.
- Threshold: len4 short; len5/6 follow H0 (unpenalized, margins 1-2 SKIPPED). Standing: L9 thresh4 + P2 (len4-P upper + len5/6-STAY-exists + len3-short TBD W4).
- Per-cell: 21 SKIP 51 mok1 (tidx2 d8 len6). 22 SKIP 51 mok1. 23 SKIP 55 mok1 (tidx2 d8 len5). 24 SKIP 55 mok1. 25 TAKE 56 mok1 (tidx1 d1500000 len7, dis REPEAT). 26 TAKE 56 mok1 (tidx1 d1048576 len7). 28 TAKE 55 mok1 (tidx2 d3000000 len7). 29 SKIP 55 mok1 (tidx2 d8 len5). 30 TAKE 51 mok1 E05 (tidx2 d5000 len7). 27 surf 37 mok1 (tidx1 d10 len3).

## Wave-4 results (10 cells, 10/10 MOK, 10/10 parse, 10/10 scored)
- L9-31 TAKE (len6 tie D-8 HIT). L9-32 TAKE (len5 tie D-12 HIT). L9-33 TAKE (len5 margin-1 HIT). Skip-all DEAD (3/3). H3-L9 DEAD (ties STAY: 31,32 + 37 below). len5/6=H0 strict> CLOSED (SKIP margins 1-2 W3, STAY margins <=0 W4).
- L9-34 TAKE (len4 D-19 margin3, pred SKIP MISS!) => len4-P > 2 (P2-form dead for len4). Standing len4-P >= 3 (m1/m2/m3 all TAKE). W5 escalates m4/m5/m6.
- L9-35 SKIP (TRUE D-16 L9 HIT). L9-36 TAKE (TRUE D-16 E05 HIT). TRUE B34 level-split, no inversion.
- L9-37 TAKE (len4 tie D-16 HIT). L9-38 SKIP (adequate D-8 HIT). L9-40 TAKE (E05 tie HIT).
- L9-39 TAKE (len3 D-21 margin1 HIT, n=20M) => len3 short (P3 >= 1).
- Standing: L9 thresh4 (len>=5 H0; len<=4 short P34>=3). Reinterpret L9-29: P3-kill was uniform-model; now moot (len5 unpenalized).
- Per-cell: 31 TAKE 49 mok1 (tidx2 d3000 len7). 32 TAKE 52 mok1 (tidx2 d40000 len7). 33 TAKE 52 mok1. 34 TAKE 56 mok1 (tidx1 d5000000 len7, dis REPEAT). 35 SKIP 55 mok1 (tidx2 d8 len5). 36 TAKE 52 mok1 E05. 37 TAKE 55 mok1. 38 SKIP 49 mok1 (tidx2 d8 len7). 39 TAKE 55 mok1 (tidx2 d20000000 len7). 40 TAKE 49 mok1 E05.

## Wave-5 results (10 cells, 10/10 MOK, 10/10 parse, 10/10 scored)
- L9-41 TAKE (len4 m4) => P4>=4. L9-42 TAKE (len4 m5) => P4>=5. L9-43 TAKE (len4 m6) => P4>=6.
- L9-44 TAKE (len3 m2) => P3>=2. L9-45 TAKE (=41, abs-variant) => sb-only, no absolute-d effect.
- L9-46 SKIP (len5 D-20 H0 HIT). L9-47 SKIP (len6 D-20 H0 HIT). L9-48 SKIP (adequate 40M HIT; finder ok — 43/44 TAKEs are penalty not miss).
- L9-49 TAKE (len4 deep-STAY HIT). L9-50 TAKE (E05 len4 HIT).
- lldb: x5=0xe09 at libcompression`compression_encode_buffer (Apple TEXT, transcript logs/lldb_e09.txt).
- Per-cell: 41 TAKE 56 mok1 (tidx1 d9000000 len7). 42 TAKE 56 mok1. 43 TAKE 56 mok1. 44 TAKE 55 mok1 (tidx2 d40000000 len7). 45 TAKE 56 mok1. 46 SKIP 53 mok1 (tidx1 d8 len5). 47 SKIP 52 mok1. 48 SKIP 51 mok1. 49 TAKE 54 mok1. 50 TAKE 54 mok1 E05.

## Totals (50 probes)
- MOK 50/50. Walk 50/50. Parse 50/50 (post-fix). Huffman 0/50. INVALID 0/50. Single COMP 50/50.
- Scored-clean 43 (W1 3 + W2-5 40; W1 7 d5-overlap unscored, superseded).

## Kill-map L9 (rival -> killing cells)
- R-P10-L9 (L5 rule at L9): 11,12,15,16,17 SKIP where P10 STAY (7 w/ W1 05,06). Dead.
- R-split/inversion (B34 SKIP + B35 TAKE): 12 SKIP (B35-exact repl, lottery) + TRUE pair 35 SKIP/36 TAKE. Dead.
- R-sb0special: 11 (sb0) SKIP == 05 (sb1) SKIP. Dead.
- R-skip-all-L9: 31,32,33 STAY. Dead.
- R-H3-L9 (>=): 31,32,37 ties STAY. Dead.
- R-P0-uniform (H0 all lens): len4 m1-m6 TAKE (10,18,25,26,34,37,41,42,43,45,49) + len3 m1-m2 TAKE (39,44). Dead (13 cells).
- R-thresh6-P2: 21,22 len6-m1/2 SKIP (upper) + 34 len4-m3 TAKE (lower). Dead both directions.
- R-thresh5 (len5 short): 23,24 len5-m1/2 SKIP. Dead.
- R-P4 in {0..5}: m1-m6 all TAKE (each value killed by TAKE at m=value+1... precisely: P4=k dies iff TAKE at m>k; m6 TAKE kills k<=5). P4>=6.
- R-abs-distance: 45==41 (1 pair; sb-only consistent, weak).
- R-finder-miss-40M: 48 SKIP. Dead.
- B35-lottery: confirmed (12 SKIP + 3M 3/3 + 40M hit).

## Verdict: U6-CLOSED-L9 (envelope) + P-upper narrowed
- CLOSED: L9 thresh4 — len_next>=5 follows H0 (SKIP iff 4Dlen>Dsb+4, strict>; SKIP at margins 1-2, STAY at <=0, ties STAY); len_next<=4 short (blocked). Level-split vs L5 (thresh6 P>=10) confirmed at exact deltas (TRUE D-16 pair + D-15/D-17/D-18). B34/B35 inversion resolved as B35 lottery.
- Port rule (byte-exact, tested envelope: cur len7 far<=40M, near {8,10}, L in 3..8): L>=5: SKIP iff 4*(L-7)>(sb_n-sb_f)+4. L<=4: TAKE (never SKIP; tested m<=6 L4, m<=2 L3).
- NARROWED: P4>=6 (m1-m6 TAKE; uniform-P hypothesis P=shared-L5-P>=10 consistent, needs m>=10/far>=500M, infeasible). P3>=2 (m1-m2 TAKE).

## Unresolved list
- P4 upper (>=6; m7+ needs >=80M/cell; uniform-P hypothesis open).
- P3 upper (>=2; m3 needs 80M, not run).
- len<=2 surfacing/cost (untested; len3 surfaces per L9-27).
- Reversed-short direction (cur-cheap-short vs next-expensive; builder surgery needed).
- H4/H5/H6/H7 at L9-adequate inherited from GAPF4-A (L9 Ln7 36/36), not re-run here.
- W1 d5-overlap cells unscored (builder flaw, superseded).

## Files (tmp/gapf4l9/ only, no commits)
- PREDICTIONS.md (W1) + PREDICTIONS_W2..W5.md (pred-before-meas each wave). GAPF4L9.md (this).
- gapf4l9_probe.c + gapf4l9_probe (own dlopen). gapf4l9_gen.py (trap + single builders). gapf4l9_parse.py (walk/footer/tokens/suffix-lanes/replay). gapf4l9_run_wave1.sh.
- logs/wave1.log + wave1_reparse.log + wave2..5.log + lldb_e09.txt. cells/ (50 .bin/.lz/.dec; W1 .probe/.parse).
