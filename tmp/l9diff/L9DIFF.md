# L9-vs-L5 differentiation hunt — L9DIFF.md

683 inputs, 210 diffs (30.7%). Own harness + scripts, live host codec, RAW-token reads.
Framing walk: 1366/1366 EXACT (sum==inlen, terminator final). Roundtrip 1366/1366.
Tags: MEASURED / SYMBOL / INFERRED+chain / APPLE-DOC. No web.

## 0. Verdicts on S5.7.c-L9 (UNPROVEN hypotheses, tested)

| Clause | Verdict | Evidence |
|---|---|---|
| L9 lazy does full hashed search at +1 | CONFIRMED, sharpened | L9@+1 sees len 4/5/6 (5/5, 15/15, 5/5-present); L5@+1 blind ≤6 (0/41). Full = short-capable, not just deeper chain |
| L5 +1 = single hash probe | CONFIRMED, width = 7 | L5 takes +1len7 22/22-present, +1len≤6 0/41. Sharp step at 6\|7 |
| Hash table 2^18 (L5) / 2^21 (L9) | CONFIRMED (sizes) | MEASURED scratch math, exact (see §5) |
| hash_bits = floor(log2(size+1))+5, clamp 18/21 (S5.7.d) | NO behavioral effect found | Prefix-controlled ±2 smooth at 8/16/32/64K; b0 bytes identical 18K→69K (crosses 32K/64K steps). Formula wrong OR effect nil — indistinguishable here |
| L9 p-find = L5 p-find ("As level 5") | MOSTLY, 1 exception | see-p agree 137/137; ties agree 45/45; prefix 290/290; presence agree. BUT s3: same pos/len, L5 d=60 / L9 d=9 (3/3 deterministic). INFERRED: L9 p-probe chain-walks (rare extra), L5 head-only. Single instance — mechanism MODERATE |

## 1. What L9 does differently

C1 (dominant). +1 search depth. L5 probes +1 with one 7-gram lookup: misses every
+1 match of len ≤6. L9 full-searches +1 incl short hashes: finds len ≥4. Effect:
L9 skips p (literal) for a better +1 match where L5 commits to p. Every systematic
diff traces to this. Footer signature: L9 fewer tokens/distances, more literals
(e.g. ladder_4096: t 484→472, dis 479→467, lit 1299→1311).

C2 (modulates). Lazy cost. L9 cost-accepts +1 at gain +2/+3/+4 same-sb (15/15,
10/10-present, 17/17), rejects gain +1 same-sb (0/18), accepts gain +1 near-vs-far
(5/5 g7b). L5 accepts whenever it sees (+3/+4: 22/22); threshold below untestable
(blind). L9's cost rule decides the L=4 band (both take p: cost, not blindness).

C3 (rare). P-find chain depth. 1 case (dense_525_s3 t[3]): P=234 len 9, candidates
{9, 60} only. L5→60, L9→9. Systematic tie-break RULED OUT (gen6r 45/45 agree, incl
5 mutual-far). Same-hash ruled out quantitatively (137/137 see-p agree ⇒ same
tables, p<1e-30 vs independent). INFERRED: same table, L9 walks chain, L5 head-only.

C4 (present, behaviorally silent). Table max size 2^21 vs 2^18: exact scratch
arithmetic (E05−2^18×4 = E09−2^21×4 = 339852; E01−E00 = 2^18×4). Zero measured
byte-effect at predicted steps. Growth curve smooth superlinear (see §4), not
stepped — fixed table advantage RULED OUT as growth driver.

C5 (consequences, not causes). Longer blocks (+1–3% dec/block, every multi-block
case) → fewer blocks at scale (6 cases ≥768K) → split artifacts (55K −120 jump =
477 tail bytes migrating b2→b1). 2 mode flips (distances HUFF→RAW, count-driven;
one delta=0, one +1). 23 same-size-different-bytes diffs.

## 2. Decision-level catalog (all from RAW-token replays, distances input-verified)

- s2div1 (dense_525_s2 t[12]): P=330 unique len3@d326. P+1=331 unique len5@d293.
  L5 takes p; L9 literal+len5@+1. +1len 5 <7: L5 blind.
- s2div2 (same, t[21]): P=439 unique len3@d289. P+1=440 unique len4@d105.
  Same shape, len 4.
- s3tie (dense_525_s3 t[3]): P=234 len9, cands {d9, d60} both maxlen exactly 9.
  Tokens/lens identical; dis[3] 1b vs 08. C3 (rare p-pick difference).
- gen5 L-ladder (n=25/L, materialized): div@P: L3 0/25, L4 0/25, L5 15/25,
  L6 16/25, L7 0/25, L8 0/25. After miss-p decomposition (isolated controls):
  L5-lazy takes +1 0/15 (L5), 0/16 (L6), 17/17 (L7). L9-lazy takes +1 15/15,
  16/16-present, 17/17. L4/L3 takes all miss-p path (see-p→take-p both).
- gen7b (cheap-near +1len4): see-p 5/5: L5 takes p (blind-4), L9 takes +1
  (sees-4 + cost-accept). Proves L9 sees len 4; L5 cost-vs-blind separated.
- gen6r p-ties (n=45, +1 tails-only): 45/45 agree (39 near, 5 mutual-far,
  1 mutual-rep). Visibility-luck shared; no systematic tie-break.
- Regressions (10): max +5 (rand_alpha16_16k); rest +1 (incl dense_950_s3:
  distances HUFF→RAW flip costs a byte). No pattern beyond small/high-entropy.

## 3. Size behavior (prefix-controlled, same content)

- delta(N): smooth, no steps at 8192/16384/32768/65536 (±2 sampled).
- d/KB: −0.7 (10K) → −2.7 (65K) → −5.3 (512K) → −8.4 (1M) → −11.8 (2M).
  Superlinear, smooth. Fixed-effect and step models both ruled out.
- OF-08: b0 bytes identical 18K vs 69K total (both levels). No size dependence.
- Splits prefix-causal: b0 dec fixed (16977/17104) for all N≥18432.
- Div threshold (textlike): all identical ≤500B; 100% div ≥4K prefixes.

## 4. Numbers ledger (MEASURED)

- Scratch: dec E00–E09 = 65536 all; enc E00=323468, E01=1372044, E05=1388428,
  E09=8728460; others 0. E09−E05 = 7340032 = 4×(2^21−2^18) exact.
- Selectors accepted: E00/E01/E05/E09 only; all decode under E05.
- miss-p (unique-len3): ~30% (28–40%/batch), same cases both levels (137/137).
- L5@+1 see-rate: len≤6 0/41-present; len7 22/22-present; len8+ 100%.
- L9@+1 see-rate: len4 5/5, len5 25/25, len6 11/11-present, len7+ 100%.
  len3@+1: OPEN. L5 cost threshold below gain+3: OPEN (blind to +1len≤6; accepts +3/+4 when seen).
- M+1/interior-source uses: L5 29/102, L9 30/102 (offset scan: no parity rule).
- Blocks: L9 dec/block +1–3% always (multi-block); counts equal except 6 large.

## 5. Scratch-math detail (table-size confirmation)

E00 base 323468 (no table). E01 = base + 4×2^18 (1048576) = 1372044 exact.
E05 = E01 + 16384. E09 = E05 − 4×2^18 + 4×2^21 = 8728460 exact. Remainder 339852
shared E05/E09 after subtracting respective 4×2^bits. INFERRED chain: exact
integer fit ⇒ 4-byte entries × 2^18 (L5 max) / 2^21 (L9 max) + shared fixed
overhead; +16384 L5-vs-L1 = lazy-chooser state (INFERRED-weak).

## 6. Unresolved (OPEN with data)

- U1 L9@+1 len-3 visibility: needs p-len2 (finder floor unknown; never observed
  fresh len-2 taken). No test available in RAW reach.
- U2 L5 lazy cost threshold: L5 never sees +1len≤6, so accept/reject below
  gain+4 untestable via +1. (Accepts +3/+4 when seen.)
- U3 s3 mechanism formal proof: chain-walk-vs-head INFERRED-MODERATE, single
  instance (1/2914 L5 decisions). No 2nd instance in 45 ties + full scan.
- U4 growth mechanism: superlinear d/KB needs match-length distributions
  (Huffman wall — out of brief: RAW/REPEAT reads only).
- U5 S5.7.d formula: steps absent — formula wrong vs effect nil, inseparable.
- U6 +2 behavior: never isolated (rep uncontrolled); 0/50 divs at L≥7 where +1
  visible to both ⇒ +2 same-or-irrelevant (INFERRED-absence).

## 7. Method (own tools, this dir)

- l9diff_enc.c: dual encode + S2.8 walk + footer/mode parse + RAW/REPEAT token
  dump + byte-compare + roundtrip. Build: xcrun clang -O0 -o l9diff_enc
  l9diff_enc.c -lcompression. Rebuild, never trust binary.
- replay.py: token→input-offset replay; distance recovery by (len, symbol,
  input-bytes) intersection (every resolved distance unique-candidate-checked).
- Isolation method: prefix-identical verified 290/290; +1-disabled controls
  (P+plen mutation, uniqueness re-verified) separate miss-p from lazy;
  p-killed controls separate table-presence from probe-visibility. Perturbation
  checked (2 kill-cands, 24/24 agree).
- Wall: read KICKOFF-CLEANROOM.md, 03-clean-room-re.md (full), 02-format-spec
  §1–1001 (§S1–S5.7+), 10-provenance §133–298 only, via read_file windows.
  No search/grep of LZMESH docs. No writes outside this dir.

## 8. Files

- L9DIFF.md (this), l9diff_enc.c, selprobe.c, scratchprobe.c, replay.py,
  tab_p1.py, sweep.sh, gen_corpus.py, gen2_microtraps.py, gen3_minimal.py,
  gen4_plus1.py, gen5_scale.py, gen67.py, gen6_ptie.py (superseded, unsatisfiable
  filter — kept), gen6r_ptie2.py, gen89.py, missp.py, missp2.py, missp3_gen10.py,
  missp4.py, missp5.py
- corpus*/ (inputs), logs*/ (l9diff_enc outputs). 683 cases total.
