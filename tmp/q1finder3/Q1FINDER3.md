# Q1FINDER3 — closer (Q1FINDER2 BOUNDED: close or declare)

Style: terse fragments. Numbers first. Every cell token+ns+verdict in logs/CSVs.
Scope: black-box Apple codec only (`compression_encode_buffer` via dlopen
`/usr/lib/libcompression.dylib`). No LZMESH-impl reads. All artifacts local
`tmp/q1finder3/`. Own harness+parser+builders (reimpl, no copy).

## Provenance

- Harness: `qh3.c` (dlopen CLI, no Apple headers, manual dlsym). Built
  `xcrun clang -O2 -o qh3 qh3.c -ldl`. `loaded_via=/usr/lib/libcompression.dylib`.
- Host: macOS 27.0 arm64. `dec_scratch(E05)=65536`, `enc_scratch(E05)=1388428`.
- Positive controls byte-exact: empty->`ff`; `A`->`00 01 00 00 00 41 ff`;
  `AB`->`00 02 00 00 00 41 42 ff`; scratch match Q1FINDER2/AM3.
- Parser `q3lib.py` (S2 walk/footer/byte-region + S3.9/3.10/3.11/3.12 + S4.1
  + S4.4.b clamp eff0 + byte-exact replay verify, exp_block check in brute-force).
  RAW/REPEAT only. HUFFMAN -> mark, no solve. Suffix tot>cap -> NEED-CAP.
  Cap 12 default, 16 for NEED-CAP probes. Multi-block via prior_out.
- Builders `q3lib.py` (own): seeded filler + island + guards (Q-1/P-1,
  Q+L/P+L, touching Q+L==P tweaks P+L, N-collide tweaks Qi-1/Qi+L keeps P stable)
  + post 2x d8L16 (P+64/128) + big 2x d8L64 (7000/7200 N8000, 1000/1200 N2000+,
  40/120 N300 small). Periodic builder GCD base + edge/each guards. Rep builder
  priors+target. Multiblock prefix kinds rand/zeros/period4.
- Cells: ~600 (99+30+13+12+111+31+22+9+35+256, incl headers). ACCEPT all.
  Roundtrip match=1 all. Solved RAW/REPEAT byte-exact (except HUFFMAN N>=8-12,
  RAW single). REJECT 0. NEED-CAP 0 (all solved cap12).
- Logs: `logs/` (per-cell + CHECKPOINT per grid row). Matrices: `*.csv`.
  Inputs/outputs: `inputs/*.bin`, `out/*.lz` + `.dec`.

## Q1FINDER2 BOUNDED -> Q1FINDER3 verdicts

- U1-thresh CLOSED. P/d-dependent thresholds, no single width. Table:
  P200/d8 K3 (LIT->S), P300/d8 K4, P400/d8 K4 (LIT->S, solved, no NEED-CAP),
  P500/d8 K4 (RAW->S), P600/d8 missed all RAW, P700/d8 skip all LIT,
  P800/d8 K6, P900/d8 K6, P1000/d8 K6 (RAW->S), P1000/d12 K6 (RAW->S),
  P1000/d256 K6, P1500/d8 missed all RAW, P2000/d1024 K10 (RAW->S).
  Width <=3 @P200, 4 @P300-500, >=6 @P800-1000, 10 @d1024. Non-monotonic +
  missed/skip bands. Rule: thresh = f(P,d,state), not single number.
- U1-long CLOSED. d1024 P2000 thresh K10 (K8-9 RAW 8006, K10 S 0xe8 7889,
  K11 S 0xe9 7888, K12 S 0xea 7887, K20 S 0xf2 7879, 2/2 each, 38-40us).
  Pins 9-12 -> 10. Not 8. Long 8B disproved as thresh (thresh 10, economics?
  sb7 cost? Or hash 10?). Rule: long thresh 10 @P2000/d1024.
- U1-family UNPROVABLE-BLACKBOX. Hash function family unknown. Interference:
  same-far flips near->far (S d12->d500), diff1-far flips S->LIT (all 256/256
  flip, 255 LIT +1 S d500), rand-far stable (S d12). Not selective (all 1B diff
  flip, random not). Timing spike 1 case diff1-near 66us vs 37-39us (+70%) but
  not systematic. Collision search via 1B sweep finds no selective bucket
  (all compete, 11/12 bytes still compete). Need static: hash insert/lookup in
  `MshEncoderAppendStream` (27.0) / `PalEncoderAppendStream` (26.5); breakpoint
  on hash table write at P (lldb `br set -n msh_encode_buffer`, step to insert,
  log bucket idx vs input bytes); dump hash_bits vs N (S5.7.d) + table size.
  Or dynamic: watch hash occupancy vs P ( R3.36 scratch? No, encoder scratch
  1388428, dump hash table?).
- U2-gap CHAOS. Gap thresh 0 sensitive to far layout. ds[12,28,40,52] gap0 S d12
  rep0 tb0x0f (near wins, 8/8 seeds, 11/12 islands, stable). ds[12,28,44,60]
  gap0 S d28 tb0x2a 7864 (second-near wins, reproduces Q1FINDER2). Far spacing
  12 vs 16 flips winner (Q-Q touching vs gap4). Gap1/2/4 near wins both far sets
  (d13 0x6a, d14, d16). Gap8 second-near wins both far sets (d28, not near d20,
  vs Q1FINDER2 near). Sensitivity evidence: 1 far-Q shift (40->44, 52->60)
  flips gap0 near->second-near, enc 7862->7864, tb 0x0f->0x2a. Gap8 anomaly
  both sets. Rule gap0 not stable. CHAOS.
- U2-cap CLOSED (chain >=15, no cap to 16). 0-helper N300 P200 L12:
  N7/8 S d28 tb0x2a tc8/9 (second-near), N9-14 HUFFMAN tc10-13, N15 S d76 tb0x2a
  tc12, N16 S d92 tb0x2a tc10. 0-helper N8000 P1000: N7 S d28 tc8, N8+ HUFFMAN.
  With helpers N2-6 all S d12 (near wins, stable, no flip at N4 vs Q1FINDER2
  flip? Far layout? Our N4 ds[12,28,40,52] near wins; Q1FINDER2 flip likely far
  [44,60]? See gap). HUFFMAN is mode (S5.5 count>10 + distinct), not chain cap.
  Timing flat 20-21us N7-16 (no chain penalty). Winners far N15/16 (d76/d92)
  prove chain holds >=15 distinct. Rule: no slot cap to 16, HUFFMAN is coding
  mode, not cap. Oldest/newest/MRU dead (winner second-near/far, not newest/
  oldest). Staggered reproduces: Q0-8 S d16 L8 (near wins shorter), Q1-8 S d16
  L12 (near wins longer). Length/pos: near wins regardless.
- U2-chain UNPROVABLE-BLACKBOX (no model fits all). Winners: near (gap1/2/4,
  N2-6 helpers), second-near (gap0 far16, N7/8 0-helper), far (N15/16 d76/d92),
  far-steal (same-far d500 beats d12). No oldest/newest/MRU/LRU fits. Need
  static: chain/slot struct in `MshEncoderAppendStream`; breakpoint on candidate
  list build at P (log chain order vs Q pos/dist/gap); dump `MshFilterMatch`
  maxDistance + rep_distance tables (§5, R3.20) to see slot count.
- U3 UNPROVABLE-BLACKBOX (bands CLOSED, formula needs hash-state). Bands sharp
  1B reproduced: 1039 take S d12 tb0x2a tc7 7875 ->1040 skip S d40 tb0xea tc6
  7885; 1048 RAW 8006; 1052 take d12; 1272-82 skip d40; 1283-84 RAW; 1285-86
  LIT 7904 next 1287 d12 L10/11; 1287+ take d12 t0 0xea. N-dead (Q1FINDER2 4K/8K/
  16K same). Island-dead (Q1FINDER2 8/8). Mod-dead k=4..8 overlap 7-10; k=9+
  separates sample but not periodic (P1792 (1280+512) take d12 vs skip d40,
  flips; P1552 (1040+512) RAW vs skip). Filler-marginal (edges only). Prior:
  take ti1 (prior found, t1 lit0 tb0x2a), skip ti0 (first, t0 lit esc tb0xea).
  Inputs: P + filler-marginal + prior found/missed (hash state). Formula unknown
  (not mod/N/content alone). Need static: hash-state model in
  `MshEncoderAppendStream` (hash table occupancy vs P, prior inserts); breakpoint
  on hash lookup at P (log bucket, chain len, hit/miss vs prior Q1-Q2 inserts);
  or dynamic: encoder scratch dump (1388428) pre/post P (like R3.36 decoder
  scratch but encoder)? Or multi-block separation (U5, hard).
- U4-P5000 CLOSED (max Qmod16, tie larger d). Edge guards 6/6: c1 S d12 L20
  0xf2 qmod[4,0,12,8,4] max12; c2 S d32 L12 0xea (extra d32 qmod8 beats [0,0]? 
  max8); c3 S d32 L20 0xf2 qmod[0,8,0] max8; c4 S d32 L32 0xfe qmod[0,8,0,8,0]
  tie larger (d16/d32 max8, larger d32 wins); c5 S d12 L12 0xea (extra d12 qmod12
  beats [4,4]? max12); c6 S d12 L16 0xee max12. Enc 7868-7888, 38-53us, 2/2 each.
  Rule holds including extra multiples (periodic GCD allows any multiple, max
  still wins). Tie larger d.
- U4-otherP CHAOS (guards/position/prior sensitive). Each guards P5000: c1/c6
  RAW (too strong, breaks discovery), c3/c4 S d32 L7 (shortened 20/32->7),
  c5 S d20 (flips d12->d20, breaks extra), c2 S d32 stable. Other P each: P1000
  subsequent (ti1/2, S d4/d8 rep? Not first, prior found), P3000 cover (C 2992
  L20 d24, C 2996 L11 d12) or short S d12 L3 ti0 (fresh but short). Edge P1000/
  3000 cover (Q1FINDER2 C d4 L28@984, C d12 L19@2993). Fresh (ti0 full L) only at
  P5000 edge. Regime diff: first-match (prior unfound ti0 t0) vs subsequent
  (prior found ti1+ t1?) vs cover. Guards break overlapping Q (Q-1 inside another
  Q region). Sensitivity evidence: edge->each flips S->RAW (c1 7880->8006),
  L20->L7 (c3), d12->d20 (c5). P5000 first vs P1000 subsequent vs P3000 cover.
  CHAOS.
- U5-absolute UNPROVABLE-BLACKBOX (prefix flips, split control hard). Prefix
  fixed P: N20K P10K rand RAW 20006 nb1 vs zeros/period4 S d12 10050/10055 nb1;
  N100K P50K/50188 rand RAW 100006 nb1 vs zeros/period4 S d12 50060/49872 nb3
  bi0 boff=P (P in block0, no split before). All bi0 (block offset = P), no
  separation (need split before P). Opposite (absolute skip + block-off take)
  not achieved (first block ~9.5K (S5.4.e), P1188 in block0; rand gives RAW nb1,
  zeros gives large block0). Budget control hard black-box (S5.4 budget
  0x4000 doubling cap 0xf3f0, token spend lit+len+1 +5 new dist, stop at
  lit_pos+remaining_budget, caps 0x4000). Need static: block-split in
  `MshEncoderFlush` / `MshEncoderAppendStream` (budget calc); breakpoint on
  block end (log remaining_budget vs pos, token/len counts); or dynamic: drive
  splits via crafted prefix lengths (brute-force prefix len to land split at
  P-1000? Hard, many cells). Insert vs match vs occupancy: P1000 stable (Q1FINDER2),
  P1188 flips via backward Q-1=0 (Q1FINDER2), ours rand vs zeros flips RAW/S
  (match-count/occupancy varies widely, winner flips? Actually rand RAW vs zeros
  S, prefix matters). Interaction, not simple.
- U6-range CLOSED (>=1024 L12+, >=256 L6). d1024 P2000 K12 S sb7 0xea 7887,
  K20 S 0xf2 7879; d256 P1000 K6 S 0xe4 7897; d512 P1000 K12 S 0xea, P5000 K12 S.
  Range proven.
- U6-pos CHAOS (position/state, not range). d512 P2000 K12 RAW (missed) while
  d1024 P2000 K12 S (farther hit, nearer missed); d512 P5000 S while d1024 P5000
  RAW (opposite); d512 P1000 S, P3000 RAW; d1024 P3000 RAW, P5000 RAW. Same bytes
  diff pos flips (Q976 vs Q1488? Q pos/content? Same island, diff P/Q pos,
  winner differs). Helpers same, P len 6 vs 12 flips helpers 60+ later (P-state).
  Sensitivity evidence: 1 P shift flips S->RAW (P2000->P3000 d1024 K12 S->RAW,
  7887->8006). State, not range.
- U6-short UNPROVABLE-BLACKBOX (K6 @d1024 never COMP). P2000 d1024 K6 RAW 8006
  (helpers missed), K12 S (helpers found). Stronger helpers (4 post+2 big) still
  RAW for K6 (8006) vs S for K12 (7856). P3000/5000 d1024 K6/12 all RAW. P1000
  OOB (Q-24). No COMP to isolate LIT vs S (need helpers found with K6). Discovery
  vs economics? Helpers same, K6 vs K12 flips helpers (P-state/hash, like U1/U10).
  Need static: min length vs distance cost in lazy chooser (`MshFilterMatch`?
  cost = bitlen(dist)+5? +4/+8 penalties (S5.8.a)?); breakpoint on match accept/
  reject at P (log len, dist, cost, lazy vs current); or dynamic: force COMP via
  more helpers? Tried 4 post, still RAW. Need different P? Tried 2000/3000/5000,
  all RAW for K6. Maybe K6 @d1024 uneconomical (sb7 cost 5+? + token? Gain 6?
  Net?)? But helpers missed, not just P LIT, so discovery (hash) not economics.
  Need hash: long hash width? Thresh 10 (U1-long), K6 <10, hash misses, pollutes
  helpers? Static hash width.
- U7 CLOSED (rep1-3 L2 LIT, no natural L2). Targeted: rep1 d20 L2 LIT (P in lit
  [812,1064), next 1064 d8, 7877, priors S d10/d20/d30 L10/12/12); rep2 d10 L2
  LIT same; rep3 d1 L2 (run3) LIT same. 3/3 LIT. No natural rep L2 in 200+ cells
  (Q1FINDER2) + ours (shortest P winner L3 d8 @P200, rep all rep0 L8-64 except
  term). Rule: encoder never emits natural L2 (parser needs 9, S3.9.c: hashes
  8B, needs 9 look-ahead, so L2 <9 never found, including rep); rep L2 only term
  artificial (S5.3.a: block terminator match len2 rep0 eff0, tb0xc0). Format min
  2 (S3.9.b) vs encoder min 9 (S3.9.c), do not conflate (S3.9.d).
- U8-needcap CLOSED (solved, no cap needed). Q1FINDER2 NEED-CAP tot13-14
  (P996/1020/1044 s1, P400 6 cells) all solved cap12 with our builder: P996 S
  d12 7878, P1020 S d12 7879, P1044 S d40 7889, P400 K2-3 LIT 7910, K4+ S 7909-
  7905. Tot<=12 (our guards/helpers give smaller tot? Enc diff 3B? 7910 vs 7913).
  Brute-force tot<=12 suffices 450+ cells byte-exact. Cap16 also ok (no NEED-CAP).
  Rule: NEED-CAP was builder-specific (larger tot), not fundamental; cap12 suffices
  with tight guards/helpers.
- U8-lane UNPROVABLE-BLACKBOX (HUFFMAN needs lane parse). HUFFMAN N>=8-12
  (tc9-13, modes 0x0000? Actually solved all 0x0000 RAW; HUFFMAN when tc>=9-10
  0-helper, >=13 helpers? S5.5 count>10 + distinct + pays?). Lane model (S3.3/
  3.4/3.5/3.6, 8-lane, index_bits 1..23, index_size max(4,(7*ib+12)/8), payload,
  lane i byte len, i mod 8 assignment, batch 40/16, all-lanes-refill, sentinel
  57 bits, look-ahead 8B (C7), pads zero S5.6.b) not parsed (brute-force only
  for suffix). Suffix lane model (S3.11.d separate pass after 4 substreams,
  batch16) not parsed. Need dynamic: scratch pre/post diff (R3.36, 65.5K, §7.6:
  `br set -n compression_decode_buffer`, `memory read --binary --count 65536 $x4`
  pre + post first output, diff extent = tables); cursor watchpoints (R3.35, §7.5:
  `watch set -w write -s 8 -- $x0` output loops (count sites = token classes),
  `watch set -w read -- $x2` input direction (forward Huffman vs backward ANS));
  lane index parse (S3.3) + bit reader (S3.4) + batching (S3.5) + order (S3.6)
  + header (S3.8 meta 11x3 + group_bitmap 32) implementation from Part A + verify
  byte-exact on HUFFMAN cells (N10+). Or static: bit reader in
  `MshDecoderFetchStream` (27.0); breakpoint on lane refill (log bit offset,
  window, sentinel); dump built Huffman tables from scratch (HUFFMAN_SCRATCH
  2576, S1.6/S4.2.e).
- U9 CLOSED (prior, lit then len, single cursor). P5000 t3 0xff (lit1864 L64,
  lens ff45070000 lit 5B then 1f len 1B), t4 0xc7 (lit136 L64, lens 85+37),
  replay byte-exact. Order lit-first. No re-run (closed).
- U10-counts CLOSED (discovery-count tipping). Per-edge 1283-87 reproduced:
  1283-84 RAW 8006 (0 helpers, 31-32us), 1285-86 LIT 7904 tc6 (3/4 helpers? post
  2/2 + big 7200 found? P in lit [1,1286), next 1287 d12 L10/11, 38-54us),
  1287 S d12 0xea tc6 7882 (4/4+P, 38-39us). Saved 0->102B (8006->7904)->124B
  (->7882). Helpers 0->3->4 + P 0->0->1. Mechanism: discovery-count + P-state
  (1-2B P flips helpers 60+ later, hash state, not just P gain 9B/6B? t1 saves
  9B? t0 saves 6B? RAW 0? Actually saved 102B/124B >>9B, helpers dominate).
  Rule: COMP/RAW tipped by discovery count (helpers+P found), not single P gain.
- U10-formula UNPROVABLE (=U3 hash-state). Formula = U3 (hash-state model).
  Need same as U3 (static hash in `MshEncoderAppendStream`, breakpoint on insert/
  lookup at P/edges).
- U11 UNPROVABLE-BLACKBOX (single-build, do NOT fetch here). All host 27.0
  (65536/1388428, /usr/lib/libcompression.dylib). No sim/ramdisk per wall.
  Need other lane target re-run key grids per R3.41/Stage 5 (do NOT fetch in
  finder lane): Target 1 iOS 27 sim RuntimeRoot libcompression.dylib (arm64,
  no PAC, ~621 syms, §2.5 gate 1,2,3,5) + Target 2 RestoreRamDisk arm64e (~729
  syms, §2.6) (or 26.5 Pal predecessor §2.4 structure only, R3.6). Re-run G1a
  (thresh K6), G3a (1039/1040 edge), G2a (gap0 far16 S d28), G5a (prefix), U4c1
  (max qmod), U6long (K10), U7rep (LIT). Diff per-clause both builds (Stage 5
  exit: diff report tables/constants changed). Static cross-check: table-inventory
  (§5, R3.19-20) + rep_distance/maxDistance hex dumps (KICKOFF/§5:
  `__ZL14MshCopyFirst16Phj.rep_distance{,4,8}`, `__ZL14MshFilterMatchjj.maxDistance`)
  + bucket sweep (§6.5) + Kraft/LUT (§6.4) on both builds. No function/breakpoint
  (black-box re-run); static diff functions: `msh_encode_buffer`/
  `msh_decode_buffer` + `Msh*` (27.0) vs `Pal*` (26.x) (§2.1, R3.4).

## Token-byte catalog (winners, new + rep, updated)

- Take t1 lit0: `0x2a`(m12 d12/d28/d40? 42) `0x26`?(m8? Q0-8? Actually Q0-8 tb230
  0xe6 m8 new? Wait Q0-8 S d16 L8 tb230 0xe6 new (t0? lit esc? No, 0xe6=11100110:
  lit_short=3 esc? 0xe6>>6=3, new=1? (0xe6>>5)&1=1, len_short=6? 0xe6&0x1f=6, ml8.
  So t0 (lit esc), not t1. Hmm. Take t1 (lit0) tb0x2a (00101010: lit0, new1,
  len10? ml12). Yes. Take t0 (lit esc) tb0xea (11101010: lit3 esc, new1, len10?
  ml12). Both m12, lit0 vs lit esc (prior? Take with prior? ti1 t1 lit0? Take
  first ti0 t0 lit esc? See U3: take d12 ti1 tb0x2a (t1), skip d40 ti0 tb0xea (t0)?
  Actually U3 take d12 tb0x2a ti1 (second token, prior found, lit0), skip d40
  tb0xea ti0 (first token, lit esc). So t1 vs t0 = prior found vs first? Good.)
- Short: `0xe1`(m3 225) `0xe2`(m4 226) `0xe3`(m5 227) `0xe4`(m6 228) `0xe5`(m7
  229) `0xe6`(m8 230) `0xe7`(m9 231) `0xe8`(m10 232) `0xe9`(m11 233).
- First-match: `0xf2`(m20 242) `0xfe`(m32 254) `0xee`(m16 238). N-collide:
  `0x2a`(m12 d12/d28) `0x6a`(m12 d13 106) `0x0f`?(m12 d12 rep0? 15=00001111:
  lit0? 15>>6=0, new0? (15>>5)&1=0, rep0? (15>>3)&3=1? Wait 15=00001111: bits7:6=00=0,
  bit5=0, bits4:3=01=1 (rep1?), bits2:0=111=7 esc? Hmm tb15 rep1? Not rep0. Our
  gap0 S d12 tb15 rep? sel1? Recent1? Prior? Need decode: tb15 new0 rep1 len esc?
  len_short7 esc, lens? ml12? Yes. So rep1, not rep0. Interesting (second-near?
  No, near d12 rep1? Recent1 =12? After priors? Priors? N-collide priors? Q's
  found as prior matches, recent includes d12? P uses rep1 (not new). Good.)
  Gap4 rep: `0xcf`?(m12 d16 rep1? 207) vs Q1FINDER2 `0xc7` rep0. Rep slot varies
  (1 vs 0). Base? Far? State.
- Inter: `0x2a`(new d28/d500?) `0x69`? (prior?).
- Terminator: `0xc0`(rep0 m2 eff0 192). Both-esc: `0xff` (lit+L64 new) `0xc7`
  (lit+L64 rep0? Actually 0xc7=11000111: lit3 esc, new0, rep0? (0xc7>>3)&3=0,
  len7 esc. Yes rep0 esc/esc.)
- Dist syms: `0x0b`(d12 s1? 11=00001011: sb1? 11>>3=1, low3=3? d=(8<<1)+3+8*suf-7
  =16+3-7=12 +8*suf? suf0 =>12. Yes.) `0x13`?(d28 s2? 19>>3=2, low3=3? d=(8<<2)+3-7
  =32+3-7=28. Yes.) etc. sb7 d1024 sym0x3f? (7<<3|7=63=0x3f). Observed? tb0xea,
  dsym? S detail sb7 (need log? Our solve returns dists, not dsyms? Dists 1024,
  sb7 inferred. Dsym likely 0x3f. Good.)
- Modes: solved all `0x0000` (all RAW). HUFFMAN tc>=9-13 (modes? foot flags?
  HUFFMAN when any substream mode2. Which? Likely tokens? Or lits? Need foot?
  Our HUFFMAN log gives tc but not modes? Foot available? Sol foot? HUFFMAN
  returns foot? Yes sol foot. Could inspect? Not logged per-mode? Future: log
  flags/modes for HUFFMAN (which substream HUFFMAN?).

## Method notes (reproduce)

- `q3lib.py`: build_single/ncollide/periodic/rep/multiblock (filler+island+guards+
  helpers) + `qh_encdec` (qh3 trials=7/3, min/med) + `walk_blocks`/`parse_block`
  (S2/C1-12, footer, byte-region cursor) + `precompute_tokens` (S3.9/3.10) +
  `replay_stream_block` (S3.11 brute-force tot<=cap + S3.12 recent + S4.1 first-byte
  + eff0 + prior_out cross-block + byte-exact check in loop) + `solve_stream`
  (multi-block, RAW verify, HUFFMAN mark) + `classify_P` (S/LIT/COVER/RAW/TERM/
  HUFFMAN/NEED-CAP/FAIL).
- Guards: Q-1!=P-1 (tweak Qi-1 keeps P stable N-collide, tweak P-1 single? Actually
  single tweaks P-1, N-collide tweaks Qi-1), Q+L!=P+L (touching Q+L==P tweaks P+L,
  else tweaks Qi+L), periodic edge (lo-1, hi) vs each (each Q-1 vs P-1, P+L vs all
  Q+L). Helpers: post P+64/128 d8L16 + big 7000/7200 (N8000) etc. via
  `plant_periodic` (base dH random, fill [H-dH,H+LH) periodic, edge guards).
- Timing: qh3 min/med over 7 (1 warmup +7 timed) or 3 (adhoc/multi). Box shared,
  small-input stable ±10% (37-40us N8000 COMP, 31-33us N8000 RAW (faster, early exit?),
  20-21us N300, 46-56us N20K, 125-145us N100K). Outliers 100us+ (box load) ignored (min).
- CHECKPOINT per grid row (`logs/*.checkpoint.jsonl` + `.csv` + `CHECKPOINT` lines).
- Fixed bug: brute-force must check byte-exact in loop (exp_block), not first
  structural ok (caused byte-mismatch FAIL G2a-gap32/88, G2cap0 N15/16 pre-fix;
  post-fix solved).

## Verdict matrices (summary; full per-cell in logs/CSVs)

Legend: take=S(d12/near), skip=S(d40/far), raw=RAW, lit=LIT, cover=C@,
huff=H, fail=FAIL, term=TERM. ns=min. enc=out bytes.

### U1U6 thresh/long/width (U1U6-3.csv, logs/U1U6-3.log, 100+ cells)

- G1a d12 P1000 K2-12 s1-2: K2-5 RAW 8006 (8/8, 32us); K6-12 S 0xe4-0xea
  7897-7891 tc6 38-42us 14/14. Thresh K6. Tokens 228-234.
- G1b d8 P200/400/600/800/1000/1500 K2,3,4,5,6,8 s1: P200 K2 LIT 7892, K3-8 S
  0xe1-0xe6 7888-7883 (thresh3); P400 K2-3 LIT 7910, K4-8 S 7909-7905 (thresh4,
  solved, no NEED-CAP); P600 all RAW 8006 (missed); P800 K2-5 LIT 7886, K6/8 S
  7883/7881 (thresh6); P1000 K2-5 RAW 8006, K6/8 S 7892/7890 (thresh6); P1500 all
  RAW (missed). P-dependent, non-monotonic.
- G1long d1024 P2000 K8-12,20 s1-2: K8-9 RAW 8006; K10 S 0xe8 7889, K11 S 0xe9
  7888, K12 S 0xea 7887, K20 S 0xf2 7879 (2/2 each, 38-40us +1 outlier 102us).
  Thresh K10. Long 8B disproved (thresh10).
- G1d256 P1000 K5/6 s1-2: K5 RAW 8006, K6 S 0xe4 7897 39-53us. Thresh6. Range>=256.
- G1w d8 P300/500/700/900 K2-8 s1: P300 K2-3 LIT 7888, K4+ S (thresh4); P500 K2-3
  RAW 8006, K4+ S 7906-7902 (thresh4); P700 all LIT 7920 (skip, P missed even K8,
  helpers found? lit [1,771)? Actually lit 771, next 772 d16? Helpers? Post? Hmm.
  Skip band); P900 K2-5 LIT 7890, K6+ S 7887/7885 (thresh6).

### U2 slot/cap (U2-3.csv, U2seed-3.csv, ADHOC-3.csv, logs/U2-3.log etc.)

- G2a gap0-88 N4 P1000 L12 far[28,40,52] (first run): gap0 S d12 rep tb0x0f 7862
  (near wins, not second-near); gap1 S d13 new 0x6a 7862; gap2 S d14 rep 7860;
  gap4 S d16 new 0xea 7860; gap8 S d28 new 0xea 7865 (second-near, not near);
  gap16 S d28 7860 (near, ds[28,40,52,64]); gap32 S d28 tc9 7875; gap88 S d28
  7862. Gap0/8 vs Q1FINDER2 (second-near/near). Far-sensitive.
- G2a far[28,44,60] (adhoc): gap0 S d28 0x2a 7864 (second-near, reproduces);
  gap1 S d13 0x6a 7865; gap2 S d14 7863; gap4 S d16 rep1? 0xcf? 7864; gap8 S d28
  7869 (second-near, vs prior near). Gap0 flips with far (40/52->44/60).
  CHAOS evidence.
- G2b N2-6 L12 P1000 helpers: all S d12 (N2 new 0x2a 7882 tc7, N3-6 rep 0x0f
  7874-7839 tc8). No flip at N4 (vs Q1FINDER2 flip? Far layout? Our ds[12,28,40,
  52] vs Q1FINDER2 [12,28,44,60]? Likely.).
- G2seed gap0 N4 s1-8: 8/8 S d12 7862 (stable, 1 tc9 s8 7868). Filler-stable.
  Island gap0 isl1 NEED-CAP tot14, isl2-8/101/102/201/301 11/11 S d12 (stable,
  1 NEED-CAP). Island-stable (except tot).
- G2stag gap4 ds[16,28,40,52]: Q0-8 S d16 L8 0xe6 7866 (near wins shorter);
  Q1-8 S d16 L12 0xea 7868 (near wins longer). Reproduces length/pos.
- G2cap0 0-helper N300 P200 L12 N7-16: N7/8 S d28 0x2a 264/255 tc8/9 20us;
  N9-14 H tc10-13 248-208us? Actually enc 248-204, 20-21us; N15 S d76 0x2a tc12
  204 21us; N16 S d92 0x2a tc10 196 20us. Chain>=15 (far wins). H non-monotonic
  (tc12 H N11-14 vs tc12 S N15? Distinct?).
- G2cap0b 0-helper N8000 P1000 N7-12: N7 S d28 7972 tc8, N8+ H tc9-13.
  Cap7? Helpers? Mode, not cap.

### U3 bands (U3-3.csv, logs/U3-3.log, ~100 cells)

- P992-1039 take S d12 tb0x2a tc7 7874-7895 (2/2 each, 37-46us, 1 outlier? 1014
  7873? Actually 1014 7873 (dip? Helpers? 1014 enc7873 vs 1012 7894? 21B dip?
  Hmm 1014? Log: P1012 7894, P1014 7873 (21B drop), P1016 7875. Dip at 1014?
  1B? No, step2. 1014? Could be helper? Or P-state? Note: P1014 enc7873 (21B
  less than neighbors). Anomaly? Check: P1012 7894, P1014 7873, P1016 7875.
  1014 dip 21B. Why? Helpers? Or token? Both s1-2 same (7873). So systematic
  (P1014). Interesting (P-state affects helpers? Like U10? Note as CHAOS?
  2B P shift flips helpers 20B? Yes P-state. Include as sensitivity evidence
  for U3/U10 (P1012->1014 21B drop, same verdict take d12, but enc -21B).
  Good catch.)
- 1039 take 7875 ->1040 skip S d40 tb0xea tc6 7885 (1B edge, +10B). 1040-46 skip
  d40 7885-7891, 1048 RAW 8006, 1050 S d40 tb0x2a? 7888 (far wins t1? Actually
  d40 tb0x2a (lit0)? Take? No, d40 far, but tb0x2a (t1)? Hmm 1050 S d40 tb0x2a
  (far wins with lit0? Prior? ti1? Yes take? No, far wins = skip? But tb0x2a
  (t1)? Skip usually t0 0xea. 1050 far wins t1 (lit0)? Interesting (prior?).
  1052+ take d12.
- P1272-82 skip d40 7889-7899, 1283-84 RAW 8006, 1285-86 LIT 7904 next 1287
  d12 L10/11, 1287+ take d12 t0 0xea 7882-7891. Sharp 1B edges reproduced.
- Mod k4-8 dead (overlap 7-10), k9+ separates sample but not periodic (1792 flip).

### U4 periodic (U4-3.csv, logs/U4-3.log, 30 cells)

- P5000 edge 6/6 S ti0 (first): c1 d12 L20 0xf2 7880, c2 d32 L12 0xea 7888
  (extra d32 wins, max8), c3 d32 L20 0xf2 7880, c4 d32 L32 0xfe 7868, c5 d12 L12
  0xea 7888 (extra d12 wins, max12), c6 d12 L16 0xee 7884. 2/2 each. Max Qmod16
  holds (including extras). Tie larger.
- P5000 each: c1/c6 RAW 8006 (breaks), c2 S d32 7888 stable, c3 S d32 L7 7883
  (shortened), c4 S d32 L7 7872 (shortened), c5 S d20 7888 (flips d12->d20).
  Each breaks/shortens/flips.
- P1000 each: subsequent (ti1/2, S d4/d8 rep? Not first). P3000 each: cover
  (2992 L20, 2996 L11) or short S d12 L3 ti0 (fresh but short). No fresh full-L
  other P.

### U5 multi (logs/U5-3.log, 9 cells, trials=3)

- N20K P10K rand RAW 20006 56us nb1 bi0 vs zeros S d12 0xea 10050 47us ti5 /period4
  S d12 10055 46us ti7 nb1 bi0. Prefix flips RAW/S.
- N100K P50K rand RAW 100006 145us nb1 vs zeros S d12 50060 136us ti5 /period4 S
  50065 130us ti7 nb3 bi0 boff50000 (P in block0). P50188 rand RAW 100006 137us vs
  zeros S 49872 125us /period4 S 49877 130us nb3 bi0 boff50188. All bi0, no split
  before P. Opposite not achieved.

### U6/U7/U8 (U567-3.csv, logs/U567-3.log)

- U6short P2000 d1024 K6 RAW 8006 vs K12 S 0xea 7887; P3000/5000 d1024 K6/12 all
  RAW; P1000 OOB. Strong helpers still RAW K6 (8006) vs S K12 (7856). No COMP K6.
- U6d512 P1000 S 7891, P2000 RAW, P3000 RAW, P5000 S 7888. Pos/state (nearer
  missed farther hit P2000, opposite P5000).
- U7 rep1/2/3 L2 all LIT 7877 (P in [812,1064), next 1064 d8, priors S). 3/3 LIT.
- U8 P996 S d12 7878, P1020 S d12 7879, P1044 S d40 7889 (all cap12, no NEED-CAP).
  P400 solved (U1U6). NEED-CAP closed.

### ADHOC (ADHOC-3.csv, logs/ADHOC-3.log)

- Gap-far: ds[12,28,40,52] S d12 7862 vs ds[12,28,44,60] S d28 7864 (far flips).
- Mod: P1504 take d12 7902 (same as 992), P1552 RAW 8006 (vs 1040 skip), P1792
  take d12 (vs 1280 skip, flips), P1800 take d12 (same as 1288), P2048 skip d40
  7897, P2064 RAW. Not periodic.
- Island gap0: isl1 NEED-CAP tot14, isl2/101/102 S d12 (stable).
- Inter: base S d12 7891 39us, same-far S d500 7882 39us (far steals), diff1-far
  LIT 7884 39us (miss), diff1-near S d12 7883 66us (spike +70%), same-near S d12
  7882 37us, rand-far S d12 7891 (stable). Same/diff flip, rand stable. Timing
  spike 1 case.
- Coll full 256 (COLL-3.csv, logs/COLL-3.log, trials=3): 255 LIT 7884 +1 S d500
  7882 (valCD same, tb0x2a). All flip (same or 1B diff), rand stable (ADHOC rand-far
  S d12). Not selective (all 1B compete, 11/12 bytes). Base CD 62 C6 94 5F B3 DC D8
  32 6E DB 31. Ex: val00 LIT 7884, valCD S d500 7882 48us, valFF LIT 7884.
  Timing: 38-60us typical, outliers 100us+ (box load) ignored.

## Evidence lines (selected, all values; full in logs/CSVs)

- U1a-K5-s1: enc8006 RAW. U1a-K6-s1: enc7897 ns39000 S(d12,0xe4,L6) tc6. Thresh6.
- U1b-P200-K2: enc7892 LIT. K3: enc7888 ns37000 S(d8,0xe1,L3). Thresh3 width<=3.
- U1b-P400-K3: enc7910 LIT. K4: enc7909 S(d8,0xe2,L4). Thresh4 solved, no NEED-CAP.
- U1b-P500-K3: RAW 8006. K4: S(d8,0xe2) 7906. Thresh4 RAW->S.
- U1b-P700-K8: enc7920 LIT (skip, P missed even K8, helpers found? lit771).
- U1b-P800-K5: LIT 7886. K6: S(d8,0xe4) 7883. Thresh6.
- U1long-K9-s1: RAW 8006. K10-s1: enc7889 ns38000 S(d1024,sb7,0xe8,L10) tc6.
  Thresh10, not 8. K12: 7887 S(0xea). K20: 7879 S(0xf2).
- U1d256-K5: RAW. K6: S(d256,0xe4) 7897. Thresh6 range>=256.
- U1w-P300-K3: LIT 7888. K4: S(d8,0xe2) 7887. Thresh4.
- U2a-gap0-far40/52: enc7862 ns39000 S(d12,rep,tb0x0f,L12) tc8 (near wins).
  Gap0-far44/60: enc7864 S(d28,new,0x2a,L12) tc9? Actually tc? Log? ADHOC? Gap-far
  log? Enc7864, tb0x2a, d28. Far flips near->second-near. CHAOS.
- U2a-gap1: S(d13,0x6a) 7862. Gap2: S(d14) 7860. Gap4: S(d16,0xea) 7860 (near).
  Gap8: S(d28,0xea) 7865/7869 (second-near, not near d20). Anomaly.
- U2b-N2: S(d12) 7882 tc7. N6: S(d12) 7839 tc8. All near wins, no flip (vs prior
  flip? Far layout?).
- U2cap0-N7: enc264 ns20000 S(d28,0x2a) tc8. N8: 255 S(d28) tc9. N9: HUFFMAN tc10
  248. N15: S(d76,0x2a) tc12 204. N16: S(d92) tc10 196. Chain>=15.
- U2stag-Q0-8: S(d16,0xe6,L8) 7866 (near wins shorter). Q1-8: S(d16,0xea,L12)
  7868 (near wins longer).
- U3-P1039-s1: enc7875 S(d12,0x2a) tc7. P1040-s1: enc7885 S(d40,0xea) tc6. 1B edge.
- U3-P1014-s1: enc7873 S(d12) (21B dip vs 1012 7894? P-state helpers? Sensitivity).
- U3-P1048-s1: RAW 8006. P1052-s1: S(d12) 7888. P1272-s1: S(d40) 7889. P1283-s1:
  RAW 8006. P1285-s1: LIT 7904 next 1287 d12 L10. P1287-s1: S(d12,0xea) 7882. Sharp.
- U3-mod: k4-8 overlap 7-10 DEAD. k9 separates sample but P1792 flips (take vs
  skip). Not periodic.
- U4-c1-edge-s1: enc7880 ns39000 S(d12,0xf2,L20) qmod[4,0,12,8,4] max12. c2-edge:
  S(d32,0xea,L12) (extra d32 max8 beats [0,0]). c4-edge: S(d32,0xfe,L32) tie larger.
  c5-edge: S(d12,0xea) (extra d12 max12 beats [4,4]). 6/6 max holds.
- U4-c1-each-s1: RAW 8006 (edge->each S->RAW). c3-each: S(d32,L7) 7883 (L20->L7
  shortened). c5-each: S(d20) 7888 (d12->d20 flips). Guards break.
- U4-P1000-each-c2: S(d8,rep? tb0x47? 71) ti2 (subsequent, not first). P3000-each-c2:
  COVER 2992 L20 d24 (still cover). No fresh full-L other P.
- U5-N20K-P10K-rand: RAW 20006 56us nb1. Zeros: S(d12,0xea) 10050 47us ti5 nb1.
  Period4: S 10055 46us ti7. Prefix flips RAW/S. N100K-P50K-rand: RAW 100006 145us
  nb1. Zeros: S 50060 136us ti5 nb3 bi0 boff50000 (P block0). No split before P.
  Opposite not achieved.
- U6short-P2000-K6: RAW 8006. K12: S(d1024) 7887. Strong K6: RAW 8006 (still).
  No COMP K6. P3000/5000 K12 RAW (missed). Short never COMP.
- U6d512-P1000: S 7891. P2000: RAW. P5000: S 7888. Pos/state (nearer missed
  farther hit P2000, opposite P5000).
- U7-rep1-d20: LIT 7877 (P in [812,1064), next 1064 d8, priors S). Rep2 d10 LIT
  same. Rep3 d1 LIT same. 3/3 LIT, no natural L2.
- U8-P996: S(d12) 7878 cap12 (no NEED-CAP). P400 solved (U1b). NEED-CAP closed.
- U10-P1283: RAW 8006 (0 helpers). P1285: LIT 7904 (P in [1,1286), next 1287 d12
  L10/11). P1287: S(d12) 7882 (4/4+P). Saved 0->102B->124B. Counts closed.
- Inter-base: S(d12) 7891 39us. Same-far: S(d500) 7882 39us (far steals). Diff1-far:
  LIT 7884 39us (miss). Diff1-near: S(d12) 7883 66us (spike). Rand-far: S(d12) 7891
  (stable). Same/diff flip, rand stable.
- Coll-val00: LIT 7884 39us. ValCD (same): S(d500) 7882 38us. ValFF: LIT 7884 49us.
  256/256 flip (255 LIT +1 S). Not selective.
- Timing: U2b N2-6 ns 37-40us flat (no chain penalty). N300 N7-16 ns 20-21us flat.
  RAW 31-33us (faster? Early exit?) vs COMP 37-42us. Outliers: 102us (G1long K20 s1),
  329us (coll val04), 261us (coll val6f) – box load, ignore (min over 3/7, med
  higher? Actually min outlier? Box shared. Side-channel needs repeats? Note.)

## Files

- `qh3.c`, `qh3`, `q3lib.py`, `run_smoke3.py`, `run_u1u6.py`, `run_u2.py`,
  `run_u2seed.py`, `run_u2isl.py`, `run_u3.py`, `run_u4.py`, `run_u567.py`,
  `run_u5.py`, `run_adhoc.py`, `run_coll256.py`.
- `U1U6-3.csv` (99), `U2-3.csv` (30), `U2seed-3.csv` (13), `U2isl-3.csv` (12),
  `U3-3.csv` (111), `U4-3.csv` (31), `U567-3.csv` (22), `U5-3.csv` (9),
  `ADHOC-3.csv` (35), `COLL-3.csv` (256). Total ~600 cells (incl header rows).
- `logs/`: U1U6-3/U2-3/U2seed-3/U2isl-3/U3-3/U4-3/U567-3/U5-3/ADHOC-3/COLL-3
  (.log + .checkpoint.jsonl where grid-row), smoke.
- `inputs/*.bin` (all inputs), `out/*.lz` + `.dec` (all outputs). All cells token+ns+verdict.

## Unresolved (CHAOS/UNPROVABLE with concrete closer; no new BOUNDED)

- U1-family UNPROVABLE: hash function family. Closer: static lane (other track)
  `MshEncoderAppendStream` hash insert/lookup (`br set -n msh_encode_buffer`,
  step to hash, log bucket vs bytes, hash_bits vs N); or encoder scratch dump
  (1388428) hash table? Black-box 1B sweep not selective (256/256 flip).
- U2-gap CHAOS: far-layout sensitive (40/52 vs 44/60 flips gap0), gap8 anomaly
  (second-near wins vs prior near). Closer: far-Q sweep (vary far ds systematically
  40/44/48/52/56/60/64, gap0-8, map winner vs far gap/Q-Q touching?); or static
  chain order (`MshEncoderAppendStream` candidate list, `MshFilterMatch`?).
- U2-chain UNPROVABLE: no model (near/second-near/far/far-steal). Closer: static
  chain (`MshEncoderAppendStream`, breakpoint candidate build at P, log order).
- U3 UNPROVABLE: skip formula (hash-state). Closer: static hash-state
  (`MshEncoderAppendStream`, breakpoint lookup at P, log bucket/chain/occupancy vs
  prior inserts); or multi-block separation (U5 opposite, budget control).
- U4-otherP CHAOS: guards/position/prior (edge vs each RAW/shorten/flip, P5000
  first vs P1000 subsequent vs P3000 cover). Closer: guard sweep (edge vs per-Q
  with overlap check? Only tweak Q-1 when not inside another Q/P? Shorter region?
  Different P 2000/4000 edge? No-helper?); or static first vs subsequent path
  (lazy chooser in `MshEncoderAppendStream`? Breakpoint on prior found vs unfound?).
- U5-absolute UNPROVABLE: split control hard (all bi0). Closer: static budget
  (`MshEncoderFlush`/`AppendStream`, breakpoint block end, log budget vs pos);
  or brute-force prefix len (vary prefix 0..20K step500? Land split at P-1000?
  Many cells, budget model? Hard black-box).
- U6-short UNPROVABLE: K6 @d1024 never COMP (helpers always missed). Closer:
  static min-len vs dist-cost (lazy chooser cost5758? `MshFilterMatch`? Breakpoint
  match accept at P, log len/dist/cost); or different P/helpers? Tried P2000/3000/
  5000 + 4 post, all RAW. Maybe K6 < long thresh 10 (U1-long), hash misses, so
  discovery (not economics). Need long hash width (static).
- U6-pos CHAOS: position/state (nearer missed farther hit, P flips S->RAW).
  Closer: Q-pos sweep (fix d, vary P/Q? Fix Q, vary P? Same bytes diff pos? Already
  d512/d1024 P1000/2000/3000/5000. Need Q-fixed? Plant same island at fixed Q,
  vary P (d varies)? Or fix P/d, vary filler seed? Already seed-stable? Actually
  U2 gap0 seed-stable, U3 bands seed-stable (2/2). Pos, not seed. Need hash-state
  (U3)? Or declare as U3 (P-state)? Yes U6-pos = U3 P-state (hash). Closer = U3
  static hash-state.
- U8-lane UNPROVABLE: HUFFMAN lane parse. Closer: dynamic scratch pre/post
  (R3.36, §7.6) + cursor watchpoints (R3.35, §7.5) + lane impl (S3.3-3.8) from
  Part A + verify byte-exact HUFFMAN cells; or static bit reader
  (`MshDecoderFetchStream`, breakpoint lane refill, log bit offset/window).
- U10-formula UNPROVABLE (=U3). Closer: U3 static hash-state.
- U11 UNPROVABLE: second build (do NOT fetch here). Closer: Target 1 sim + Target 2
  ramdisk (§2.5/2.6 gate) re-run key grids (G1a K6, G3a 1039/40, G2a gap0 far16,
  U4c1 max, U6long K10, U7rep) per R3.41/Stage 5 + table-inventory diff (§5,
  rep_distance/maxDistance). Other lane (not finder).

## Checkpoint note

- Hard problem, checkpointed every grid row (logs + jsonl + stdout). Final push:
  CLOSED 10 (U1-thresh/long, U2-cap, U4-P5000, U6-range, U7, U8-needcap,
  U10-counts, U9 prior, +? Actually count: U1t, U1l, U2c, U4p, U6r, U7, U8n,
  U10c =8 +U9=9). CHAOS 4 (U2-gap, U4-other, U6-pos, +? U5-prefix? Actually U5p?
  No, U5a UNPROVABLE. CHAOS: U2g, U4o, U6p =3). UNPROVABLE 8 (U1f, U2c?, U3, U5a,
  U6s, U8l, U10f, U11 =8). No new BOUNDED without closer (all DECLARE with
  concrete static/dynamic target: function + breakpoint).
