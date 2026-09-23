# Writer E6fc4 draft — GapF4L9 evidence (GF4L9E)
# FIRST_CR=CR-1278 LAST_CR=CR-1285 CLAUSES=8
# Tail base: CR-1277 (offset 5151/limit 60 verified). Append-only below.

### GapF4L9 evidence (GF4L9E)
CR-1278 [design 50 probes 5 waves checkpoint] gapf4l9 trap protocol.
- 50 probes, 5 waves x10, flushed per-wave; pred-before-meas each wave (PREDICTIONS.md + W2..W5 logs per GAPF4L9.md).
- builder single-block zeros-sea n=far+32; far Q0..6@0 Q0..7@p=far; near Q1..L@p+1-near; p-1 0x59; tail 0x58+4z@p+8; Q distinct non-zero; constraint L<near_d (W1 d5-overlap flaw, fixed W2+ near_d in {6,7,8,10}).
- parse own: walk (00/01/FF) + footer + byte_region RAW/REPEAT (HUFFMAN=>INVALID) + dist-sym/suffix-lanes (LSB-first i%8, S3.3.f loads) + token-replay + recent-MTF; intended exact-len NEW TAKE(far,7) vs SKIP(near,L).
- MOK every cell declen==inlen AND memcmp==0 own dlopen (/usr/lib/libcompression.dylib NULL scratch); walk ok + sum==n + term final; lldb x5=0xe09 at compression_encode_buffer.
- sb map S3.11: d5/d8 sb0, d10 sb1, d1048576 sb17 (CORRECTED from 16; v=1048583 f20, step d=1048569), d3000000 sb18.
- totals: MOK 50/50 walk 50/50 parse 50/50 Huffman 0/50 INVALID 0/50 single-COMP 50/50; scored-clean 43 (W1 3 + W2-5 40; W1 7 d5-overlap unscored superseded).
- Part A verdict: design recorded; no clause.
CR-1279 [L9 rule H0-exact L>=5 + short-blocked L<=4] U6-L9 values.
- L9 thresh4: len_next>=5 follows H0 unpenalized; len_next<=4 short (blocked TAKE, never SKIP).
- H0: SKIP iff 4*(L-7)>(sb_n-sb_f)+4 strict>; ties STAY; SKIP at margins 1-2, STAY at <=0.
- H0-exact 18 cells: SKIP len5/6 05,06,11,12,15,16,17,21,22,23,24,29,35,46,47 (margins incl m1-2: 21,22,23,24); STAY 31 (len6 tie), 32 (len5 tie), 33 (len5 m-1).
- short-blocked 14 cells: len4 TAKE m1-m6 10,18,25,26,34,37,41,42,43,45,49 (11 cells, never SKIP); len3 TAKE 28,39,44 (m1-2 on 39,44; 27 surfaces len3 d10 L9).
- adequate-length consistency: 19,38,48 SKIP (finder ok, penalty not miss).
- port rule (tested envelope cur-len7 far<=40M near{8,10} L3..8): L>=5 SKIP iff 4Dlen>Dsb+4; L<=4 TAKE.
- Part A verdict: L9 short-cost rule CLOSED envelope; clause-ready.
CR-1280 [L5-vs-L9 split exact deltas] no inversion.
- TRUE D-16 pair: 35 SKIP L9 / 36 TAKE E05 (far sb16 d1000000); TRUE B34 split, no inversion.
- D-15: 29 SKIP L9 len5 margin3 sb0-near exact; D-17: 11 SKIP L9 vs 13 TAKE E05; D-18: 12,16 SKIP L9 vs 14 TAKE E05; D-9: 21,22 SKIP L9 vs 30 TAKE E05 len6.
- E05 clean controls 7/7 TAKE (13,14,20,30,36,40,50); W1 E05 07,08 corrupt-d5 invalid-control unscored.
- L5 thresh6 P>=10 holds (blocks len5/6 where L9 skips); L9 thresh4 unpenalized L>=5.
- Part A verdict: level-split CONFIRMED exact deltas; no inversion.
CR-1281 [B34/B35 lottery] inversion resolved.
- B34-exact 11 SKIP replicates; B35-exact 12 SKIP (NOT TAKE) -> B35 lottery; R-split DEAD; TRUE pair 35/36 confirms split direction.
- sb0-special DEAD: 11 (sb0) SKIP == 05 (sb1) SKIP.
- finder ok: 3M 3/3 (12,16,19); 40M hit 48 SKIP; 43/44 TAKEs penalty not miss; abs-variant 45==41 sb-only (1 pair, weak).
- Part A verdict: B35-TAKE lottery; split stands.
CR-1282 [P-upper narrowing] P4>=6 P3>=2.
- P4>=6: len4 TAKE m1-m6 kills k<=5 (P4=k dies iff TAKE at m>k); P3>=2: len3 TAKE m1-m2.
- uniform-P hypothesis (shared L5 P>=10) consistent, needs m>=10/far>=500M infeasible.
- reinterpret: L9-29 P3-kill moot under thresh4 (len5 unpenalized); P2-form dead for len4 (34 m3 TAKE); L9-05 P3-kill void post-sb-correction (margin4).
- open: P4 upper m7+ (>=80M/cell); P3 upper m3 (80M not run); len<=2 untested; reversed-short needs builder surgery.
- Part A verdict: narrowed bounds recorded; uppers OPEN.
CR-1283 [U6-CLOSED both levels + cost-formula uniqueness] R-003 close-ready.
- U6-CLOSED-L9 envelope: thresh4 + H0-strict> + short-blocked (CR-1279); L5 leg thresh6 P>=10 (CR-1077 + 7 E05 controls CR-1280).
- both levels CLOSED (tested envelope; H4/H5/H6/H7 L9-adequate inherited GAPF4-A Ln7 36/36, not re-run).
- cost-formula uniqueness: H0 4Dlen>Dsb+4 strict> sole survivor (kill-map CR-1284).
- R-003 4-cell gate satisfied+exceeded: 50 cells, B34+B35+exact-deltas fit single L9 rule + lottery.
- Part A verdict: U6 CLOSED both levels envelope; R-003 close-ready.
CR-1284 [ruled-out gapf4l9] kill-map.
- R-P10-L9: 11,12,15,16,17 SKIP where P10 STAY (+05,06 W1). Dead.
- R-split/inversion: 12 SKIP + TRUE 35/36. Dead. R-sb0special: 11 vs 05. Dead.
- R-skip-all-L9: 31,32,33 STAY. Dead. R-H3-L9 (>=): 31,32,37 ties STAY. Dead.
- R-P0-uniform (H0 all lens): 13 cells len4 m1-m6 + len3 m1-m2 TAKE. Dead.
- R-thresh6-P2: 21,22 len6-m1/2 SKIP (upper) + 34 len4-m3 TAKE (lower). Dead both directions.
- R-thresh5 (len5 short): 23,24 len5-m1/2 SKIP. Dead. R-P4 in {0..5}: m6 TAKE kills k<=5. P4>=6.
- R-abs-distance: 45==41 weak-hold sb-only. R-finder-miss-40M: 48 SKIP. Dead. B35-lottery confirmed.
- Part A verdict: exclusions recorded; no clause.
CR-1285 [port-harness MUSTs gapf4l9] enforceable limbs.
- port MUST PM-GF1 L9 lazy: L>=5 SKIP iff 4*(L-7)>(sb_n-sb_f)+4 strict> (ties STAY); L<=4 TAKE short-blocked; envelope cur-len7 far<=40M near{8,10} L3..8.
- port MUST PM-GF2 L5/L9 split: L5 thresh6 P>=10 vs L9 thresh4; MUST NOT unify penalties.
- port MUST PM-GF3 sb(1048576)=17 (S3.11 v=1048583 f20, step d=1048569); MUST recompute Dsb far>=1048569.
- port MUST PM-GF4 B35 lottery: MUST NOT hardcode B35-TAKE; finder lottery documented.
- port MUST PM-GF5 P-upper bounds as regression (P4>=6 m1-6 TAKE; P3>=2 m1-2 TAKE); MUST NOT invent exact P4/P3.
- harness MUST gate R-003 close on GF4L9E (B34+B35+4-exceeded) + assert MOK 50/50 + pred-before-meas logs per wave.
- Part A verdict: enforceable limbs above.
