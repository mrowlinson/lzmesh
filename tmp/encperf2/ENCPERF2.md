# ENCPERF2 — L9-vs-L5 trigger isolation (clean-room black-box)

Style: terse fragments. Numbers first. Verdict per cell. Full sha/ns/walks in
matrices/*.csv + logs/*.log; bytes in out/*.bin; inputs in inputs/*.bin.
Provenance: own harness (`ep2.c`, built here) dlopening Apple
`/usr/lib/libcompression.dylib`; `clock_gettime` timing; own container walk
(`walk2.py`, S2 grammar from allowed spec window); own token-channel decoders
(`tchan.py` RAW/REPEAT exact, `hdec.py` full Huffman-lane decode S3.3-S3.12 —
replay PROVEN byte-exact vs input on all 13 pairs below); own generators
(`gen_anchor.py`, `gen_size.py`, `gen_flip.py`; all content embedded, seeds noted).
No Apple code read. No LZMESH-doc search (allow-list windows only, read_file).
No sibling reads except ENCPERF.md windows. No disassembly, no symbols.

Host: macOS 27.0 arm64 (shared 10-core box; large-input ns noisy, mins reported;
anomalies retested at 15 trials §e). Dylib: /usr/lib/libcompression.dylib.
Harness: `ep2 <sel> <in> <out> [trials]`; 1 warmup + N timed; min/med/mean/max;
roundtrip check (rt=1 all 202 cells). Sels: e05 (L5), e09 (L9) only.
Caveat: 7 trials default; tight15 cells 15 trials. Box noise on >=256K (see §e).

## ANCHORS (from ENCPERF.md §b cells; own seeds, 7 trials)

2 IDENT + 2 DIFFER + 2 bonus. E05out/E09out/delta/trat(min).

| anchor | E05 | E09 | d | trat | verdict | ENCPERF cell |
|---|---|---|---|---|---|---|
| IDENT-A alpha256_64K | 65542 RAW | 65542 RAW | 0 | 2.20x | IDENT | IDENT MATCH |
| IDENT-B mix_1M | 264207 | 264207 | 0 | 1.50x | IDENT | IDENT MATCH (own mix: fresh rand/chunk) |
| DIFFER-A alpha8_64K | 30419 | 29983 | -436 | 1.81x | DIFFER | DIFFER -423 MATCH (biggest win) |
| DIFFER-B textwords64K | 18606 | 18738 | +132 REGRESS | 1.56x | DIFFER | DIFFER -14 (sign flips w/seed) |
| BONUS code64K | 17385 | 17335 | -50 | 1.54x | DIFFER | DIFFER 0 MATCH |
| BONUS alpha64_64K | 49774 | 49774 | 0 diff-bytes | 2.04x | DIFFER | IDENT (boundary seed-shifts) |

Full 18-input anchor matrix in matrices/anchors.csv (alpha2 DIFFER -63, alpha4
DIFFER -130, alpha16 DIFFER -75, alpha32 DIFFER +5 REGRESS, alpha128 IDENT,
textwords256K DIFFER -344, code256K DIFFER -273, sparse256K/1M IDENT — own
sparse construction differs from ENCPERF's, noted — zeros64K IDENT 27B,
rand4K IDENT 4102B, text64K IDENT 116B). Repro: verdicts match ENCPERF on 12/12
comparable families; signs seed-dependent (alpha4 +9->-130, tw64K -14->+132).
Regress cases: alpha32 +5, textwords64K +132 (E09 worse).

## (a) SIZE SWEEP (prefixes of 1M masters, same seed/pos; 6 fams x 10 sizes)

Sizes 1K 2K 4K 8K 16K 32K 64K 128K 256K 1M. D=DIFFER I=IDENT.

- a8: D D D D D D D D D D | d=-3 -9 -20 -37 -58 -62 -436 -1429 -4007 -17703. No flip.
- tw(seed2003): D x10 | d=-1 -6 -8 -15 -21 -26 -48 -122 -380 -2618. No flip.
- a256: I x10 | all single RAW n+6. No flip.
- mix: I x10 | 116..264450B multiblock COMP IDENT. No flip.
- a64: I I I I I I D D D D | d=+0 +5 +8 +647. FLIP in (32K,64K].
- code: I D D D D D D D D D | d=+0 +1 +0 +3 -5 -39 -86 -228 -1533. FLIP in (1K,2K].
  Sign +->- between 16K,32K.

Flip bisect (prefix truncation, byte-exact):
- code: 1408 I, 1424/1440/1456 I, 1457..1467 I (11 cells), 1468 D(+1: 732v733),
  1469 D(-2), 1470 D(+0), 1471 D(-3). FLIP BYTE idx 1467 ('l', tail ' f26(int whil').
- a64: 32K I, 33280/33792/34304/34432/34560/34576/34592/34608/34624 I,
  34625..34632 I (8 cells), 34633 D(+1: 26329v26330), ...34K..1M D. FLIP BYTE idx 34632 (0x3b).
- a8 delta jumps 7x at 32K->64K (-62->-436): block-split effect (see §d cascade).
- Determinism/prefix check: sz_a8_64K == anchor alpha8_64K bytes exactly (same seed+prefix).
- NOTE anchor mix_1M (gen_anchor w_mix) has text-chunk bug (chunk0 empty): length
  != 1M. Size-sweep mix (gen_size m_mix) correct. Both IDENT. Canonical = sz_mix_*.

## (b) CONTENT SWEEP (64K, 7 trials)

Ladder L0..L9 (16x4K round-robin mixes; Z=zeros T=text P=period64 M=mixed R=rand):
- L0(Z) I 27B; L1(ZZZT) I 179B; L2(ZT) I 196B; L3(T) I 174B; L4(TP) I 310B;
  L5(P) I 97B; L6(PM) D +9 (140->149B); L7(M) I 16950B; L8(MR) I 49389B; L9(R) I RAW.
- Flip: ONLY L6. Non-monotonic: pure ingredients (L5 P, L7 M) IDENT, mix DIFFERS.
- L6 shapes: E05 C ds65536 bl139 bo120 fo129 f0000 ALL-RAW tok8 len33 lit66 dis4;
  E09 bl148 bo127 fo138 tok9 len38 lit66 dis5 (+1tok+1dis+5len+2lane=+9B).

Fraction ladder lad2 (zeros + f% random-substituted, seed 9200+f; NON-NESTED caveat):
- F000 I 27; F001 I 1406; F002 I 2726; F005 I 4270; F010 I 8293; F012 I 9468;
  F015 D +2 11922; F020 D +69; F030 D -440; F040 D -472; F050 D -98; F060 D +1;
  F070 D -1 53914; F075 I 56318; F080 I; F100 I RAW.
- Band: IDENT f<=12, DIFFER 15<=f<=70, IDENT f>=75. Flip-up in (12,15], flip-down
  in (70,75]. Signs inside oscillate (+2,+69,-440,-472,-98,+1,-1).
- Caveat: per-cell seeds change positions+values discretely; boundaries approximate.

## (c) FEATURE BISECT (morph DIFFER toward IDENT neighbor)

C1 L6->L5 (replace zeros-chunks {1,5,9,13} with period; chunks 3,7,11,15 already
period = no-op controls, all D +9 @140/149B):
- Singles c01/c05/c09 DIFFER +9 @140/149B; c13 DIFFER +7 @147/154B. No single flips.
- Pairs: ALL 6 IDENT @131B (01_05,05_09,01_09,01_13,05_13,09_13).
- Triple 01_05_09: IDENT @115B.
- MINIMAL FEATURE: the 3rd zeros-chunk (count rule: >=3 of {1,5,9,13} DIFFER,
  <=2 IDENT; position-independent, 6/6 pairs agree).
- Relocation (diff_tok, verified): c09 E05 t7 d=32768 len12288 vs E09 t7
  d=32767 len4095 (+9); c13 E05 d=16384 len16384 vs E09 d=16383 len4095 (+7).
  Signature invariant: off-by-one distance + len-4095 zeros match + regress.

C2 flip-byte value (LENGTH vs VALUE):
- code-1468 idx1467 (orig 0x6c): 8 values ALL DIFFER (+1: 78,20,64,36,0a,69;
  -1: 00,ff; sizes 732/733 or 733/734 or 736/735).
- a64-34633 idx34632 (orig 0x3b): 4 values ALL DIFFER (+1 x3, +2 vff).
- Verdict: LENGTH-driven (byte's EXISTENCE), value-insensitive. Delta sign can
  flip with value (00/ff: +1->-1) via Huffman table rebalance.
- code mechanism seed: d=8 match 'int '@1460 needs 8B lookahead (1460..1468):
  absent at total 1467 (7B), present at 1468. Hash-8 lookahead = byte-exact gate.

## (d) TOKEN FORENSICS (diff_tok; hdec replay PROVEN byte-exact, 13/13 pairs)

Decoder proof: own Huffman-lane decode (S3.3-S3.12) replays input bytes EXACTLY
on all 13 E05/E09 pairs (single + multi-block incl. cross-block window S4.2.a).
Found + fixed own verification bug en route: terminator (S5.3.a: remaining lits
+ rep0 len-2) OVERSHOOTS ds by 2 when lits reach ds; decoder clamps per S4.4.b
(all 3 code blocks overshoot exactly +2; L6 exact). L6 cross-checked tchan==hdec.

First-diverging-token per pair (E05 vs E09; full tables in logs/diff_*.log):

| pair | delta | first diff | E05 | E09 | class |
|---|---|---|---|---|---|
| code-1468 | +1 | t171/173 | lr4 d1166 len4 '(int' | lr5 d8 len4 'int ' | M1 p+1 deferral, cheaper d |
| F070 blk0 | -1 | t87/145 | lr47 d2176 len3 | lr48 d120 len3 | M1, cheaper d; blk1+2 SAME (heal) |
| a8 blk0 | -436 | t19/2690 | lr2 d163 len3 | lr3 d13 len4 | M1; cascade all 3 blks + splits |
| code64K blk0 | -50 | t234/2660 | lr2 d743 len3 | lr3 d1676 len5 | M1 longer-far; cascade 2 blks |
| tw64K blk0 | +132 | t46/2597 | lr2 d414 len3 | lr3 d280 len6 | M1 longer; cascade + regress |
| L6 | +9 | t7/8 | d16384 len28672 | d16383 len4095 + t8 term | M2 off-by-one first-hit |
| c09 | +9 | t7/8 | d32768 len12288 | d32767 len4095 + t8 | M2 relocated span |
| c13 | +7 | t7/9 | d16384 len16384 | d16383 len4095 + t8.. | M2 shorter span |
| a64-34633 blk1 | +1 | t167/168 | c0 lr999 rep0 len2 (term) | e3 lr990 ND d32971 len5 + t168 term | M2 far recall replaces term; blk0 SAME |
| a64-64K blk1 | +0 | t167/276 | lr1031 d2767 len3 | lr990 d32971 len5 | M2 same far match; blk0 SAME, blk2 shift +-2 |
| F015 blk0 | +2 | t999/7743 | lr2 rep0 d7 len5 | lr1 ND d6 len5 | M2 rep-vs-newdist; cascade both blks |

M1 = p+1 full-search deferral (E09 lr = E05 lr +1; finds cheaper/longer match at
p+1 that E05's single probe misses): 5 cases. E09's pick: smaller d (8v1166,
120v2176, 13v163, 280v414) except code64K (1676v743: longer len5v3 wins).
M2 = table-width first-hit divergence (same lr, different d; or match E05 never
sees): 6 cases. Off-by-one on zeros-runs (16383/16384, 32767/32768: zeros match
any alignment, first-hit lottery differs by table width); far recall d=32971
(E05 2^18 evicted, E09 2^21 retains — a64 size flip = tail byte completing len-5
far match); adjacent rep/newdist (d6v7) with cascade.
Cost paradox: E09's locally-cheaper pick often loses globally (+1 code-1468, +9
L6, +132 tw64K) via Huffman table rebalance + cascade + split shifts. Regress is
normal, not exceptional (4/11 diffs here: code-1468, L6, tw64K, a64-tail).
Propagation: contained (a64-blk0 SAME, F070-blk1/2 SAME: recent reconverges) vs
cascade (alpha8/code/tw/F015: splits shift 2B..2KB, 1000+ rows resync).
Counts-only tells: same-counts-differ-bytes happens (code-1468 173/49/405/160
both; F070 blk0; alpha64-blk2 tok SAME/lit+len differ).

## (e) TIME RATIO AT FLIPS (tight15, 15 trials; min(med) ns)

| cell | verdict | E05 | E09 | trat |
|---|---|---|---|---|
| code-1467 | IDENT | 27000(29000) | 97000(133000) | 3.593x |
| code-1468 | DIFFER +1 | 27000(28000) | 97000(132000) | 3.593x |
| a64-34632 | IDENT | 187000(237000) | 262000(365000) | 1.401x |
| a64-34633 | DIFFER +1 | 191000(333000) | 266000(267000) | 1.393x |
| L6 | DIFFER +9 | 55000(56000) | 194000(209000) | 3.527x |
| F015 | DIFFER +2 | 175000(178000) | 296000(308000) | 1.691x |
| F070 | DIFFER -1 | 358000(368000) | 607000(1031000) | 1.696x |
| tw-1M | DIFFER -2618 | 3651000(4181000) | 3859000(5522000) | 1.057x |
| F005 | IDENT | 104000(124000) | 236000(241000) | 2.269x |
| a8-1M | DIFFER -17703 | 6241000(7674000) | 6757000(10144000) | 1.083x |
| mix_1M | IDENT | 1167000(1305000) | 1546000(1845000) | 1.325x |

Cost of the different path: ~ZERO marginal. IDENT-neighbor vs DIFFER trat equal
(3.593=3.593; 1.401v1.393). E09 overhead = fixed ~+70us (small inputs: 27v97us)
+ per-match p+1 search (~1.1-1.7x match-rich; fires on IDENT too: mix_1M 1.325x
pays with zero bytes changed). Taking vs ignoring the p+1 candidate is free;
SEARCHING is the cost, gated by match presence (ENCPERF d7 mechanism confirmed).
Noise corrections (7-trial -> 15-trial): sz_tw_1M 0.946->1.057; F005 0.98->2.269;
sz_a8_1M 2.815->1.083. Large-input mins carry box contention; use tight15.

## VERDICT

TRIGGER RULE (L9-vs-L5 IDENT->DIFFER flips iff EITHER fires):
T1 (p+1 candidate): some position p where E09's full hashed p+1 search finds a
match (cheaper distance and/or longer length) that E05's single p+1 probe misses
or rejects, and the lazy cost model takes it. Signature: E09 lr = E05 lr +1,
match starts 1B later. Dominant on text/code/alpha8 (5/9 forensics).
T2 (first-hit/table): some position where E09's 2^21-table first-hit differs
from E05's 2^18-table first-hit (off-by-one on runs, adjacent distances, or far
match >E05 retention ~32K), and the parse takes it. Signature: same lr,
different d. Dominant on runs/zeros/far-repeat (6/9 forensics; L6-family needs
>=3 x 4K zero runs; a64 needs tail completing len-5 far match d=32971).
INERT when: no matches (RAW fallback: rand/alpha256 all sizes), single-match
degenerate (zeros/text/period: 27-310B), or E09's extra candidates all lose the
cost comparison (mix all sizes, crowd/period per ENCPERF, lad2 f<=12/f>=75).
Size/content only gate CANDIDATE EXISTENCE (hash-8 lookahead needs 8B: code flip
at exactly 1468; far match needs tail length: a64 at exactly 34633; entropy band
15-70% zeros Rand-mix). No third mechanism observed in 202 cells.

MECHANISM: E09 = E05 parse + full p+1 search + wider table. Both deltas fire
independently (M1 deferrals + M2 first-hits co-occur across families; 9/9 first
diffs classified, 0 unclassified). Regress (E09 worse: +1..+132 here, +5..+9
ENCPERF) comes from table-rebalance + cascade + split-shift after a locally
better-or-equal pick — the lazy cost model is myopic (per-token accounting,
ignores Huffman table + downstream). Single-token diffs stay contained (recent
reconverges: F070 blk1+2 SAME); early diffs cascade (splits shift, 1000s rows).

PORT-HARNESS IMPLICATION: a byte-identical port MUST implement BOTH paths with
EXACT constants — E05's single-probe p+1 + 2^18-table first-hit rule AND E09's
full-search p+1 + 2^21-table first-hit rule — plus the IDENTICAL lazy cost model
(distance-bit cost, penalties, 39B take-all, backext) because T1/T2 fire on
cost-model comparisons, and T2's first-hit lottery needs the same hash function,
table sizes, chain order, and eviction. Emitting only one path fails byte-identity
on all match-rich content (DIFFER on 11/19 ENCPERF hunt + all own text/code/alpha
families). Non-identical (fast) ports MAY implement one parse, but MUST label it
(S5.9) and MUST NOT use it for conformance gating: E01-beats-E05-style inversions
recur here (E09 loses +132 on textwords64K while winning -17703 on a8-1M).

## UNRESOLVED

- U1 Hash function + chain order + eviction rule (M2 lottery internals): first-hit
  values observed (16383v16384 etc.), function itself not derived. Next: 8B-word
  collision forcing (fixed match count, engineered bucket pile-ups) + first-hit
  readout via terminator-probe blocks.
- U2 E05 p+1 single-probe miss anatomy (which candidate it returns vs E09's): seen
  only as taken/not-taken. Next: p+1 candidate ladder (vary p+1 len 1..40 at fixed
  p + fixed distances; find take/keep boundary per level; solve cost inequality).
- U3 a64 far-match retention curve (at what pos does E05 lose d=32971): single
  tail observation. Next: plant d=32K len-5..64 matches at sweeping positions,
  find E05-blind/E09-sees boundary.
- U4 L6-family count rule generality (3-of-4 zeros): one family, one spacing (4K).
  Next: vary run length (512B..16K) + spacing + count; find minimal (count,length).
- U5 lad2 band edges (12-15%, 70-75%) with NESTED patterns (current non-nested:
  seed-per-cell confounds edges). Next: nested shuffle-master fractions 10..18 +
  66..78 step 1.
- U6 F015 cascade trigger (rep-vs-newdist d6v7 at t999): WHY E05 lacks d6 (probe
  miss vs cost reject) unseparated. Next: isolate t999 context into plant probe.
- U7 Second Apple build (R3.41): all single-build (host 27.0). Next: rerun
  anchors+flips (fast cells) vs sim/ramdisk dylib when a target lane publishes one.
- U8 sz_a8_1M-class large timings remain noisy (6.2v6.8ms tight15, meds 7.7v10.1ms).
  Next: quiescent-box rerun for tight perB.

## RAW LOG + OUTPUT INDEX

- Matrices (14): matrices/{anchors,sizes,flips,flips2,flips3,flips4,flips5,flips6,
  ladder,ladder2,morph1,morph1b,morph2,tight15}.csv (202 rows; cols: name,inb,
  e05_out,sha,min,med,e09_out,sha,min,med,verdict,delta,trat,walks).
- Logs: logs/{anchors,sizes,flips,flips2,flips3,flips4,flips5,flips6,ladder,ladder2,
  morph1,morph1b,morph2,tight15}.log (raw ep2 + walks) + logs/diff_{alpha8_64K,
  code64K,textwords64K,alpha64_64K,fx6_a64_34633,lad2_F015,lad2_F070,lad_L6,
  fx4_code_1468}.log (token diffs) + logs/cp1..cp5.md.
- Tools: ep2.c + ep2 (build: `xcrun clang -O2 -o ep2 ep2.c -ldl`), walk2.py,
  tchan.py, hdec.py, diff_tok.py, gen_anchor.py, gen_size.py, gen_flip.py,
  run_anchor.py. Inputs: inputs/*.bin (210 files). Outputs: out/*.bin (410 files).
- CLEANROOM-LOG.md (inputs consulted/not-consulted). No commits (probe track).
