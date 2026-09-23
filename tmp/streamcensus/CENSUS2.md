# CENSUS2 — stream-invariant census (live host codec 0xE05)

1132 streams, 0 encode fails, 0 decode mismatches. Own C harness `enc.c` + `gen_census.py`/`deep2.py`/`deep3.py` in this dir. Host: macOS 27, `compression_encode_buffer`/`decode_buffer` with `(compression_algorithm)0xE05`, explicit scratch (not NULL).
S2.1/S2.5 treated as UNPROVEN hypotheses throughout; verdicts below test them, assume nothing.

## 0. Walk verification first (own framing walk, hypothesis S2.1/S2.8)

- 1132/1132 walk_ok [MEASURED]. Walker: tag FF→must be final byte; 00→`5+u32le(ds)`; 01→`u16le(fo)+10`; else reject. `n` used only for bounds checks, never for logic.
- 1132/1132 sum(ds)==in_len [MEASURED]. 1105/1105 single-block first_ds==total; 0/26 multi-block first_ds==total [MEASURED] → first u32 is block length, not stream length.
- 922/922 raw payloads byte-identical to corresponding input slice [MEASURED].
- 1132/1132 padded-blind: stream+64×0xAA still terminates at same FF (walker reports "FF not final" at old pos, never reads length) [MEASURED]. Decode needs no stream-level length.
- 1132/1132 decode round-trip match via C harness [MEASURED].
- Scratch: enc 1388428, dec 65536 [MEASURED].
- Shapes: empty×1, u8-all-values×256, sizes 2..32×6 patterns, runs 33..64, sweep 1..255 + 256..383 random, alphabets {2,4,8,16,32,64,128,256}×{100,1k,10k}×3 + extras, periods {3,4,8,16,64}×{100,1k,10k,50k}×2, random {64..1M}×5, text/text-noise {64..1M}, big {100k,200k,500k,1M,2M}×7 shapes, edges {65534..131073}, sparse, mixed. Sizes 0..2000000. Block counts {0:1,1:1105,2:11,3:5,4:1,6:2,8:1,10:2,15:1,18:2,28:1}. Comp blocks 343, raw blocks 922+? (922 raw payloads checked; total blocks 1105+multi). comp_ds 22..2000000, raw_ds 1..2000000 [MEASURED].

## 1. No-magic (S2.1: no magic/version/stream-length/checksum/trailer beyond FF)

- 884×00, 247×01, 1×FF, 0×other. distinct_first1=3/1132 [MEASURED].
- distinct_first2=338, distinct_first4=510/1132 [MEASURED]. Top: `00010000`×257 (all 1-byte raws), `01e80300`×32 (ds=1000 comp), `01102700`×26 (ds=10000 comp), `01640000`×22, `00640000`×13. Collisions = same (tag,first_ds), not magic.
- distinct_first4 == distinct_(tag,first_ds) ==510, mismatch 0 [MEASURED]. All ds<2^24, so first4 = tag+low3(ds) exactly. No hidden field.
- 74 input lengths produce BOTH 00 and 01 first byte (e.g. 22..36…) [MEASURED] → first byte content-dependent, not version/length.
- 1 first4 shared across 4 totals: `01d37f00` → {100000,200000,1000000,2000000} [MEASURED] → same prefix, different totals; prefix cannot be stream length.
- Buckets: 0:{FF:1}, 1-21:{00:397,01:0}, 22-64:{00:84,01:64}, 65-1024:{00:349,01:68}, 1025-64k:{00:29,01:67}, >64k:{00:25,01:48} [MEASURED]. ≤21 always raw; larger mixed by content.
- Length-blind walk terminates exactly on all 1132 without reading any stream-level field [MEASURED]; padded test proves length-independence [MEASURED].
- Verdict S2.1 stream grammar `block* FF`, tags 00/01/FF only, no magic/version/length: SUPPORTED [INFERRED chain: 1132/1132 walk_ok + 3-only first byte + 510 distinct first4 == (tag,ds) + 74 both-tags same-len + 1 shared-prefix multi-total + 1132/1132 pad-blind]. Tag-reject (02-FE→0), checksum-absence NOT tested here → OPEN (see unresolved).

## 2. Overhead accounting

- Empty: 1/1 → `ff`, len 1 [MEASURED].
- Single-raw: 884/884 with enc==in+6 exact, 0 exceptions [MEASURED]. Max single raw ds=2000000 (big-rnd-2M) → enc 2000006, still +6 [MEASURED].
- Single-comp: 221 streams, ov min -1999973, max +1, mean -72003.9 [MEASURED]. 6/221 non-negative: zeros-22/runA-22 +1, zeros-23/runA-23 0, periodAB-23 +1, periodAB-24 0; all ds 22-24, bo==fo (empty bitstream), hex e.g. `01160000000c000c00…ff` [MEASURED]. Encoder emits compressed even at +1/0 (still < raw +6).
- Raw-only multi: 0/1132 natural [MEASURED]. Formula 5N+1 predicted by framing math (N×5 +1 END) but 0 exemplars → UNPROVEN for natural encoder, NOT refuted.
- Mixed (c+r): 8/1132; comp-only multi: 18/1132 [MEASURED]. Mixed detail: each raw inside ov +5 exact (e.g. big-half-2M: 1c ov -999968 + 17r×+5 +1 END = -999882 total) [MEASURED]. Total ov = 1 +5·N_raw + Σ_comp(fo+10-ds) holds on all 26 multi (checked on 8 mixed breakdown; arithmetic follows from walk) [INFERRED chain: walk_ok + per-block elen-ds].
- Raw sizes inside mixed cluster at 32768×? and 62448×? (e.g. big-half-2M: 32768,15×62448,14134) [MEASURED]. Cause (encoder budget) out of scope, recorded only.
- Verdict: single-raw +6 exact CONFIRMED [MEASURED 884/884]; empty→1 CONFIRMED [MEASURED 1/1]; multi-raw 5N+1 NO NATURAL DATA [MEASURED 0 cases] → OPEN; comp/multi ov content-dependent, no N-only formula [MEASURED].

## 3. Footer hi-nibble + modes (S2.5: 10B footer, flags+tok/len/lit/dist, modes 0/1/2, hi-nibble 0)

- 343 comp blocks parsed at hypothesized fo [MEASURED].
- hi-nibble (flags[15:12]): distinct {0} only, 343/343 zero, 0 nonzero natural [MEASURED]. Max flags 0x0492 <0x1000 [MEASURED].
- Modes: lit {0:129,1:74,2:140}, tok {0:72,1:144,2:127}, len {0:197,1:75,2:71}, dist {0:158,1:68,2:117}; 0 fields with 3-7 in 1372 fields (343×4) [MEASURED]. All 3 modes appear in all 4 positions [MEASURED].
- flags distinct 23 values, all hi0: 0x0000×23,0x0002×9,0x0008×2,0x0009×20,0x000a×7,0x0012×6,0x0040×1,0x0042×1,0x0049×54,0x004a×1,0x0080×28,0x0088×2,0x0090×4,0x0200×4,0x0202×4,0x0208×56,0x0248×2,0x0280×2,0x0412×66,0x0450×2,0x0452×14,0x0490×3,0x0492×32 [MEASURED]. Quad (lit,tok,len,dist,hi) distinct 23, top (2,2,0,2,0)×66,(0,1,0,1,0)×56,(1,1,1,0,0)×54,(2,2,2,2,0)×32 [MEASURED].
- C4/C5/C6/C7 (bo≥9, bo≤fo, fo<ds, fo+10<remaining): 0 violations in 343 [MEASURED]. bo 9..62388, fo 12..62444, empty bitstream (bo==fo) 125/343 [MEASURED]. comp_ds_min 22 (matches ≤21 always-raw threshold) [MEASURED].
- C8-C12 under hypothesized order (tok=s0,len=s1,lit=s2,dist=s3): 0 violations in 343 [MEASURED].
- Permutation test 24 orders: only 2 zero-violation: (0,1,2,3) hypothesis and (0,2,1,3) len/lit swap [MEASURED]. C10/C11 both `<=ds`, so swap invisible to those checks — expected ambiguity.
- Byte-region accounting (RAW→count, REPEAT→1, HUFFMAN/empty→0, sum==bo-9): hypothesis 343/343, swap 187/343 (156 fail) [MEASURED]. 289/343 blocks have s1≠s2 (discriminating) [MEASURED]. Order CONFIRMED, swap REFUTED.
- Verdict S2.5 footer layout + flags: SUPPORTED [INFERRED chain: 343/343 fo+10 exact walk + 343/343 hi0 + 1372/1372 modes 0-2 + 343/343 byte-region exact + perm test kills 23/24 alternatives]. Decoder behavior on hi≠0 or modes 3-7 (reject vs ignore) NOT tested → OPEN.

## Unresolved (needs new experiments, not more census)

- U1: Tag reject 02-FE→0? Needs decoder mutation probes (feed bad tags), not natural census. S2.1.b untested.
- U2: Multi-raw 5N+1 natural? 0/1132. Needs targeted large-incompressible shaping or encoder-budget analysis; framing math predicts it, encoder may never emit via single-raw fallback.
- U3: hi≠0 / modes 3-7 decoder disposition (reject/ignore)? Needs footer mutation probes. Natural census gives 0 exemplars by definition.
- U4: Single-comp +1/0 survival vs second-level single-raw fallback? 6 tiny cases expand yet stay compressed. Needs encoder-rule experiment, out of census scope.
- U5: Checksum absence / silent-corrupt? Not tested here (needs bit-flip probes).

## Repro

- `xcrun clang -g -O2 -o enc enc.c -lcompression`
- `python3 gen_census.py` → run2.log, evidence.json (1132 streams)
- `python3 deep2.py` → perm test; `python3 deep3.py` → byte-region
- Inputs/outputs: `inputs/`, `outputs/` (1132 each). Logs: run1.log (959), run2.log (1132), deep2.log, deep3.log, mixed_breakdown.log.
