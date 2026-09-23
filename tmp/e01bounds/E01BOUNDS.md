# E01BOUNDS — E00-huffman <-> E01-raw-literal boundaries
probe: Apple `compression_encode_buffer` selectors `0xE00` vs `0xE01`, black-box only.
harness: own `e01bounds_probe.c` (dlopen `/usr/lib/libcompression.dylib`), own
`blockparse.py` (container+footer+lane-index per 02/S2-S3), own `gen_inputs.py`,
`run_all.py`, `analyze_fuzz.py`, `huff_peek.py` (S3.8 lane0 peek). no other libs.
scratch: `enc(E00)=323468 enc(E01)=1372044 enc(E05)=1388428 enc(E09)=8728460 dec=65536 all`
(`scratch.log`). E01~E05 (match finder), E00 small (litonly). dec all 64K.
pred deck: `PREDICT-00.md` committed 2026-09-17T00:54:50Z BEFORE any probe ran. 63 cells.
wall: LZMESH docs via allowed windows only (KICKOFF 151 EOF; 03 1200 EOF; 02 1-1001;
10 w133/166 ONCE; E00HUFF.md 184 EOF). no search/grep on LZMESH docs. no commits.
logs: this dir. transcripts: `enc_e00_e01.log` (122), `dec_roundtrip.log` (366),
`blockdump_all.log`, `enc_fuzz.log`+`dec_fuzz.log` (1000 each), `blockdump_fuzz.log`,
`fuzz_summary.log`, `enc_j3ext.log`+`blockdump_j3ext.log` (133), `verdicts.log`? (see files).

## headline — total shape partition (pred: overlap; meas: none)
- E00 COMP: 891/891 litonly L (tok=1, dist=0, litc==D; 696/696 readable token bytes `0xC0`).
- E01 COMP: 376/376 match-driven M (0 with litc==D). e01L (E01 litonly-shaped COMP) = EMPTY.
- so E00-huffman vs E01-raw-literal boundary is total: same content, E00 packs all bytes as
  HUFFMAN/REPEAT literals under one `0xC0`; E01 keeps a few RAW literals + matches.
- E01 sub-variants (all M): M-rep0 (zeros: tok`0x07` litc=1, same bytes as E00, diff shape);
  M-newdist-rawlit (period/dup: lit RAW=period, tok `0xff`/`0x7f`, dist=1, empty/5B bitstream);
  M-text-H (lit H114-154, tok2-4, dist1-4, const 123B bitstream); M-br2-wild (tok14-68 dist9-63,
  H tok/dist at n500, E01>E00); e01U (RAW: random, small text, dup-prefix, flicker gaps).

## (a) huffman-vs-raw chooser — content-dependent, ratio-driven (P-a6 right, P-a4 numbers wrong)
fresh-input U->C (single R vs 1C), crisp +/-1B unless noted. E00 vs E01 same n:
| content | E00 flips at | E01 flips at | note |
|---|---|---|---|
| zeros (single-val) | 21/22 (27B R -> 23B C) | 21/22 same | same bytes, diff shape (C0/litD vs 07/lit1) |
| AB / period2 | <=100 C (n100 51B C) | <=100 C (25B) | E01 M, E01<E00 |
| period4/8/16 n100 | C (67/79/91B) | C M (28/32/45B) | E01 bitstream 5B from p16 (suffix bit) |
| period32/64 n100 | U (106B R) | C M (61/93B) | E00-H-vs-U boundary alph16/32@n100; E01 M beats E00 U |
| text phase0 | 126/127 (132B R -> 128B C) | 120/121 C, flicker, 128 stable | E01 earlier + non-monotonic (see b) |
| binary-rand2 | 40/50 (46B R -> 44B C) | 50/60 (56B R -> 58B C) | E01 LATER; then E01>E00 always (51v67,104v157) |
| random256 | never (n+6 to 1M) | never (same) | U/U all n |
S5.5 mapping (meas): c0->RAW seen (dist0 everywhere E00); 1val->REPEAT seen (zeros both);
c<=10->RAW consistent (E01 lit RAW2/4/8, tok/len/dist RAW<=10 all RAW; zero H substreams with
count<=10 anywhere) BUT test3 vs test4 unseparated: header cost dominates at tiny counts, and
lit RAW16/32/64 (>10) prove test4 fires independently. huffbits>=8c->RAW seen (random,
text<127, p32n100-E00). no violation of S5.5 in 1267 COMP blocks.
ratio rule holds: threshold = header amortization + alphabet (zeros 22B, BR2 50B, text 127B,
p32n100 never). n alone predicts nothing. P-a4 "~22" wrong except single-value.
inversion: E01>E00 on iid binary (match overhead on false matches; estimator emits COMP anyway
since COMP<RAW). P-b6 falsified. values: n100 51v67, n200 67v101, n500 104v157.
E01 litc small -> RAW: period lit RAW=period (2..64); text lit H only at 114+; BR2 lit H at 26+.
P-a7 right.

## (b) E01 sub-variants + estimator score boundaries
shapes (all M; e01L empty 0/376):
- M-rep0 (zeros, any n>=22): tok=1 dist=0 litc=1 token`0x07` (lit0 + rep0 len-ESC). vs E00
  tok`0xC0` litc=D. bytes IDENTICAL (23B n<=258/264, 27B above). counts alone (tok1/dist0) do NOT
  separate L vs M-rep0; need token byte + litc. N: B2 D1 E1 G1 G2 G3(1C) G4(1C) J1 J2 Z259 J5 J7.
- M-newdist-rawlit (period p, n100+): lit RAW=p, tok=1 (`0x7f` p2: lit1+newdist+lenESC;
  `0xff` p4+: both ESC+newdist), len 1-2B (short) / 5-6B (long: 1B lit + 5B match or 5B match),
  dist=1 (symbol period: p2 `0x01`->d2, p4 `0x03`->d4, p8 `0x07`->d8; p16+ suffix bits -> 5B
  bitstream: region5 ib1 payload1). THE E01-raw-literal shape. bitstream EMPTY iff suffix_bits=0
  (p<=8). N: D2-D7 E2-E7 I1-I3.
- M-newdist-big (dup32k blk1): R16385 + C49151 (lit RAW16386, tok`0xff`, len10 = 5B lit
  `ff ff3f0000` run16386 + 5B match `ff dc7f0000` len32765, dist `0x67` d32768 suffix0). E00
  single-R 65542 vs E01 mixed 32814. P-b3 KEY hit exact.
- M-text-H (text n>=~121): lit H114-154 (same 123B bitstream F2-F9: lane lens
  [24,14,13,13,14,13,13]+14), tok RAW2-4, len RAW3-9, dist RAW2-4. out const 154B n500..111601
  (1C, D=n; only len u32 grows). 1M-text untested (predict same, OPEN).
- M-br2-wild (binary rand n>=60): tok14/68 dist9/63 len3; tok+dist go HUFFMAN at n500
  (flags `0x0412`). false matches cost +31%/+51% vs E00. P-b5/P-b8 hit, P-b6 dead.
- e01U: random any n (n+6); text n<121 + flicker gaps 124-127; BR2 n<60; tiny n<=21; I4 blk0.
estimator boundaries (score = COMP-vs-RAW per block + whole-input fallback; formula OPEN):
- E1 J8 flicker (E01 non-monotonic; E00 monotonic single step 126/127): E01 text n120 R126,
  n121-123 C (122/123/123B; litH114-116 tok2 len2 dist1), n124-127 R (130-133B), n128+ C stable
  (129B+; litH121+). deterministic (re-run identical). cause: match-dependent parse shifts COMP
  estimate across RAW line 3x. byte-identity trap: port must replicate exactly.
- E2 zeros-tail-13 anomaly (COMP emitted despite COMP>RAW): J5 E00 tails D9-12 RAW, D13+ COMP
  22B (D13: COMP22 vs RAW18; D17 equal-22 still COMP; pays only D>=18). fresh n13-21 same content
  are RAW. so tail gate (12/13, C6-like fo<D) != fresh gate (21/22). S5.3-step-3-as-stated
  ("COMP not strictly smaller -> RAW") contradicted 2 ways: fresh-21 RAW despite COMP23<RAW27
  (needs structural n>=22 floor, not size), tail-13 COMP despite COMP22>RAW18. S5.3-step-4-as-stated
  ("total>input -> discard") contradicted: n22 COMP total23>22 kept. real rules involve n+6 and
  position; exact formula OPEN (needs estimator RE). port MUST replicate tail-13-COMP (emit bigger
  form) + fresh-21-RAW.
- E3 E01-vs-E00 size inversion (BR2): E01 COMP worse than E00 COMP yet emitted (COMP<RAW holds;
  cross-level never compared). port MUST replicate wild matches, not "fix" to E00 shape.
- E4 HUFF size jitter (kinds stable): E00 text dE=-1 at J3 16368/9+16382/3, J4 49133/4+49143/4
  (+1B in, -1B out: table/length repack). size-level only, no kind flicker (vs E1).
- E5 E01 single-block huge-D: zeros 1M -> 1C D=1048576 27B; text 111601 -> 1C 154B. E00 same
  inputs 19C/3C (litc==D + u16/budget caps). E01 D unbounded by E00 budget (litc tiny, 1-2
  tokens). tok<0x4000 cap reachability OPEN (max seen tok68).

## (c) boundary fuzz +/-32B — all crisp +/-1 except E1 flicker
| boundary | P-c pred | meas | fuzz |
|---|---|---|---|
| fresh zeros R/C | 21/22 (c1) | 21 R27 / 22 C23 both E00+E01, no other steps 0..54 | J7 exact |
| fresh text R/C E00 | ~22 (a4, wrong scale) | 126 R132 / 127 C128, single step | J8 exact |
| fresh text R/C E01 | same (wrong) | 120 R126 / 121 C122, GAP 124-127 R, 128 C129 stable | J8 flicker E1 |
| BR2 R/C E00 | >=50 (a5) | 40 R46 / 50 C44 | BR2 sparse (10) |
| BR2 R/C E01 | >=50 (wrong) | 50 R56 / 60 C58 | BR2 sparse |
| len 1B->5B E00 zeros | D258 (c6 off-by-1) | D258 e23 / D259 e27 (extra=D-4=255) | Z259 exact |
| len 1B->5B E01 zeros | (added ckpt1) D265 | D264 e23 / D265 e27 (match extra=D-10=255) | Z259 exact |
| split1 E00 | 16385/86 (c3 wrong) | 16393 1C / 16394 2C [16385+RAW9] | J3 exact |
| split2 E00 | 49153/54 (wrong) | 49161 2C / 49162 3C [+RAW9] | J4 exact |
| split3 E00 | 111601/02 (wrong) | 111609 3C / 111610 4C [+RAW9] | J6 exact |
| tail absorb | (none; found) | remainder<=8 absorbed, >=9 splits. all 3 splits + J5 | J3/4/5/6 |
| zeros tail R/C E00 | (none; found) | D12 RAW / D13 COMP22 (anomaly E2) | J5 exact |
| text tail R/C E00 | (none; found) | D103 RAW / D104 COMP (phase124; fresh phase0 127) | J3ext 16488/89 |
| E01 splits | later-or-same | NONE anywhere (1C to D=1M zeros, 111633 text, all J) | J3/4/5/6 |
prefix-causal holds: J-sweep leading blocks byte-identical across n (same Ds/blks); F2-F9+E8 share
lit154-prefix shape (same 161B prefix -> same first-parse; bitstreams equal F2-F9, E8 differs by tail
content: tok4 vs tok2). P-c7 right.
C8-43 text: all U both (P-c2 10/11 boundary untestable: no COMP in range; see a).

## (d) decode+MOK every cell — 0 failures
- main: 122 streams (61 files x E00+E01) x decoders E05+E01+E00 = 366 decodes, 366 match=1 exact
  (`dec_roundtrip.log`). one decoder across selectors (incl E00/E01 cross).
- fuzz: 1000 streams x E05 = 1000 match=1 (`dec_fuzz.log`). j3ext: 133 E00 x E05 = 133 match=1.
- block-walk: sumD==n + FF-last on every stream walked (1267 COMP + RAWs; parser rejects none).
- determinism: F5-E00 + I4-E01 re-encode byte-identical (cmp); J8 n123(C)/n124(R) re-run stable
  (flicker deterministic, not noise).
- total: 1499 + 6 reruns Apple decode+round-trip OK. P-d1..d4 all hit.
huff peek (S3.8 lane0, own `huff_peek.py`): single-H headers Kraft exact: F5-E01 lit (meta max5,
8 groups, used64), E2-E00 AB (meta[1,1], 1 group, used8), D2-E00 AB (same), BR2n500-E01 lit H#0
(same AB). multi-H symbol decode NOT implemented (H#1+ positions approximate; no claim).
E00 full-table proof stays with e00huff (37 tables); E01 same machinery evidenced by shared
flags/mode values + lane-index arithmetic parsing on all 376 + Apple round-trip.

## pred=meas scorecard (PREDICT-00.md 63 cells + sweeps)
hit: A1-4 B1 B3-6 C1-4 D2-5 D8-9 E2-9 F1-8 G4 H1-4 I1-6 J1 J3-6 anchors J7 C-fuzz THR-zone.
miss (each with correction above): B2/D1/E1/G1/G2-size (E01==E00, not <); D6/D7-E00 (U not C);
F9/J3/J4/J6-split-point (+9 not +1); G3-count (1C not 2C); J2-extra (254 not 255); J8 (steps,
not flat); BR2-E01-point (60 not 50) + inversion (P-b6 dead); P-a4 scale; P-c2 untestable.
(a): P-a1 supported-unisolated, a2 hit, a3 hit, a4 scale-miss, a5 half, a6 hit, a7 hit, b1 hit
(except zeros-equal), b2 hit, b3 KEY-hit, b4 hit, b5 partial (no e01L exists), b7 partial (tok2
not >>1), b8 hit. (c): c1 hit, c2 untestable, c3-5 point-miss (+9 found), c6 value-miss (259/265
found), c7 hit. (d): all hit.

## port-harness MUSTs (E01 + bounds)
- MUST decode E01 with GENERIC decoder (same grammar; E01 shapes all conformant: 376/376 walk).
- MUST separate E00-L vs E01-M-rep0 by token+litc (counts tok1/dist0 identical; bytes identical;
  shapes differ). tests: n22/n100/n4096 zeros E00-vs-E01 byte pairs.
- MUST implement E01 raw-lit match shapes: tok`0x7f`/`0xff` 1-token + dist1 + lit RAW=period;
  suffix-bit 5B bitstream iff dist needs it (p>=16); I4 len10 5B+5B replay (lit16386+match32765).
- MUST replicate estimator quirks for byte-identity: J8 flicker n121-128 exact; tail-13-COMP
  (emit bigger form D13-17); fresh-21-RAW (hard floor); BR2 wild matches (E01>E00 kept);
  tail-absorb<=8; splits at +9 (16394/49162/111610); text-tail-104 vs fresh-127 (content, not bug).
- MUST allow E01 single-block huge-D (D=1M, litc=1, fo=16; C6 fo<D only bound seen).
- MUST keep E00HUFF MUSTs (C15 round32, clamp/skip, silent-corrupt ACCEPT). multi-token C15 still
  OPEN (E01 tok68 untested on cursor semantics).
- MAY skip E01 byte-identity (S5.9 non-parity encoder) but MUST NOT serve as reference gate then.

## unresolved
multi-H symbol decode (peek H#0 only); E01 tok/len 0x4000 caps reachable?; E01 1M-text (predict 1C
154B); E01 hash-step sizes (S5.7.d/OF-08); estimator exact formula (E1/E2/E4 need RE); fresh-22 gate
mechanism; S5.5-test3-vs-4 isolation (needs crafted litc~10 H-pays case); S5.3-step-3/4 rewrite
(contradicted as-stated); E01-vs-E05/E09 boundaries (out of scope); inputs>1M; 2nd Apple build
(single host `/usr/lib/libcompression.dylib` only); E00>10B-tail... (none: tails covered 9-165).

## files (this dir; inputs/ 694 files; outputs/ ~1500 incl .tmp cross-dec re-encodes)
PREDICT-00.md CHECKPOINT-0[12].md E01BOUNDS.md(this) e01bounds_probe(.c) gen_inputs.py gen_z259.py
blockparse.py run_all.py analyze_fuzz.py summarize.py huff_peek.py scratch.log enc_e00_e01.log
dec_roundtrip.log blockdump_all.log enc_fuzz.log dec_fuzz.log blockdump_fuzz.log fuzz_summary.log
enc_j3ext.log blockdump_j3ext.log verdicts.log? NO (summarize.py written, not run: per-file verdicts
already in blockdump_*.log; skip redundant).
wall restated: no LZMESH-doc search; docs/10 read once (w133/166); 02 never past line 1001; no
e00huff files beyond E00HUFF.md; no commits; one /tmp cmp slip (files removed same command).
