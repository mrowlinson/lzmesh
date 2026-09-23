# CEILINGSRC5 — threshold-hunter: block-split threshold + S5.4.d collapse

Wall: KICKOFF o1/l200; 03 o1/l2000(full1200,1win); 02 o1/l1001 ONCE(1-1001);
10 o133/l166 ONCE closed, never again; sibling CEILINGSRC4 o1/l2000(full99,1win).
No search/grep/rg LZMESH docs. No other reads. Writes tmp/ceilingsrc5/ only. No commits.
Target: host dyld-cache /usr/lib/libcompression.dylib arm64e via own dlopen harness
(dlopen OK, enc=0x1963549d8 dec=0x1963095a4, same as SRC4).
enc_scratch(0xE05)=1388428 dec_scratch=65536. macOS 27.0 arm64. Black-box enc/dec_buffer only.
Family: alph96 seed1234 (python random.Random(seed).randrange(96)), sizes stepped + bisected.
Q: split threshold = tot-based? margin const 368 checked?

## (a) push: last-unsplit / first-split per transition (L5, alph96 seed1234)

T1 1->2: last1 n=16403 single COMP ds16403 tot19120 sum16424(+40 over b0=16384).
 first2 n=16404: b0 COMP ds16370 tot19088 sum16391(+7) + b1 RAW ds34. No collapse.
T2 2->3: last2 n=49191: b1 final ds32821 tot35472 sum32827(+59 over b1=32768).
 first3 n=49192: b1 full ds32768 tot35408 sum32774(+6) + b2 RAW ds54. No collapse.
T3 3->4: last3 n=111611: b2 final ds62473 tot65136 sum62479(+31 over b2=62448).
 collapse window n=111612..111694 (83 sizes): SINGLE WHOLE RAW (enc=in+6).
 first4 n=111695: b2 full ds62448 tot65104 sum62454(+6) + b3 RAW ds109.
T4 4->5: last4 n=174055: b3 final ds62469 tot65136 sum62479(+31).
 collapse window n=174056..174187 (132 sizes): SINGLE WHOLE RAW.
 first5 n=174188: b3 full ds62444 tot65104 sum62454(+6) + b4 RAW ds158.
Max-tot hunt (200k, alph96, 15 seeds): 6x tot65168 (seeds 2,3,7,8,7777,2024;
 e.g. seed2 tc3 lc11 litc62435 dc1 sum62454 flags0x0202) margin 368. 3x 65136, 6x 65104.
 SRC4 max 65168 reproduced exact (same counts). No tot>65168 anywhere (all sums<=62479).
Roundtrip: all cells match=1. Determ: re-enc byte-ident. Prefix: b0/b0+b1 bytes ident 100k/200k.

## (b) split-point WHERE: token boundary, budget(sum)-driven, ds-exact

3 cells dumped both sides (--dump logs cell_t1/t2/t3_*.dump.log, toks RAW/REPEAT, lens RAW):
- T1: last1 toks e2 e1 c0 (RAW3), lens 3x5: [340][5701][10345+3]. first2 b0 same toks
 e2 e1 c0, lens [340][5701][10312+3]. Same 3 tokens, last lit-run truncated 10348->10315
 (-33). b0 ds16370 = decode(16372)-2 terminator. Tail RAW34 covers input[16370:16404].
 Split at input pos 16370, after terminator token c0 (lit-esc rep0 len0=L2). dssum=in.
- T2: last2 b1 REPEAT c0 x1, lens [32818+3] (ds32821). first3 b1 REPEAT c0 x1,
 lens [32765+3] (ds32768, -53). Same token, run truncated. Split at 49138. Tail RAW54.
- T3: last3 b2 REPEAT c0 x1, lens [62470+3] (ds62473 tot65136). first4 b2 REPEAT c0 x1,
 lens [62445+3] (ds62448 tot65104, -25). Same token, run truncated. Split at 111586.
 Tail RAW109. dssum=in all cells.
Verdict WHERE: always after complete terminator token (L2 rep0, tok 0xc0/0x07 family);
 block ds excludes terminator 2B (decoder stops at ds, discards L2). Input pos = cumul ds
 (16370/49138/111586/174030 seed1234 L5). NOT tot-based (last/first tots differ:
 19120/19088, 35472/35408, 65136/65104; no fixed tot triggers). NOT fixed input-pos
 (L1 b0 16385 vs L5 16370; seed1 b1 32752 vs 32768; parse-dependent). IS sum-budget:
 non-final sums = budget+6/+7 (16391/32774/62454); final overshoot +31..+59 then split.

## S5.4.d collapse (new, measured): sum>=62480 -> WHOLE single RAW

Firing rule exact: (tc+lc+litc+5dc)//16 > 0xf40 i.e. sum>=62480. Predicts collapse start
 byte-exact across seeds/mixes/levels:
- seed1234 T3: last3 sum62479 -> n+1 (would-be 62480) collapse. T4 same 62479->collapse.
- seed2: last3 sum62479 (1/5/62473/0) -> collapse at +1. seed1: last3 sum62479
 (15/46/62353/13, HUFFMAN toks/lens!) -> collapse at +1. Same sum, different mix.
- seeds 3/99/2024: sums 62464/62465/62468/62469 (<62480) -> NO collapse, stay 3-block.
- L1: last3 sum62479 (2/10/62467/0) -> collapse at +1 (window 111623..111683, 61 sizes).
- L0/L1 at L5-collapse n=111612: sums 62454/62469 (<62480) -> NO collapse (4-block/3-block).
- L9: identical to L5 all sizes (collapse same window).
Collapse output = single whole RAW (enc=in+6), NOT COMP,COMP,RAW (which would be 103422
 <input, no 2nd-level trigger). So S5.4.d reject = GLOBAL whole-encode fallback, not
 per-block RAW. Non-final sums structurally <=62455 (+7) <62480, so fires final-only.
 Window ends when natural split reached (tail RAW 87..158); mechanism of delay OPEN (U1).
Prefix-causality holds for parsed blocks but global fallbacks (total>input AND sum>=62480)
 discard all blocks -> leading bytes differ (COMP vs RAW). Port MUST implement both.

## (c) levels L1/L9 vs L5 (alph96 seed1234)

L9 = L5 byte-ident at all 7 probe sizes (T1/T2/T3 edges + collapse + first4):
 same nblocks, ds, tots, sums, collapse window 111612..111694. Thresholds SAME in n and sum.
L1: same RULE (budget+6/+7 full, +59/+31/+24 final, collapse at sum>=62480), thresholds in n
 SHIFTED by parse (lit-only/few-match b0 ds16385 vs L5 16370, +15):
 T1: L1 last1/first2 = 16402/16403 (tot19056/sum16408; b0 16385+RAW18) vs L5 16403/16404
  (tot19120/sum16424; b0 16370+RAW34). 1B earlier, different sums (fewer matches).
 T2: L1 49206/49207 (b1 32827+59/32774+6, tail RAW54) vs L5 49191/49192 same sums/tail,
  +15B shift = b0 delta. T3: L1 last3/first4 = 111622/111684 (sums 62479/62454, window
  111623..111683 61B) vs L5 111611/111695 (same sums, window 83B). Collapse sums ident.
Verdict: NO level-specific tot/threshold const. Levels change parse (matches -> ds shift
 11..15B) only; sum thresholds (budget, 62480) level-independent.

## (d) verdict

Split rule (measured): per-block estimated-cost budget b0=16384 b1=32768 b2+=62448;
 token cost lit+lc+1 (+5 new_dist); position-stop -> terminator L2-rep0 token, ds = decode-2;
 non-final sums budget+6/+7; final overshoots to +59 (small) / +31 (large) then splits with
 tiny RAW tail (34/54/109/158). Tail turns COMP when larger (414 COMP at 112000).
 S5.4.d: ANY block sum>=62480 -> whole encode collapses to single RAW (global fallback).
 NOT tot-threshold: tots are consequence (sum + round32 waste x5 + 2576). Max tot 65168
 margin 368 is STRUCTURAL MAX (sum cap 62455 + waste), NOT a checked const: encoder never
 compares tot (last-unsplit 65136 < max-full 65168; collapse at tot65136 same as safe 65136
 seed5555 full). Margin floor ~350 per SRC4 bound (<=65186); observed min margin 368.
 No fixed input-pos split (content/level shift 1..15B+). Always token boundary.
Port-harness MUSTs (byte-identity):
- MUST split at same token/input-pos per budget+terminator rule (causal prefix fn); different
 splits = valid but NOT Apple bytes; byte-gate fails. Verify leading-block bytes ident.
- MUST port: budgets 16384>32768>62448; token cost; L2-rep0 terminator with ds-2;
 per-block raw fallback (COMP>=raw); whole-RAW fallback if ANY block sum>=62480 (NEW: not
 per-block, global); whole-RAW fallback if total>input. Both globals break prefix; test.
- MUST NOT port any tot-threshold or margin-368 check; tot is decoder-side only (REJECT
 >65536 gate stays, foreign blocks). Encoder tot<=65168 emergent, do not enforce.
- MUST verify per cell: walk sums=dssum=in, tots, sums, budgets, roundtrip match=1,
 determinism (re-enc cmp), prefix-ident (non-collapse), collapse windows (3->1->4).
- MUST include collapse-window vectors (111612..111694, 174056..174187 seed1234 L5;
 111623..111683 L1; seed1 111533..; seed2) in conformance; naive budget-only port fails
 these (emits COMP,COMP,RAW or 4-block instead of single RAW).

## Evidence lines (tots/sums per edge; full logs in dir)

T1 last1 tot19120 sum16424; first2 b0 tot19088 sum16391 +RAW34.
T2 last2 b1 tot35472 sum32827; first3 b1 tot35408 sum32774 +RAW54.
T3 last3 b2 tot65136 sum62479; collapse83 RAW; first4 b2 tot65104 sum62454 +RAW109.
T4 last4 b3 tot65136 sum62479; collapse132 RAW; first5 b3 tot65104 sum62454 +RAW158.
Seed1 last3 tot65136 sum62479(15/46/62353/13 HUFF); seed2 last3 65136/62479(1/5/62473/0).
Seeds3/99/2024 no-collapse 65104 sums62464-62469. Seed5555 4-block (early split) max65136.
Maxtot200k: 65168 x6 (2,3,7,8,7777,2024; 2-3/10-11/62435-37/1); 65136 x3; 65104 x6.
L1: T1 16402/16403; T2 49206/49207; T3 last3 111622 collapse61 first4 111684.
L9: ident L5 all edges. L0@111612 4-block (b2 full+RAW11); L1@111612 3-block sum62469.
Determ IDENT; prefix b0/b0+b1 IDENT 100k/200k; roundtrip all match=1 (40+ cells).

## Unresolved

- U1: collapse-window END mechanism (why split delayed until tail 87..158, not at 26?
 budget-stop vs S5.4.d race during parse unobserved black-box; need parser-internals or
 finer tail-shape sweep: tail content varied at fixed n?).
- U2: theoretical tot 65186 (max waste + max over) unreached; observed max 65168 (gap 18).
 Needs waste-maximizing mix (all 5 buffers 1B over 32-line + sum62455?) - shape unknown.
- U3: terminator-2 decoder mechanics (how decoder discards L2) still encoder-side only (SRC4 U3).
- U4: hash_bits size steps (OF-08) not hit (all n same clamp 18); multi-MB prefix untested.
- U5: HUFFMAN token/lens streams undumped (counts+roundtrip only; seed1 b2 HUFFMAN 15/46) -
 need Huffman decoder per S3.7/3.8 to dump (SRC4 U1). RAW/REPEAT token sums verified exact.
- U6: S5.4.d for non-final blocks structurally impossible (+7<+32) - proven by bound, but no
 direct negative test (crafted high-dc block hitting 62480 non-final? dc-heavy shapes?).

## Files

probe.c probe (dlopen harness: enc/dec/walk/footer/tot/sum/tokdump) gen.py sweep.py
bisect.py maxtot.py sweep_coarse.log t1_bisect.log t2_bisect.log t3_bisect.log
chk_collapse.log chk_window_end.log chk_window_exact.log chk_111611_full.log
chk_111695_full.log levels_collapse.log seed_collapse.log sweep_t4.log scan_t4.log
edges_t4.log t4_last4.log t4_first5.log seed1_scan.log seed1_narrow.log seed1_last3.log
seed1_last3b.log maxtot_alph96.log levels_push_l1.log levels_push_l9.log l1_t1_scan.log
l1_t1_exact.log l1_t2_scan.log l1t2_bisect.log l1_t3_scan.log l1_t3_edges.log l1_last3.log
l1_first4.log cell_t1_last1.dump.log cell_t1_first2.dump.log cell_t2_last2.dump.log
cell_t2_first3.dump.log cell_t3_last3.dump.log cell_t3_first4.dump.log
det1.lz det2.lz *.bin/*.lz/*.out CEILINGSRC5.md (this file). No commits.
