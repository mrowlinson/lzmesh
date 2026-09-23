# CEILINGSRC4 — encoder-side probe: ENCODER vs 65536 scratch budget

Wall: KICKOFF o1/l500; 03 o1/l2000(full 1200, 1 window); 02 o1/l500+o501/l501 (1-1001 ONLY);
10 o133/l166 ONCE closed; sibling CEILINGSRC3 o1/l500 (full 58). No search/grep LZMESH docs.
No other reads. Writes tmp/ceilingsrc4/ only. No commits.
Target: host dyld-cache /usr/lib/libcompression.dylib arm64e via own dlopen harness only
(dlopen OK, enc=0x1963549d8 dec=0x1963095a4). Black-box compression_encode/decode_buffer.
enc_scratch(0xE05)=1388428 dec_scratch=65536. macOS 27.0 26A428 arm64.
Q: does APPLE ENCODER ever emit block with decoder-budget tot>65536?
Formula (from CEILINGSRC3): REJECT iff r32up(4dc)+r32up(dc)+r32up(lc)+r32up(litc)+r32up(tc)+2576>65536.
r32up(0)=0 else round32up. Counts from footer (token dump for RAW/REPEAT blocks in tokdumps.log).

## (a) long-literal feeds: pure-random 60K/62K/64K/70K/100K
All: single RAW + FF. out=in+6. No COMP. No splits. Budget N/A (no footer).
- 60K: RAW ds61440 blen61445. 62K: ds63488. 64K: ds65536. 70K: ds71680. 100K: ds102400.
Decode: all ACCEPT ret==ds. Roundtrip OK 5/5.
Verdict: incompressible collapses to whole-input RAW (2nd-level fallback). No COMP, nothing near edge.

## (b) long-match feeds: 100K zeros / period-8
Single COMP each. Single huge match. Tiny budgets.
- zeros: COMP ds102400 bo16 fo16 blen26 flags0x0009 m1/1/0/0 tc1 lc5 litc1 dc0.
  tok0=0x07 R0 L102399 rep0. tot=2672 (0+0+32+32+32+2576). ACCEPT ret102400.
- per8: COMP ds102400 bo25 fo25 blen35 flags0x0208 m0/1/0/1 tc1 lc6 litc8 dc1.
  tok0=0xff R7 L102392 new_dist. tot=2736. ACCEPT ret102400.
Verdict: single-token blocks, far under. No splits (sum 7/20 vs budget 16384).

## (c) adversarial: 62816+ literal run + tail match
c_adv rand[N]+rand[0:16], N=62816/62817/62880/62881/64000/70000: ALL single RAW+FF.
out=in+6. L16 tail match gain < block overhead → 2nd-level fallback. ACCEPT 6/6.
c_adv L9 N62816: single RAW. Same.
c_adv N62816 L100: KEPT splits! RAW ds16385 + RAW ds32768 + COMP ds13763
(COMP: tc1 lc6 litc13673 dc1 tot16400; tok R13673 L90). out62870<in62916 (saved46). ACCEPT.
c_adv N70000 L100: single RAW ds70100 (collapsed; last-block COMP wouldn't pay). ACCEPT.
e_adv long-tail (N50-62K L1-8K): ALL 3-block RAW+RAW+COMP. b0 RAW16385 b1 RAW32768
(budget-exact) + final COMP tot 3568-15600 (litc 850-12889, single tok). ACCEPT 6/6.
e_2seg (2seg 64K): RAW16385 + COMP ds34748 (tc2 lc15 litc32752 dc1 sum32774 tot35472,
tok0 R13619 L1996 new, tok1 R19133 L2 TERMINATOR rep0; ds=sum-2!) + COMP ds12867
(tc1 lc10 litc10885 dc0 tot13552, tok R10885 L1982). ACCEPT.
f_3seg (96K): RAW16385 + same COMP34748 + COMP ds44867 (tc2 lc20 litc40991 dc0 tot43632,
tok0 R10885 L1982 tok1 R30106 L1894, final no terminator). ACCEPT.
Max-litc COMP anywhere: f_alph96 b2/b3 litc62448/62435 tot65104/65168 (HUFFMAN lit).
Encoder NEVER emits litc>=62880: litc<=sum<=62455 structurally (budget cap+7).
Verdict: adversarial shapes either collapse to RAW or split at budget points; final COMP
fragments small. Closest approach via Huffman-lit blocks, still margin 368+. ACCEPT all.

## Split rule (measured black-box, 77 non-final COMP + RAW splits)
budgets: b0=16384 b1=32768 b2+=62448 (0x4000 dbl cap 0xf3f0).
cost sum=tc+lc+litc+5dc. Non-final COMP: sum-budget in [-2,+7] (77/77).
dist: -2:3 -1:3 0:11 1:6 2:8 3:7 4:12 5:11 6:13 7:3. Max overshoot +7.
RAW splits: ds=16385(b0, +1 first-byte)/32768(b1) exact when matchless.
Final blocks: partial (end of input). Single-RAW collapse when total>input.
Terminator: non-final COMP ends L2 rep0 token; ds EXCLUDES its 2B (overlap next block).
e_2seg b1 ds34748=sum34750-2. Final blocks: no terminator (f_3seg b2 ds=sum exact).
Prefix-causal: alph4 100k/200k first17130B IDENT; alph16 first16825B IDENT. Determ: re-enc IDENT.
Levels 0/1/9 same input: splits differ (lv0 16385/32768/53247 lit-only; lv9 ~lv5) but ALL tots ok
(lv0 max55888 lv1 max56112 lv9 max65104). Budget rule level-independent.

## (d) verdict
ENCODER BUDGET-AWARE with STRUCTURAL MARGIN. 115 COMP blocks (105 @0xE05 + 10 lv0/1/9),
ZERO tot>65536. Max tot 65168 (f_alph96 b3 tc3 lc11 litc62435 dc1) margin 368.
Top: 65168/65136/65136. Bound: sum<=62455 (+7) + round<=155 + 2576 => <=65186, margin>=350.
Unrounded margin>=506 (62455 vs 62960). Overshoot bounded: position-stop forces terminator,
terminator cost ~6. Decoder edge (litc 62816/62880) UNREACHABLE: needs sum>=62822>62455.
NOT decoder-only gate. But DECODER MUST KEEP 65536 gate (foreign/hand blocks can exceed).
Decode: 44/44 ACCEPT (41 @0xE05 + 3 levels), 0 MISMATCH.
Port-harness MUSTs:
- MUST split encoder blocks at same points for byte-identity (causal prefix fn + budget).
  Different splits = valid but NOT Apple bytes; byte-gate fails.
- MUST port: budget 16384>32768>62448; token cost lit+lc+1 (+5 new_dist);
  position-stop + L2-rep0 terminator (ds excludes 2B); per-block raw fallback (COMP>=raw);
  whole-input raw fallback (total>input).
- MUST verify per block: walk sums, tot<=65536, roundtrip, prefix-identity, determinism.
- MUST keep decoder REJECT gate at 65536 independent of encoder margin.

## Evidence lines (tot per COMP block; sums.log has all 105)
b_zeros 2672 b_per8 2736 | c_L100 16400 | e_adv 3568/8592/13584/13584/15600/15600
e_2seg 35472/13552 f_3seg 35472/43632 | d_alph4 19024/35408/40464..65072/61232
d_alph16 19024/35408/65072/63024..65136 | d_alph64 19024/35408/58960..65072
d_noise2 13872 d_per64 19056/16432 | f_alph96 19056/35408/65104/65168/33488
f_alph128 19056/35472/65104/65104/33424 f_alph192 19056/35408/65104/65104/33392
f_alph4_500k ..65104x3/65072x2/60848 f_alph16_500k ..65104x9/65136x3/36400
f_seed1-3 ..65104/65072/65136 f_text 19024/35440/65104/26576
lv0 19056/35408/55888 lv1 19056/35440/56112 lv9 19024/35440/65104/60112
OVER counts 0/0/0/0. Roundtrip 41/41 + 3/3 levels.

## Unresolved
- U1: Huffman-lane token dump (HUFFMAN blocks footer-only; R/L per token unverified there,
  counts+roundtrip only). RAW/REPEAT token sums verified exact (modulo terminator-2 rule).
- U2: S5.4.d raw-reject threshold (sum/16>0xf40) never observed firing (max sum 62454 < 62480);
  trigger shape (overshoot>=32) structurally elusive, untested.
- U3: terminator-2 decoder mechanics (how decoder skips L2 bytes) not probed; encoder-side only.
- U4: hash_bits size steps (OF-08) not hit (100k/200k same clamp); multi-MB prefix causality untested.
- U5: worst-rounding hunt capped at 65168; theoretical 65186 unreached (needs max waste x5 + max over).

## Files
probe.c probe (dlopen harness: enc/dec/walk) dltest.c gen.py gen2.py gen3.py run.sh run2.sh
tokdump.py sumcheck.py results.log results2.log results3.log sums.log tokdumps.log levels.log
run2.tee.log checkpoint_a/b/c.log checkpoint_sums.log CHECKPOINTS.log *.bin/*.lz/*.out
CEILINGSRC4.md (this file). No commits. No writes outside dir.
