### E01bounds evidence (E01BE)
Source: tmp/e01bounds/E01BOUNDS.md (Apple compression_encode_buffer 0xE00 vs 0xE01, black-box only). Scope: E00/E01 partition + chooser bounds. Terse.

#### CR-935 — design: pred-deck + harness + corpus
- Pred-deck PREDICT-00.md committed 2026-09-17T00:54:50Z BEFORE any probe ran. 63 cells + 10 sweeps.
- Harness own: e01bounds_probe.c (dlopen /usr/lib/libcompression.dylib), blockparse.py (container+footer+lane-index per 02/S2-S3), gen_inputs.py, run_all.py, analyze_fuzz.py, huff_peek.py (S3.8 lane0 peek). No other libs.
- Corpus: main 122 streams (61 files x E00+E01); fuzz 1000 streams; j3ext 133; inputs/ 694 files; outputs/ ~1500.
- Sweeps: J7 zeros R/C, J8 text R/C, Z259 len-ESC, J3/J4/J6 splits, J5 zeros-tail, J3ext text-tail, BR2 sparse, C-fuzz, THR-zone, anchors.
- Scratch own: enc E00=323468 E01=1372044 E05=1388428 E09=8728460, dec=65536 all. E01~E05 (match finder), E00 small (litonly).
- Decode/MOK: 122 x E05+E01+E00 = 366 match=1; fuzz 1000 x E05 = 1000 match=1; j3ext 133 x E05 = 133 match=1. Total 1499 + 6 reruns, 0 failures. One decoder across selectors.
- Determinism: F5-E00 + I4-E01 re-encode byte-identical (cmp); J8 n123(C)/n124(R) re-run stable (flicker deterministic, not noise).
- Huff peek (S3.8 lane0): single-H headers Kraft exact (F5-E01 lit meta max5 8 groups used64; E2/D2-E00 AB meta[1,1] 1 group used8; BR2n500-E01 lit H#0 same). Multi-H symbol decode NOT implemented (H#1+ approximate; no claim).
- Scorecard: hit A1-4 B1 B3-6 C1-4 D2-5 D8-9 E2-9 F1-8 G4 H1-4 I1-6 J1 J3-6 anchors J7 C-fuzz THR-zone. Misses each corrected (see CR-940).
- Wall: LZMESH docs allowed windows only; no doc search; no commits.

#### CR-936 — total partition: E00-L 891/891, E01-M 376/376, e01L empty
- E00 COMP: 891/891 litonly L (tok=1, dist=0, litc==D; 696/696 readable token bytes 0xC0).
- E01 COMP: 376/376 match-driven M (0 with litc==D). e01L (E01 litonly-shaped COMP) = EMPTY.
- Same content: E00 packs all bytes as HUFFMAN/REPEAT literals under one 0xC0; E01 keeps few RAW literals + matches.
- Pred said overlap; meas total partition. Counts alone (tok1/dist0) do NOT separate L vs M-rep0; need token byte + litc.

#### CR-937 — E01 sub-variants, all M
- M-rep0 (zeros n>=22): tok=1 dist=0 litc=1 token 0x07 (lit0 + rep0 len-ESC). Bytes IDENTICAL to E00 (23B n<=258/264, 27B above); shape differs (C0/litD vs 07/lit1).
- M-newdist-rawlit (period p n100+): lit RAW=p, tok=1 (0x7f p2: lit1+newdist+lenESC; 0xff p4+: both ESC+newdist), len 1-2B short / 5-6B long, dist=1 (symbol=period: 0x01->d2, 0x03->d4, 0x07->d8). Bitstream EMPTY iff suffix_bits=0 (p<=8); p16+ -> 5B (region5 ib1 payload1). THE E01-raw-literal shape.
- M-newdist-big (dup32k blk1): R16385 + C49151 (lit RAW16386, tok 0xff, len10 = 5B lit run16386 + 5B match len32765, dist 0x67 d32768 suffix0). E00 single-R 65542 vs E01 mixed 32814.
- M-text-H (text n>=~121): lit H114-154 (const 123B bitstream: lane lens [24,14,13,13,14,13,13]+14), tok RAW2-4, len RAW3-9, dist RAW2-4. Out const 154B n500..111601 (1C, D=n; only len u32 grows). 1M-text untested (predict same, OPEN).
- M-br2-wild (binary rand n>=60): tok14/68 dist9/63 len3; tok+dist HUFFMAN at n500 (flags 0x0412). E01>E00 (+31%/+51%: n100 51v67, n200 67v101, n500 104v157).
- e01U (RAW): random any n; text n<121 + flicker gaps 124-127; BR2 n<60; tiny n<=21; I4 blk0.

#### CR-938 — chooser: crisp +/-1B, content-dependent, ratio-driven
- Fresh-input U->C (single R vs 1C), E00 vs E01 same n:
- zeros: 21/22 both (27B R -> 23B C). Same bytes, diff shape.
- AB/period2: <=100 C both (n100 E00 51B / E01 25B). E01 M, E01<E00.
- period4/8/16 n100: C both (E00 67/79/91B; E01 M 28/32/45B). E01 bitstream 5B from p16 (suffix bit).
- period32/64 n100: E00 U (106B R); E01 C M (61/93B). E00-H-vs-U boundary alph16/32@n100; E01 M beats E00 U.
- text phase0: E00 126/127 (132B R -> 128B C); E01 120/121 C, flicker gap 124-127 R, 128 stable. E01 earlier + non-monotonic (E1).
- binary-rand2: E00 40/50 (46B R -> 44B C); E01 50/60 (56B R -> 58B C). E01 LATER; then E01>E00 always.
- random256: never (n+6 to 1M) both. U/U all n.
- S5.5 mapping (meas, 1267 COMP, no violation): c0->RAW seen; 1val->REPEAT seen; c<=10->RAW consistent (zero H substreams count<=10 anywhere); lit RAW16/32/64 (>10) prove test4 fires independently. Test3 vs test4 unseparated (header cost dominates tiny counts).
- Ratio rule: threshold = header amortization + alphabet (zeros 22B, BR2 50B, text 127B, p32n100 never). n alone predicts nothing.
- Inversion: E01>E00 on iid binary (match overhead on false matches; COMP emitted since COMP<RAW). E01 litc small -> RAW (period lit RAW=period; text lit H only 114+; BR2 lit H 26+).

#### CR-939 — estimator boundaries E1-E5 + fuzz +/-1
- E1 J8 flicker (E01 non-monotonic; E00 monotonic single step 126/127): text n120 R126, n121-123 C (122/123/123B), n124-127 R (130-133B), n128+ C stable (129B+). Deterministic re-run. Cause: match-dependent parse shifts COMP estimate across RAW line 3x. Byte-identity trap.
- E2 zeros-tail-13 anomaly (COMP despite COMP>RAW): J5 E00 tails D9-12 RAW, D13+ COMP 22B (D13 COMP22 vs RAW18; D17 equal-22 still COMP; pays D>=18). Fresh n13-21 same content RAW. Tail gate (12/13) != fresh gate (21/22). S5.3-step-3-as-stated contradicted 2 ways (fresh-21 RAW despite COMP23<RAW27: needs structural n>=22 floor; tail-13 COMP despite bigger). S5.3-step-4-as-stated contradicted (n22 total23>22 kept). Real rules involve n+6 + position; formula OPEN.
- E3 size inversion BR2: E01 COMP worse than E00 COMP yet emitted (COMP<RAW holds; cross-level never compared).
- E4 HUFF size jitter (kinds stable): E00 text dE=-1 at J3 16368/9+16382/3, J4 49133/4+49143/4 (+1B in, -1B out: table/length repack). Size-level only, no kind flicker (vs E1).
- E5 E01 single-block huge-D: zeros 1M -> 1C D=1048576 27B; text 111601 -> 1C 154B. E00 same 19C/3C (litc==D + u16/budget caps). E01 D unbounded by E00 budget. tok<0x4000 reachability OPEN (max tok68).
- Fuzz all crisp +/-1 except E1: zeros R/C 21/22 both (J7 exact); text E00 126/127, E01 120/121+gap (J8); BR2 E00 40/50, E01 50/60 (sparse-10); len 1B->5B E00 D258/259 (extra=D-4=255), E01 D264/265 (match extra=D-10=255) (Z259 exact); splits E00 16394/49162/111610 (+9: 16393 1C/16394 2C [16385+RAW9]; 49161 2C/49162 3C; 111609 3C/111610 4C); tail absorb remainder<=8, >=9 splits (all 3 splits + J5); zeros tail D12/13 (J5 exact); text tail D103/104 phase124 vs fresh-127 (J3ext 16488/89); E01 splits NONE anywhere (1C to 1M). Prefix-causal holds (leading blocks byte-identical across n).
- C8-43 text: all U both (P-c2 10/11 boundary untestable: no COMP in range).

#### CR-940 — ruled-out
- Overlap (pred): E00/E01 shapes overlap. Dead: total partition, e01L empty 0/376.
- P-a4 "~22" as general scale: dead. Holds single-value only; text 127, BR2 50, p32n100 never.
- P-b6 (E01<=E00): dead. BR2 inversion E01>E00 kept.
- P-c3-5 split points (+1): dead. Splits at +9 (16394/49162/111610), remainder<=8 absorbed.
- P-c6 D258 E01: dead. E01 len-ESC at D265 (match extra=D-10), E00 at D259 (extra=D-4).
- Fresh-21-RAW by size: dead. COMP23<RAW27 yet RAW -> structural n>=22 floor, not size comparison.
- S5.3-step-3/4 as-stated: contradicted (E2). Rewrite OPEN.
- Multi-decoder selectors: dead. One decoder across E00/E01/E05 (366/366 + 1000 + 133 match=1).
- Flicker-as-noise: dead. J8 re-run identical; deterministic estimator.
- E01 splits later-or-same: dead. E01 splits NONE anywhere to D=1M.

#### CR-941 — port-harness MUSTs (E01 + bounds)
- MUST decode E01 with GENERIC decoder (same grammar; 376/376 walk conformant).
- MUST separate E00-L vs E01-M-rep0 by token+litc (counts identical tok1/dist0, bytes identical; shapes differ). Tests: n22/n100/n4096 zeros E00-vs-E01 byte pairs.
- MUST implement E01 raw-lit match shapes: tok 0x7f/0xff 1-token + dist1 + lit RAW=period; suffix-bit 5B bitstream iff dist needs it (p>=16); I4 len10 5B+5B replay (lit16386+match32765).
- MUST replicate estimator quirks for byte-identity: J8 flicker n121-128 exact; tail-13-COMP (emit bigger form D13-17); fresh-21-RAW (hard floor); BR2 wild matches (E01>E00 kept); tail-absorb<=8; splits +9 (16394/49162/111610); text-tail-104 vs fresh-127 (content, not bug).
- MUST allow E01 single-block huge-D (D=1M, litc=1, fo=16; C6 fo<D only bound seen).
- MUST keep E00HUFF MUSTs (C15 round32, clamp/skip, silent-corrupt ACCEPT). Multi-token C15 still OPEN (E01 tok68 untested on cursor semantics).
- MAY skip E01 byte-identity (S5.9 non-parity encoder) but MUST NOT serve as reference gate then.
- OPEN carried: multi-H symbol decode (peek H#0 only); E01 tok/len 0x4000 caps; E01 1M-text (predict 1C 154B); E01 hash-step sizes (S5.7.d/OF-08); estimator exact formula; fresh-22 gate mechanism; S5.5-test3-vs-4 isolation; E01-vs-E05/E09 boundaries; inputs>1M; 2nd Apple build.
