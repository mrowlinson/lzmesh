# E00/E01 block-budget probing — low levels, live host codec

Dir: `tmp/e00budget/` (cleanroom scratch; only writes here). Tools (own C, built from source in-repo): `walk.c` (encode+framing walk+footer dump+roundtrip), `encdump.c` (encode→file), `gen.py` (corpora), `fit.py` (residuals), raw logs `sweepA64.txt` (18 streams), `sweepCmp.txt` (12 streams), `steps.txt` (72 encodes).

Host: macOS 27.0 build 26A428 arm64, Apple silicon. `compression_encode_buffer` selectors `0xE00/0xE01/0xE05`. Corpus: seed-fixed `SEED=0xE00B`, byte = 65+randrange(A) mod 256, A∈{4,16,64,256}; prefix-nested size sweep (5 MB single draw, sliced); 200 KB shared-prefix pair PA/PB (suffix seeds 0xA11CE/0xB0B).

Tags: MEASURED = own black-box bytes; INFERRED+chain; APPLE-DOC; SYMBOL (none used — no binary read in this task).

## 0. Own framing walk verified first [MEASURED]

- 30/30 streams walk_ok=1: tag `0x00`→+5+u32le, `0x01`→+u16le(off+7)+10, `0xFF` on final byte, zero trailing, Σds==input len, RAW payloads byte-identical at input offset, C1–C7 hold every compressed block.
- 30/30 roundtrips match=1 same-selector; 21/21 E00/E01 streams also decode under `0xE05` byte-identical (one decoder, all levels).
- Degenerates at E00+E01: 0B→`ff` (1 B); 1 B→RAW+END (7 B); 2 B→8 B. Same as E05.
- RAW fallback at E00/E01: n≤193→RAW (enc=n+6), n≥194→COMP on alpha64 prefix (threshold 193/194 both levels, enc 199/195). Alpha256-64K→single RAW at all 3 levels (enc 65542).

## 1. Block-size progression E00+E01, alpha64 100K→5M [MEASURED]

### E00: exact, content-independent
- ds sequences (all 6 sizes; prefix-nested inputs give identical leading blocks):
  - 100K: 3 blocks `16385, 32768, 50847`
  - 250K: 6 blocks `16385, 32768, 62448, 62448, 62448, 13503`
  - 500K: 10 blocks `16385, 32768, 62448×7, 13711`
  - 1M: 18 blocks `16385, 32768, 62448×15, 14127`
  - 2M: 34 blocks `16385, 32768, 62448×31, 14959`
  - 5M: 82 blocks `16385, 32768, 62448×79, 17455`
- Warm-up 2 blocks (16385, 32768); steady state exactly 62448 from b2, zero variance over 130+ steady blocks.
- Same ds at 1M on zeros/text/alpha4/alpha16/alpha64 (5/5 corpora identical incl. tail 14127): split is input-LENGTH-only, content plays zero role.
- Every E00 block (200+): tok=1, lenc=5, lit=ds, dist=0. flags `0x000a` (lit HUFFMAN) except zeros `0x0009` (lit REPEAT). boff=15 (HUFFMAN) / 16 (REPEAT). Zero-dist count 200+/200+.
- enc sizes: 75182 / 187852 / 375576 / 751032 / 1501944 / 3754680; ratio →0.7509 linear.

### E01: same skeleton + rare tiny matches
- 100K, 250K: BIT-IDENTICAL to E00 (cmp clean, same enc sizes 75182/187852).
- 500K: enc 375586 (+10 vs E00); b5 ds=62444 tok=2/lenc=10/lit=62442/dist=0; b6 ds=62443 tok=3/lenc=11/lit=62435/dist=1; rest E00-identical. First divergence byte 177666 = b5 header ds field.
- 1M/2M/5M: same block counts as E00 (18/34/82); ~75% blocks E00-identical (tok=1/dist=0), rest tok=2–3, dist∈{0,1}, ds∈{62440..62448}; only 1 independent dist=1 block in alpha64 sweep (b6, prefix-nested ×4 sizes).
- Match context [INFERRED, chain: footer tok/dist + k-mer census of b5/b6 input spans]: b5/b6 spans contain zero 7/8-mer repeats, ≤1 6-mer, ~15 5-mers → E01 real matches here ≤6 B. No 9 B minimum at E01 (contrast E05 parser hypothesis).
- E01 warm-up on match-rich data: alpha4-1M ds `17182, 34615`, steady avg 65945 (range 65837–66013, ±0.13%); alpha16-1M ds `16344, 32618`, steady avg 61861. Doubling shape preserved, ds stretched past budget by match bytes.

### "Many more blocks" quantified (1M inputs) [MEASURED]
- zeros: E00=18 vs E01=1 vs E05=1 (18×). enc 469/27/27.
- text: E00=18 vs E01=1 vs E05=1 (18×). enc 564992/78/79. E00 ratio 0.565 (Huffman-only on text).
- alpha4: E00=18 vs E01=17 vs E05=15 (≈equal). enc 250870/296565/293558 — E00 SMALLEST (matches cost more than they save on 4-ary noise).
- alpha16: E00=18 vs E01=18 vs E05=28 (E05 FEWER bytes/block: steady ds 38777; short-match overhead). enc 500951/507461/596513 — E00 smallest again.
- alpha64 2M/5M: E00=E01=34/82 vs E05=35/84.
- Verdict: E00 block count = ceil-by-budget(length) always; match levels use fewer blocks only when matches are LONG (runs/text); with short/noisy matches they use equal or MORE blocks.

## 2. Budget fit: same rule as E05 hypothesis [MEASURED + INFERRED]

Model tested: budgets B = [16384, 32768, 62448(cap)], spend = tok+lenc+lit+5·dist.

- E00 non-last blocks: spend−B = +6 exactly (b0: +7), ds−B = 0 exactly (b0: +1). Holds 200+/200+ incl. all corpora. Residual variance 0.
- E01 match-free blocks: identical +6/+7 exact (100+ blocks). Match blocks (tok 2–3): spend−B STILL exactly +6 (b5: 2+10+62442+0−62448=+6; b6: 3+11+62435+5−62448=+6; PA-b6: 3+15+62436+0−62448=+6).
- E01 alpha4 steady (14 blocks × ~10.4K new-dist matches): spend−B ∈ [0,+5]; tok≈10407 ≈ 62448/6=10408 — each new-dist match costs 1+5=6. Weight alternatives refuted: w=4→tok≈12490, w=6→tok≈8921, observed 10405–10409. Weight 5 DECISIVE (140K+ match samples).
- E01 alpha64 dist=1 block: resid vs (B+6): w=1:−4, 2:−3, 3:−2, 4:−1, 5:0, 6:+1, 8:+3. Single sample, consistent.
- E05 control (same corpus): spend−B ∈ [−36,+6] loose (match-length overshoot); E00/E01 exactness is the TIGHT case, not the loose one.
- Start/cap: b0 ds=16385=B0+1 (first-byte preload, S5.3 step 2), b1=32768=B1 exact, b2=62448≠65536 → cap binds at exactly 62448. No evidence for different start/cap/weights at E00/E01.
- INFERRED chain (terminator +6): +6 = terminator token (tok 1 + lenc 5 for long lit-run escape) appended AFTER budget spent; parse-spend == B exactly, footer-spend = B+6. Explains: exact +6 match-free; +7 b0 (preloaded byte); varying +0..+6 match-rich (terminator lenc ∈{0,1,5} by run length, parse undershoot <1 token).
- Hard caps: max tok 10409 (E01), max lenc 1019 (E01-a16), max lit 62448, max dist 10409 — all < 0x4000 where capped; scratch rule spend/16>0xf40 ⟺ spend≥62465: max observed spend 62454, margin 11, never triggers. Footer C8–C12 + flags[15:12]=0 + modes≤2 hold on all ~650 blocks.

## 3. Prefix-causality + no-fixed-block at E00/E01 [MEASURED]

- Prefix (200K shared / 400K total): common output prefix 133228 B at BOTH E00 and E01. Blocks fully inside prefix (b0–b3, ends 130771) byte-identical at identical offsets; b4 (input span 174049–236497) straddles prefix end 200000 → diverges +2457 in. Leading-block identity = causal prefix function. ✓ same as E05 claim.
- E00 vs E01 cross: E01-PB enc == E00-PB enc (300463); E01-PA enc 300473 (+10, match in suffix A only). Divergence stays downstream of first match. ✓
- No-fixed-block: enc slope exactly 0.750/byte across 64K/128K/256K at ±128 B granularity (E00+E01, +96/+128 every window). At 1M: +113/+128 crossing (≤17 B over trend) — only wiggle is E00's OWN budget boundary at input 1048321 (+37 B table overhead for new block), not at 1048576. Verdict: length-driven budget boundaries only (cumulative 16385/49153/111601/… at E00); no power-of-two step. ✓ same as E05 claim.

## Aux [MEASURED]

- Determinism: re-encode byte-identical (E00-100K, E01-500K).
- Single-block 1M ds at E01/E05 on zeros/text: no ds cap below 1M; input-exhausted LAST blocks spend « B (E01-text b0 spend=57 vs B0).
- Ratio monotonicity E00<E01<E05 FAILS on random alphabets: alpha4 250870<296565, alpha16 500951<507461<596513. Holds on text/runs. Parse effort ≠ smaller output on noise.

## Unresolved

1. E01 2-byte-match selectivity: ~970 doubled bytes per 62K random block, ~1 taken — filter rule unknown (needs token decode; out of budget scope).
2. E01 new-dist match in b6: exact length/distance unknown (bounded ≤6 B by k-mer census); needs bitstream decode.
3. E01 dist-count ramp on alpha16 (0→818 along stream): hash-table fill vs recent-state cause not separated.
4. Scratch-reject boundary (spend≥62465) unreachable via budget-following encoder (max B+6=62454 for terminator lenc=5; larger terminator lenc would need… always 5 for long runs) — whether ANY input triggers it unknown; margin 11.
5. E00==E01 byte-identity boundary: holds while E01 finds zero matches; first-match input position is data-dependent (250K clean / 500K differs on this seed) — no closed form, none expected.
6. Cap 62448 vs scratch 62464 (0xf40·16): 16-apart by design or coincidence — needs S4.2.e/S5.4.d joint test with crafted counts; not reachable from encoder side alone.
