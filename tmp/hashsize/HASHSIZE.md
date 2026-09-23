# HASHSIZE — OF-08 hash-table-size dependence probe

- 650+ encodes. Host macOS 27.0 26A428 arm64. Clang 21.0.0. Python 3.14.6.
- Own harness `enc.c` + `walk.py` + `gen.py` + sweeps. All source this dir.
- No binary work. No web. Tags: MEASURED / INFERRED+chain. No SYMBOL. No APPLE-DOC (Apple docs silent on hash sizing).

## 0. Own framing walk — verified first [MEASURED]

- 36/36 exact. 9 files x 4 sels (e00/e01/e05/e09). Sum ds == in. END on final byte. Zero trailing.
- Degenerate exact: empty `ff`. 1B `00 01 00 00 00 41 ff`. 2B `00 02 00 00 00 41 42 ff`. All sels same.
- Cross-sel decode: all 36 decode under 0xE05 byte-identical. `MATCH_E05=1`.
- Log: `walk_verify.log`.

## 1. Block splits (N=200000) [MEASURED]

- F_text e00: out 109141. ds [16385,32768,62448,62448,25951]. All COMP.
- F_text e01: out 34337. ds [28012,56678,107176,8134]. All COMP.
- F_text e05: out 32251. ds [31973,66351,101676]. All COMP.
- F_text e09: out 32251. ds [31973,66351,101676]. Same ds as e05. Elens differ 10572/10571 + 16329/16330 (interior, same total).
- F_mut e00: out 197227. ds [16385,32768,62448,62448,25951]. Types RAW,RAW,COMP,COMP,COMP.
- F_mut e01: out 61996. ds [16385,58147,125468]. RAW,COMP,COMP.
- F_mut e05: out 59798. ds [16385,59872,123743]. RAW,COMP,COMP.
- F_mut e09: out 59759. ds [16385,59974,123641]. RAW,COMP,COMP.
- F_rand 200k all sels: out 200006. ds [200000]. Single RAW. Level-independent.
- tokenheavy e01: [22242,44595,84693,48470]. e05: [23450,46771,89314,40465]. e09: [23459,46773,89312,40456]. e00: [16385,32768,62448,62448,25951].
- sparsemu e01: [17309,34600,65600,65200,17291]. e05/e09: [17309,34800,66384,66398,15109]. e00: [200000] single RAW.
- Minimal multi-block D0 = 16385. All files/levels. No D0 < 16385 found. 8 content types x 4 sels.
- Log: `blocks_main.log`, `d0sweep.log`.

## 2. Prefix-vs-whole matrix (whole N=200000, sweep 34 n each) [MEASURED]

- Method: K = leading whole-blocks with cum_ds <= n. Kident = first K blocks byte-identical (first kend bytes). fd = first differing byte. Field via own walk.
- 4 files (F_text, F_mut, tokenheavy, sparsemu) x 4 sels x 34 n = 544 encodes. All walks exact.
- Sweep n: 17000,20000,25000,30000,31972-31974,32000,32766-32768,33000,35000,40000,50000,60000,65534-65536,70000,76358-76360,80000,98323-98325,100000,120000,131070-131072,150000,180000.
- Hash unclamped hu = floor(log2(n+1))+5. Clamped hc = min(hu,18) e01/e05, min(hu,21) e09, N/A e00.
- Whole hu=22. hcW: e01/e05=18, e09=21.

### 2a. Counts K>=1

- F_text e01: K>=1 31/34. diff_hash 0 (all hc 18). Same_hash NO 0. All YES.
- F_text e05: K>=1 29/34. diff 0. Same NO 2 (n=31974 D0+1, n=98325 D0+D1+1 — tail-merge, see §4).
- F_text e09: K>=1 29/34. diff_hash 12. YES 11. NO 1 (n=31974 tail-merge, same as e05 control). Same NO 1 (n=98325 tail-merge).
- F_text e00: K>=1 34/34. NA. All YES.
- F_mut e01: K>=1 34/34. diff 0. Same NO 13 (n=17000-35000 fallback single-RAW vs multi, see §4).
- F_mut e05: same as e01. Same NO 13 (same n, fallback).
- F_mut e09: K>=1 34/34. diff 17. YES 4 (n=40000,50000,60000,65534 — first RAW identical, trivial). NO 13 (n=17000-35000 fallback, same as e01/e05 controls). Same NO 1 (n=76360 D0+D1+1 tail-merge).
- F_mut e00: K>=1 34/34. NA. NOs = fallback (same pattern, single vs multi).
- tokenheavy e01/e05: K>=1 32/34. diff 0. All YES.
- tokenheavy e09: K>=1 32/34. diff 15. YES 15. NO 0.
- tokenheavy e00: K>=1 34/34. NA. All YES.
- sparsemu e01/e05: K>=1 33/34. diff 0. All YES.
- sparsemu e09: K>=1 33/34. diff 16. YES 16. NO 0.
- sparsemu e00: K>=1 0/34 (whole single RAW [200000], all prefixes K=0). N/A.
- Overall diff_hash+K>=1: 60 total. YES 46. NO 14. All 14 NO = fallback (13 F_mut) + tail-merge (1 F_text). Each NO has identical same-hash control (e01/e05 same n also NO). Zero hash-attributable NO.
- Log: `prefix_whole.log`, `analyze_pw.log`.

### 2b. Threshold steps L9 (different hc, same K) [MEASURED]

- 32767 step (hu 19→20, hc 19→20): text n=32766(hc19) vs 32767(hc20) vs 32768(hc20). All ds_p=[31973,79x]. All K=1 Kident=YES. fd=5350 (second-block header, different coverage). First COMP block bytes identical across step. Outlen all 5525. No step.
- 65535 step (hu 20→21, hc 20→21): text n=65534(hc20) vs 65535(hc21) vs 65536(hc21). All ds=[31973,3356x]. K=1 YES. fd=5350. Outlen all 10719. No step.
- Same for tok: 32765 7039, 32766 7040, 32767 7041, 32768 7029, 32769 7031. Dip -12 at 32768 within same hc20 (32767 hc20 vs 32768 hc20). Variation within bucket, not across. 65533 13944, 65534 13940, 65535 13941, 65536 13942, 65537 13943. Smooth +1, no step at 65535.
- Sparse: 32765-32769 30181,30182,30183,30185,30186 (+1/+2). 65533-65537 60235-60239 (+1 each). No step.
- 131071 (hu 21→22, hc 21→21 clamped): text n=131070,131071,131072 all K=2 YES. Outlen 21310,21311,21311. No step (same hc, expected).
- Log: `targeted.log` § outlen.

### 2c. Levels vs clamp [MEASURED]

- e01/e05: all n>=17000 hc=18 (clamped). Zero diff_hash cases. All K>=1 YES except fallback/tail (same as e09 controls). No evidence for/against steps below 8191 (untestable, see §5). No divergence above clamp (consistent with clamp, also consistent with no dependence).
- e09: diff_hash 60 cases (hc19/20 vs 21). 46 YES (identical COMP blocks across buckets). 14 NO all fallback/tail (same-hash controls also NO). No hash-attributable divergence. Clamp 21 irrelevant (no dependence below or above).
- e00 (no hash): same fallback/tail NOs as e01/e05/e09. Proves fallback/tail are hash-independent total-size effects.
- Verdict: no level shows hash-specific total-size dependence.

## 3. Same-total-size causality (S2.9.b control) [MEASURED]

- 10 pairs (N,L,suffix) x 4 sels = 40 encodes pairs. All walks exact.
- 38/40 Kident=YES. 2/40 NO. 1 N/A with fd at shared boundary (verbatim proof).
- YES examples: text N200k L100k rand e01 K2 YES fd14636 ds_a [28012,56678,107176,8134] ds_b [28012,56678,68965,46345]. First 2 COMP blocks identical despite 100k differing suffix. Out_a 34337 vs out_b 117285.
- text N200k L100k flip e05: ds_a==ds_b [31973,66351,101676]. K2 YES. fd15928 (third-block interior, footer_offset). Leading 2 identical, third differs interior only. Boundaries same, content differs as expected.
- mut N200k L100k zeros e09: ds_a==ds_b [16385,59974,123641]. K2 YES. fd43111 (third-block bitstream_offset). Same pattern.
- sparsemu e00 single-RAW: K0 N/A. fd=100005 = 5+100000. Exactly first differing input byte in raw payload. Verbatim causality.
- NO cases (2): mut N200k L50k rand e00: ds_a multi [16385,32768,62448,62448,25951] out197227 vs ds_b single [200000] out200006. K2 NO fd1. Same total 200k, same hash (none), yet leading differs via whole-input fallback (B mostly random, per-block would exceed, falls back; A does not). Mut N100k L50k rand e00: same pattern (ds_a multi vs ds_b single). Fallback breaks strict causality.
- Log: `causality.log`.

## 4. Total-size effects that are NOT hash (qualify S2.9.b) [MEASURED + INFERRED]

- Fallback (S5.3 step4): mut prefixes n=17000-35000 single RAW [n] out n+6 vs whole multi [16385,...]. Same in e00/e01/e05/e09. Hash same (e01/e05 hc18) yet NO. Cause: per-block RAW+RAW would exceed single-RAW, encoder emits single. Total-size dependent via total-output comparison, not hash. Transition mut L9: last single n=35768 out35774, first multi n=35769 ds[16385,19384] out35770. Note multi 35770 > input 35769 yet kept (smaller than single 35775). Suggests rule compares vs single size, not vs input. Strength: strong (bisected, deterministic).
- Tail-merge: n=D0+1 or D0+D1+1 merges remainder into previous block instead of splitting. Text L5 D0=31973: n31974-31981 single [n], n31982 [31973,9]. Mut L9 D0+D1=76359: n76360-76367 [16385,5997x], n76368 [16385,59974,9]. Threshold remainder 9 in both (8 merged, 9 split). Same in e05/e09, same-hash and diff-hash. Hash-independent. Strength: strong (two independent boundaries, same 9).
- Chain: fallback+tail occur identically in e00 (no hash) and in same-hash controls → cannot be hash. They explain all NOs.

## 5. Verdicts

- S5.7.d hash_bits = floor(log2(size+1))+5 clamp 18/21 → UNPROVEN, evidence against. [INFERRED, strong]
  - Chain: predicts steps at 32767 (19→20) + 65535 (20→21) for L9. Measured: first COMP blocks identical across both (text 11/11 YES, tok 15/15 YES, sparse 16/16 YES). Outlen flat (text 5525/10719) or smooth (+1). No fd within leading blocks (all fd at next-block header). e00 (no hash) shows same fallback/tail pattern, isolating hash as non-cause. 46/46 non-fallback/tail diff-hash cases YES.
  - 8191 + 16383 steps untestable via leading-block (minimal D0 16385 > thresholds). See unresolved.
- Clamp 18 (e01/e05) vs 21 (e09) → UNPROVEN, no evidence. [INFERRED, strong]
  - Chain: e01/e05 all above 8191 (hc18), all YES (no divergence above clamp, consistent but also consistent with no dependence). e09 shows no divergence across 19/20/21 buckets, so clamp moot. Zero clamp-attributable divergence in 544 encodes.
- S2.9.b prefix-causality → HOLDS with 2 qualifications, else strictly FALSE. [MEASURED + INFERRED, strong]
  - Holds: 38/40 same-size pairs YES. 46/46 diff-hash non-edge prefix-vs-whole YES. Leading COMP blocks byte-identical when K>=1 and no fallback/tail.
  - Qualifications: (1) whole-input fallback (S5.3s4) can cause single-vs-multi divergence at same total (2/40) and prefix-vs-whole (13/34 mut small-n). (2) tail-merge remainder<9 extends previous block (D0+1 cases). Both hash-independent (occur in e00 + same-hash controls).
  - Strict S2.9.b ("causal function of prefix only") is false: counterexamples above. Qualified version ("causal except fallback + tail-merge") holds on all 584 tested cases.
- Levels: none show hash dependence. e00/e01/e05/e09 all show fallback/tail dependence only. [MEASURED]

## 6. Unresolved

- U1: 8191 threshold (hu17→18). Untestable via leading-block: need N1<8191 + N2>8191 both >D0>=16385. Impossible. No method found for same-content different-hash at single-block sizes (same length → same hash; different lengths → different coverage, trivial). Could hash affect single-block interior without affecting leading-block equality? No discriminating test exists. Status: untestable with current method.
- U2: 16383 threshold (hu18→19). Same: need N1<16383 + N2>16383 both >D0>=16385. N1<16383<16385<=D0 impossible. Untestable.
- U3: S5.3s4 exact condition. Observed multi 35770 > input 35769 kept (vs single 35775). Wording "exceeds input size" imprecise. Likely compares vs single-RAW size (input+6) or chooses smaller. Needs dedicated probe (not OF-08 scope).
- U4: Tail-merge rule generality. Observed threshold 9 at two boundaries (text D0, mut D0+D1) levels 5+9. Untested: other files/levels, D0+D1+D2+1, remainder exactly 0 (exact boundary splits clean, observed). Likely universal 9, not proven.
- U5: F_rand single-RAW always (all levels, all sizes). Provides no hash signal (RAW verbatim). Excluded from matrix (trivial). Zero coverage of hash via incompressible data (expected).

## 7. Evidence files (this dir)

- `enc.c`, `enc`: own harness. `walk.py`: own walk. `gen.py`, `verify_walk.py`, `blocks_of.py`, `d0sweep.py`, `run_prefix_whole.py`, `run_causality.py`, `targeted.py`, `analyze_pw.py`: own scripts.
- `walk_verify.log`: 36/36 exact.
- `blocks_main.log`: splits.
- `d0sweep.log`: minimal D0 16385.
- `prefix_whole.log`: 544 rows. `analyze_pw.log`: counts.
- `causality.log`: 40 pairs.
- `targeted.log`: determinism 3/3, outlen, tail 9, fallback 35768/35769.
- All encodes verified decode under 0xE05 byte-identical.
