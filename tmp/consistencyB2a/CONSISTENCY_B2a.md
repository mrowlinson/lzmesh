# CONSISTENCY_B2a — black-box findings cross-check (8th)
Style: terse fragments, numbers first. Depth MAX.
Wall: clean-room; LZMESH docs via read_file offset+limit only; no search LZMESH docs; no writes LZMESH.
Scratch: /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/consistencyB2a/

## File 1/9: tmp/apiedge/APIEDGE.md — PRESENT
- enc scratch: e00=323468 e01=1372044 e05=1388428 e09=8728460; dec all=65536
- enc A4096=27 hash 1bdb8dfac8302feb hex 01..ff; B4096=79; R4096=4102 raw+6
- dec BlobA 27→4096 hash 914b441997857325 TAILDIRTY=0
- enc NULL rule: crash iff dstsize>0 (even srclen0); src NULL crash iff srclen>0
- dec NULL rule: dst NULL+big+srclen0 → 0 clean (≠enc); src NULL+len>0+dst0 →0 clean (≠enc)
- empty: enc→1B ff iff dst≥1 else 0, selector-independent; dec→0 always
- dst0: always 0 clean 11/11
- scratch NULL vs explicit: identical 4/4
- exact ladders: enc A 27/0/27 B 79/0/79 R 4102/0/4102; dec 4096/4095/4096 prefix
- overlap: enc in-place safe identical; dec overlap →0 fail-closed
- unaligned: 7/7 identical
- enc too-small staging: 9→header 00..; 11; 16; 26 tag01; ≥27 success; stages 9/+2/+5/+10/+1
- dec garbage: 100/100 0 large dst; 7 dirty raw-tagged msb0; tiny dst false-success
- selector: dec ignored 4096 all; enc B8192 e00=4680 e01=78 e05=79 e09=79; e01 beats e05 by 1B anomaly; e05==e09 identical
- unresolved: 1B cause; R-4101 bytes; overlap far; garbage thresholds; scratch wrong-size; SIGBUS; multi-block; threads

## File 2/9: tmp/lazy2/LAZY.md — PRESENT
- A*100 COMP 22B tok1 len1 lit1 dist0; 1+99=100 rep0 run
- n0 random100 RAW 106 =100+5+1 overhead +6
- backward k 0-10: lit_run 79-k mlen 50+k full-k exploited NO cap7 in direct-find path
- long 38/39/40/41 BLOCKED OPEN no data
- defer: 3vs30 YES (fresh-fresh, fresh-rep0, +2rep0); 8/9vs30 NO greedy; threshold between OPEN
- +2 rep0 considered confirmed; +2 hashed OPEN
- L9 same as L5 on lazyB (search depth not cause)
- fresh 3-8 taken mid-input w/ 9B lookahead; isolated 6/7/8 near end NOT taken; 9 = remaining-gate not length floor (REFUTES never-fresh<9)
- dummy L2 rep0 terminator clamped 0 output
- rep fast-path immediate: rep1 L4 taken despite p+1 L30; no lazy for rep
- OPEN: collision-forced ext; immediate-take; fresh immediate; +2 hashed; defer formula

## File 3/9: tmp/recentx/RECENTX.md — PRESENT
- ~40 encodes walk exact; shapes [R][C][C,C][C,R][C,R,C][C,R,R]; base[:9836] persist; run21 RAW run22 COMP threshold
- decoder init {1,1,1,1} PROVEN 4/4 forge rep0-3 tok07/0F/17/1F
- encoder init 0..2 PROVEN: D1→rep0; D2-8→new dists01-07; 2nd D1→rep1; 3rd→rep2; 4th D1→NEW not rep3 (avoids rep3)
- MTF decoder PROVEN: sel0 no-op; sel4 shifts4; sel4 drops[3]; intermediate I1-I4 4/4
- encoder MTF: same-D rep0; depth1 rep1; depth2 rep2; depth3 ALL NEW (no rep3); evict ambiguous
- rep3 sweep: E05 200 trials new878 rep050 rep151 rep271 rep30; E01 60 new371 rep08 rep30; E09 60 new312 rep226 rep033 rep118 rep30; enc uses 0..2 only; L1 only rep0
- consumption: #new==dc all 20+ cases
- cross-block persist PROVEN decoder + encoder chain mix1 b1 rep1→d2 roundtrip 20400
- raw restore PROVEN decoder (d2 untouched); encoder triple exists but b2 always new 7/7; save/restore inferred
- unresolved U1 init3 enc; U2 3vs4 slots; U3 rep-across-raw enc; U4 HUFFMAN rep3

## File 4/9: tmp/minmatch/MINMATCH.md — PRESENT
- walk exact 400+ streams; scratch 65536/1388428 matches 03; deterministic True
- E05 D512: step L3 decision; break-even L8 gain0; gain>0 L9; L3-7 taken despite -5..-1; no step14; stalls fresh L33 rep L9
- multi-seed L3/4/5 19/20; L8/9 20/20; miss=eviction gap-dependent
- near D10-48 min3; floor3 D<=512
- rep0 min2 near (tok c0 non-terminator, roundtrip ok); rep1 min4 (1 seed); rep0 E01 identical
- far rep0 D4096 L2-4 miss L5+ truncated = eviction
- levels D512: E00 no matches; E01 step6 stable 6/6; E05 step3; E09=E05; toks same shape → finder/rule not grammar
- dist tiers E05/E09 fresh: L3<4K(4095/4096) L4<64K L5<1M L6+<=window; RULE D<16^L dist_bits<=4L; E01 L>=6 full window; E00 none
- random-gap effective: D64-512:3 D1024:5 D2048:9 D4096:~15-16 D8192:~32-40 fuzzy = eviction noise
- S3.9b format min2 CONFIRMED+EXTENDED (terminator dummy+2 + real rep0 L2); S3.9c enc min9 REFUTED; 9=gain break-even; hashes-8B false
- unresolved: rep0 far clean; rep1=4 1seed rep2/3; E01 hash; window >20M; 14-step text; eviction model; lazy interplay

## File 5/9: tmp/hashword/HASHWORD.md — PRESENT
- 0B→ff 1B; 16A RAW22 21A RAW27 22A COMP23 threshold 21/22; 100+ encodes walk exact
- lattice P32 D32: k1-3 miss k4-12 hit → width3 (pos1-3 matter, 4+ not)
- P9 pairs: exact hit; p1-3 miss p4-9 hit; suffix never rem<9; → hash3 + lookahead9
- fresh middle rem≥33: L1 miss L2 miss (3rd differ) L2+GAP hit L3 hit (4th differ) L4/8 lose-but-taken L9 win → min3
- fresh rem sweep L4: rem8 miss rem9 hit rem10/14 hit → lookahead exactly9
- fresh end rem=L: L4/8 miss L9 hit → end thresh = rem not L
- rep end rem=L D32: L2-8 miss (L8 would win -8 yet reject) L9/12 hit
- rep middle rem≥33: L1 miss L2 hit … L8/L9 hit → rep min2 format min
- rep rem sweep L4: rem8 miss rem9 hit → rep lookahead9 parser not hasher (memcmp)
- S3.9c: 8B REFUTED sole width3; 9B lookahead CONFIRMED both; never-fresh<9 REFUTED; min9 emergent at-end
- unresolved: other 2 hashes; cost model/lazy; k24-29 RAW anomaly; HUFF thresh; levels; D>32 eviction

## File 6/9: tmp/suffixlane/SUFFIXLANE.md — PRESENT
- 71 streams walk exact; sum==len; 58/58 C1-C12; cursor0; ib==floor(log2(maxlane))+1 47/47 unique; ib {1,2,10}; spare 6-25 never<5; 11 empty
- scratch 65536/1388428 match S1.6
- S3.5b suf→lane i%8 CONFIRMED: 30+ lane0; M1 dc2; M1b; M2 dc8 8/8; M3 dc9 suf8→lane0 0x75; M4 dc19 lens2,2,2,1,1,1,1,1 no discont16; M5 dc46 exact; counter-model Kraft refuted
- S3.6b separate suffix pass CONFIRMED inferred: nosym bit0; HUFF layout; interleaved refuted; 11/11 replay exact
- suffix LSB-first low bits v>>3 CONFIRMED: d100→0d d1000→7d d5000→71 02 d8185→00 04 d32761→00 10 d1048569→00 00 02 d16777209→00 00 20
- reader formula CONFIRMED sb0-21 d2-16777209 boundaries 2^k-7 k3-24; d1→rep init1111; d_recon==d
- writer S3.11a/S5.6b REFUTED: lane holds FULL v>>3 sb+1 bits trunc ceil(sb/8); 14/14 bit sb SET; d2041 [00] d524281 [00 00]; M3 0x75 overwrite not OR 0x7d spec 0x35; rule field sb+1 advance sb flush ceil; reader NONE; byte-identity MUST reproduce
- batch16 continuity CONFIRMED numbers UNPROVEN; ≤57 bound holds 42≤57
- side: mode rules match; terminator overhang2 clamp block; step-4 fallback ≥524281 rand+1→raw; grammar/MTF replay exact
- unresolved U1 16/40; U2 sym pad; U3 ib3-9,11-23 bound23; U4 sb≥22 d>16M; U5 res/mode3-7; U6 quirk cause; U7 parser small-D

## File 7/9: tmp/simparity/PARITY.md — PRESENT
- 25/25 byte-identical E05 host==sim 0 divergences HOLDS-ON-BOTH
- builds: host mac28 83 imgs; sim iOS27 24A434 48 imgs; both dec65536 enc1388428; E00/E01/E05/E09 accepted
- corpus 00-24: empty1 ff; 1B7; 2B8; 21B27 stored; 22B23 comp; 1K run27; per2 29 per3 30 per4 32 per8 36 per16 49 per64 97; 4K text281; bin289; rand4102 raw; alpha2 797 alpha4 1432; zeros27; sparse83; 10K 9K 703; 16K10224 32K23884 64K50911 100K79456 200K162073
- selector E00/E01/E09 x05/12/14: 9/9 identical; cross-decode 18/18; E01 260 < E05/E09 281 non-monotonic
- decoder cross 100/100 + RT 25/25
- degenerates exact hex; thresh 21 stored 22 comp; determinism 25/25 both; walk 50/50 multi 2/3/3/5 identical; case14 single raw
- closes CR-035; logs this dir

## File 8/9: tmp/palparity/PALPARITY.md — PRESENT
- legs: 27.0 host 26A428; 26.5 sim 23F77 palparity-265; 26.5 dylib 961088B sha5b66.. f54e nm621 ctrl1 Pal11 Msh0; 27 sim cache-only not extracted
- accepts raw 0xE05 both; selector set identical 16/16 E00,E01,E05,E09
- delta table 23 rows: 1-22 IDENTICAL; D1 zlib ds +144; D2 LZRAVEN absent 26.5; Pal/Msh ZERO delta
- corpus 23 c00-c22: empty1; 1B7; 2B8; run21 27 raw; run22 23 comp; run1k27; run64k27; text68 74 raw; text64k116 f0002; rand1k1030 raw; rand64k65542 raw; perAB29; per4 32; zeros27; dupdist8252 f0208; text256k116; alpha16k5264 f0412; per64 160; run16M27; text1M116; rand256k262150 raw; mixed192k65681 3blk; matchfar1M1048704 19blk; 23/23 IDENTICAL 2920706B zero diff
- footers flags 0000 0002 0009 0049 0090 0200 0208 0412; c18 27B 16MiB
- reserved: flags15:12 IGNORED 5/5 RAW/REPEAT+HUFF; mode3-7 reject 20/20+4/4; ds bit31 reject; tok0 reject
- decsel: E05 under E00/E01/E05/E09 ok; 0x100/0x0 →0
- side: S4.7a zlib false-accept NOT repro c08 0 both; LZ4 0x402 enc0 both; lzma 0x501 zlib-fam
- inference rename-only strong; unresolved: sim27 leg; Msh symbols; rep_distance bytes; multi-raw split; S4.7a shape; D1 cause

## File 9/9: tmp/tiebreak/TIEBREAK.md — PRESENT
- walk all MATCH; scratch 65536/1388428; 21 RAW27 22 COMP23 flags0049 tok1 len1 lit1 dis0 EMPTY; small COMP readable; p2-8 sym p-1 EMPTY; p9,10,12,16,20,24 syms 08,09,0B,0F,0B,0F sb1; same-sym 0x0B lattice
- suffix widths s+1 bits s≥1 0 bits s0; S3.11a FALSE; decoder read OPEN; terminator len2 rep0 overrun2 clamp (clause absent PartA 1-1001)
- two-new tie L25 D26/D25 sym10 s2 vs D51 sym12 s2 n77→58B tok2 len1 lit27 dis2 t1 lit0 m25 new sym10 NEAR; far+1 ignored; far+26 ignored→T2; L27 NEAR; 10 iters +5 xproc identical; verdict NO TIE single slot most-recent only
- lazy p-vs-p+1: TieA s1 M0 9 D21 vs M1 10 D12 →M0; TieB 10v11→M0; TieC s2 M0 9 D34 vs M1 10 D25→M0; ctrl M1+1→M1 lazy; ctrl M0 better→M0; 10 iters +5 xproc identical; verdict tie→CURRENT strictly-greater skips; first-found WINS over smallest-D/most-recent 3/3
- match-vs-lit: D12 L5,6 NOT L7+ TAKEN thresh7; D8 L5/6 NOT L7 TAKEN thresh7 rule-based; D40 thresh7; D200 L6 NOT L7,8 TAKEN thresh7; D1000 L7 TAKEN L6 NOT BUT accidental len3 new D672 TAKEN anomaly OPEN; verdict L≥7/L≤6 s0-s4 CONTRADICTS S3.9c min9; hash ≤7B/multi
- lattice same-sb buckets s1:9-24 s2:25-56; same-pos moot; p-vs-p+1 same-sb tie→CURRENT 3/3
- rules R-TB1 single slot; R-TB2 tie→stay; R-TB3 L≥7/s0-s4; R-TB4 terminator clamp; R-TB5 sb+1 s≥1 LSB-first (enc; dec OPEN)
- unresolved U1 D1000 len3; U2 dec read width; U3 rep ties impossible; U4 hash len; U5 min9 vs min7 level sweep needed

## Cross-check — 25 shared claims (9/9 present, 0 skipped)

C1 scratch sizes — AGREE 6/6
- APIEDGE: enc 323468/1372044/1388428/8728460 dec 65536 all
- MINMATCH: 65536/1388428 matches 03
- SUFFIXLANE: 65536/1388428 match S1.6
- PARITY: both builds 65536/1388428
- PALPARITY: enc 4 same dec 65536
- TIEBREAK: 65536/1388428
- verdict AGREE exact all.

C2 empty enc 1B ff — AGREE 4/4
- APIEDGE: 1B ff hash af64724c8602eb6e iff dst≥1 else 0 selector-indep
- HASHWORD: 0B→ff 1B
- PARITY: 00 IN0 ENC1 sha a8100ae6… (ff)
- PALPARITY: c00 0→1 fnv af64724c8602eb6e END-only
- APIEDGE fnv == PALPARITY fnv exact. AGREE.

C3 threshold 21 RAW27 /22 COMP23 — AGREE 5/5
- RECENTX: run21 RAW run22 COMP (no sizes)
- HASHWORD: 21→27 22→23
- PARITY: 21→27 stored 22→23 comp tag 0x00/0x01
- PALPARITY: c03 21→27 raw c04 22→23 comp
- TIEBREAK: 21→27 RAW 22→23 COMP flags0049 tok1 len1 lit1 dis0 EMPTY
- sizes 27/23 identical 4/4; threshold 5/5. AGREE.

C4 raw overhead +6 — AGREE 5/5
- APIEDGE: R4096→4102 +6
- LAZY: n0 100→106 +6
- HASHWORD: 16→22 21→27 +6
- PARITY: 1→7 2→8 4096→4102 +6; hex 000100000041ff etc
- PALPARITY: 1→7 2→8 1024→1030 65536→65542 262144→262150 +6
- all +6 =5+u32+payload+END. AGREE.

C5 long runs →27B — AGREE 3/3
- APIEDGE: A4096 27 hash 1bdb8dfac8302feb
- PARITY: 1K run 27 sha a932…; 4K zeros 27
- PALPARITY: run1k 27 run64k 27 run16M 27 zeros4k 27
- 27B single-comp shape stable 1K–16M. AGREE.

C6 selector E01<E05 + E05==E09 — AGREE 3/3
- APIEDGE: B8192 E01 78 E05 79 E09 79; B64K/256K same; E05==E09 hash-identical; monotonic FAIL
- PARITY: case12 E01 260 E05 281 E09 281; 05/14 E05==E09; non-monotonic noted
- PALPARITY: c08 E00 37716 E01 107 E05 116 E09 116; E05==E09
- direction E01<E05 all 3; magnitudes 1B/21B/9B differ (pattern-dependent, not conflict). E05==E09 3/3. AGREE.

C7 decoder selector ignored — AGREE 3/3
- APIEDGE: BlobA→4096 E00/E01/E05/E09 hash 914b… all
- PALPARITY: E05 payload under E00/E01/E05/E09 65536 ok x4; 0x100/0x0→0
- PARITY: decode always E05 100/100 cross + RT 25/25
- AGREE inside E-family ignored; outside →0.

C8 determinism — AGREE 4/4
- MINMATCH: True
- PARITY: host 25/25 sim 25/25 table-vs-file
- PALPARITY: rerun byte-identical both legs
- TIEBREAK: 10 iters +5 xproc identical ties/thresh
- AGREE.

C9 walk exact sum==len END-final trail0 — AGREE 8/8
- LAZY: bytecursor OK sum100 trail0 + all rows
- RECENTX: ~40 exact
- MINMATCH: 400+ exact
- HASHWORD: 100+ N0-313 exact
- SUFFIXLANE: 71/71 exact C1-C12 58/58 cursor0
- PARITY: 50/50 OK multi 2/3/3/5 identical
- PALPARITY: 23/23 exact
- TIEBREAK: all MATCH
- AGREE.

C10 recent init {1,1,1,1} — AGREE 2/2
- RECENTX: decoder forge rep0-3 tok07/0F/17/1F ret15 MATCH 4/4 PROVEN; encoder 0..2 PROVEN 3 covered-by-decoder
- SUFFIXLANE: d1→rep dc0 never-new consistent init1111
- AGREE (1 PROVEN +1 consistent).

C11 MTF sel0 no-op shift4 drop[3] — AGREE 2/2
- RECENTX: decoder sel0 no-op (2 proofs) sel4 shifts4 4/4 drops[3] 4/4 I1-I4 4/4; encoder rep0/1/2 PROVEN rep3 0/1400+
- SUFFIXLANE: grammar/escapes/MTF/first-byte replay exact 11/11 (corroboration)
- AGREE no conflict.

C12 lazy gain-sensitive tie→current — AGREE 2/2
- LAZY: 3vs30 YES defer (fresh-fresh fresh-rep0 +2rep0); 8/9vs30 NO greedy; threshold between OPEN; rep immediate; L9==L5
- TIEBREAK: 9v10 tie→M0 10v11→M0 s2 9v10→M0; M1+1→M1 lazy; strictly-greater skips; first-found WINS 3/3 D1<D0 forced
- both gain-sensitive; tie→stay; rep/single-slot insensitivity = absence not bias. AGREE (different regimes, same rule shape).

C13 fresh min — CONFLICT 3-vs-1
- LAZY: 3-8 taken mid-input rem≥9; 6/7/8 end NOT (rem<9); 9=rem-gate REFUTES never<9
- MINMATCH: step3 E05/E09 D512 19/20 L3/4/5 20/20 L8/9; E01 step6 6/6; floor3 D≤512; 9=gain break-even
- HASHWORD: min3 middle (L3 hit 4th-differ; L2 miss 3rd-differ; L2+GAP hit); rem8 miss rem9 hit L4; end L4/8 miss L9 hit
- TIEBREAK: L≥7 take L≤6 skip s0-s4 D8/12/40/200; rule-based (cheapest s0 same); CONTRADICTS S3.9c min9
- verdict CONFLICT magnitude 4B (3 vs 7).
- candidate: TIEBREAK layout A*100+F0(10)+P(L)+F1(D-L)+P+S(2) gives rem=L+2 at match start; thresh L≥7 ⇔ rem≥9 exactly. Rem-gate artifact, not min rule. Supports: TIEBREAK U1 accidental len3 D672 TAKEN contradicts own 7; MINMATCH TAIL32 + HASHWORD GAP32/TAIL32 ensure rem≥33 (gate open); LAZY rem≥9 gate same. Retest TIEBREAK with TAIL≥32 predicts step drops 7→3. OPEN until rerun.

C14 rep0 min2 format-min — AGREE 5/5
- MINMATCH: L2 hit 07ffc0c0 non-terminator roundtrip ok; E01 identical; gain L2:0 L3:+1
- HASHWORD: middle L1 miss L2 hit c0; end L2-8 miss (rem<9) L9 hit; rem8 miss rem9 hit
- LAZY: dummy L2 rep0 clamped 0; t0 rep0 L99
- TIEBREAK: terminator len2 rep0 overrun2 clamp
- SUFFIXLANE: terminator len2 rep0 overhang2 13319→13317 clamp
- AGREE min2 + rem9 gate both paths.

C15 rep1 min4 — AGREE 2/2
- MINMATCH: L2,3 miss L4 hit tok0a rep1 len4 D512-16K; D512 L3 hit as FRESH not rep1 (1 seed)
- LAZY: lazyC rep1 L4 at100 taken despite p+1 L30 (immediate)
- AGREE L4; strength weak (1 seed +1 case).

C16 lookahead9 rem-gate — AGREE 3/3 (+1 complementary)
- LAZY: 9 = remaining-gate (8-vs-9 contrast +7/8 mid-taken)
- HASHWORD: fresh L4 rem8 miss/9 hit; rep L4 rem8 miss/9 hit; parser not hasher (memcmp)
- TIEBREAK: thresh7 with S2 tail ⇔ rem9; U1 len3 contradicts length-floor (supports rem-gate)
- MINMATCH: 9 = gain break-even (different dimension: L gain, not rem); TAIL32 gate-open so rem untested; "false as stated" = length-floor, not rem-gate
- AGREE complementary (gain + rem both 9).

C17 gain break-even L8=0 L9=+1 — AGREE 2/2
- MINMATCH: D512 L3 -5 … L8 0 L9 +1 flat 581; L33 stall (5-bit esc) rep L9 stall (3-bit esc)
- HASHWORD: middle L=3 loses +5 taken; P9 p8 ties 43 p9 wins -1; L8 loses L9 wins
- AGREE break-even ~8/9 fresh overhead.

C18 hash width3 multi-hash — AGREE 3/3
- HASHWORD: exactly 3 (k1-3 miss k4-12 hit; L3 hit 4th-differ; L2 miss 3rd-differ); 8B REFUTED sole; other 2 hashes OPEN
- MINMATCH: multi-hash 3B+longer; E01 longer-only/no-short; E00 none; eviction gaps
- TIEBREAK: ≤7B or multi-hash (L7 taken 8th-differ); 8B insufficient alone; three-hashes untested
- AGREE 3B present; 8B-sole REFUTED 3/3.

C19 suffix→lane i%8 — AGREE 2/2
- SUFFIXLANE: CONFIRMED 30+ lane0 M1/M1b M2 8/8 M3 suf8→lane0 M4 dc19 no-discont16 M5 dc46 exact; Kraft refutes global-continuation
- TIEBREAK: lanes 04 04 confirm D26+D25 (not D51); same-sym 0x0B lattice (d12 suf0 vs d20 suf1 payload 02 vs 03)
- AGREE values consistent.

C20 suffix writer sb+1 LSB-first S3.11a-REFUTED — AGREE 2/2
- SUFFIXLANE: FULL v>>3 sb+1 bits trunc ceil(sb/8) 14/14 bit-sb SET; d2041 [00] d524281 [00 00]; M3 0x75 overwrite (OR→0x7d spec→0x35); field sb+1 advance sb flush ceil; LSB-first LE; reader NONE
- TIEBREAK: s≥1 sb+1 bits (s1 02/03 2b s2 04 3b) s0 0b; LSB-first; S3.11a FALSE; decoder OPEN (single-dist passes either way)
- AGREE encoder quirk identical; decoder: SUFFIXLANE multi-dist replays (M4/M5/dc2655) prove sb-read, supersedes TIEBREAK OPEN (OPEN≠refute). No value conflict.

C21 distance reader S3.11 — AGREE 2/2
- SUFFIXLANE: sym=(sb<<3)|low3 d=(8<<sb)+low3+8*suf-7 CONFIRMED sb0-21 d2-16777209 2^k-7 k3-24
- TIEBREAK: p2-8 sym p-1 EMPTY; p9/10/12/16/20/24 syms 08/09/0B/0F/0B/0F sb1; s1:9-24 s2:25-56 buckets
- AGREE.

C22 terminator overhang2 clamp — AGREE 5/5
- LAZY: dummy L2 clamped 0 output 1+64+50+26=141==decoded
- MINMATCH: c0 every multi-tok block dummy+2 replay overshoot exactly2 decode exact roundtrip ok
- SUFFIXLANE: alpha4 blk1 0xc0 run6+len2 overhang 13319→13317 clamp block (S4.4b needs per-block clamp)
- TIEBREAK: t lit2/1+m2 rep0 overrun e.g. ds79 written81 decode OK clamp (absent PartA 1-1001)
- HASHWORD: c0 lit18 rep0 2 trunc (end misses)
- AGREE 2B overrun + clamp.

C23 parity HOLDS + rename-only — AGREE 2/2
- PARITY: 25/25 E05 host==sim27 0 divergences; 9/9 selector; 100/100 cross +18/18; closes CR-035
- PALPARITY: 23/23 E05 host27==sim26.5 0 in-codec diffs 2.9MB; D1 zlib +144 D2 LZRAVEN absent out-of-codec; rename-only strong
- different legs, same stability. AGREE.

C24 1K perAB→29B — AGREE 2/2
- PARITY: 06 1K per2 29 sha a533…
- PALPARITY: c11 1K perAB 29 fullhex
- AGREE exact.

C25 1B→7B 2B→8B — AGREE 2/2
- PARITY: 01 7 sha1235… 02 8 shad87b… hex 000100000041ff /00020000004142ff
- PALPARITY: c01 1→7 fnv9bd2… c02 2→8 fnv40b8… 1 raw each
- AGREE exact.

## Single-source (no cross-check; not counted in CLAIMS)
- API NULL/overlap/unaligned/garbage/staging: APIEDGE only (§2-3/8-11). Values: enc dst-NULL+big→SIGSEGV even srclen0; dec dst-NULL+big+srclen0→0; enc src-NULL+len>0+dst0→CRASH vs dec→0; overlap enc-safe dec-0; unaligned 7/7 identical; staging 9/11/16/26/27 tag00→01; garbage 100/100 0 7-dirty msb-split tiny-dst false-success.
- Dist tiers D<16^L L3<4K L4<64K L5<1M L6+≤window: MINMATCH only (E05/E09; E01 L≥6 full; E00 none). Others consistent (LAZY D≤70 taken; TIEBREAK D≤1000 L7 taken expects hit under L≥6 full-window; SUFFIXLANE d≤16M reader) but no tier sweep.
- ib formula floor(log2(maxlane))+1 ib{1,2,10} spare6-25: SUFFIXLANE only.
- Batch 16/40 numbers UNPROVEN (continuity CONFIRMED): SUFFIXLANE only.
- Single-slot same-pos (far+26 ignored): TIEBREAK only (R-TB1).
- Rep3-avoidance 0/1400+ L1-only-rep0: RECENTX only.
- Raw-restore encoder rep-across-raw: RECENTX decoder PROVEN encoder inferred (7 suffixes b2 always new).
- Reserved bits/modes/decoded-bit31/tok0: PALPARITY only (flags15:12 ignored 5/5; mode3-7 reject 20/20+4/4; bit31 reject; tok0 reject).
- Error TRUNC/BADTAG/SHORTCAP/FOREIGN/CORRUPT/FORGED: PALPARITY only (8/5/6/8/3/6 cases identical both legs).

## Unresolved (blocks full closure)
- U-C13: TIEBREAK thresh7 vs 3-file min3. Needs TIEBREAK retest with TAIL≥32 (rem≥9 open) + structured no-random D1000 len3 confirm (U1). Predicts 7→3.
- U-dec-read: TIEBREAK U2 OPEN vs SUFFIXLANE sb-read PROVEN. Needs TIEBREAK 33+ same-sym REPEAT test to confirm independently (SUFFIXLANE M4/M5/dc2655 already prove; low priority).
- U-defer-formula: LAZY threshold between 3 and 8 vs L30; TIEBREAK strictly-greater. Needs p-length sweep (4/5/6/7 vs 30) + cost-model (HASHWORD greedy losing +5 taken).
- U-rep1: min4 1 seed (MINMATCH) +1 case (LAZY). Needs multi-seed + rep2/3 minima.
- U-hash-other2: HASHWORD 3B proven, other two widths/counts unknown; 8B redundant-not-ruled-out. Needs collision/eviction tests.
- U-tiers: MINMATCH D<16^L 4 boundaries 2-5 seeds; window >20M (L40@20M hit); text-corpus 14-step untested; eviction quantitative model missing.
- U-batch: 16/40 numbers no static mark (SUFFIXLANE U1).
- U-ib: {3-9,11-23} unobserved bound23 untested (SUFFIXLANE U3); sb≥22 d>16M untested (U4).
- U-api: APIEDGE R-4101 bytes undumped; overlap far; garbage thresholds 16-64K; scratch wrong-size; multi-block ladders; threads.
- U-parity: sim27 leg (PALPARITY); Msh symbols/tables; rep_distance bytes Pal-vs-Msh; multi-raw split 16385/32768/62448 sweep; S4.7a false-accept shape; D1 +144 cause.

Evidence: CLAIMS=25 CONFLICTS=1 [C13] SKIPPED=none

