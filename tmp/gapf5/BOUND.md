# GAPF5 BOUND + PREDICTIONS — committed BEFORE any model run
Style: terse fragments.
Timestamp: 2026-09-17T00:05Z (pre-run commit; checker logs timestamped after).
Dir: LZMESH-cleanroom/tmp/gapf5/ ONLY. No commits.

## Allowed inputs (exhaustive)
- KICKOFF-CLEANROOM.md (full, 151 lines).
- docs/03-clean-room-re.md (full, 1200 lines, 2 windows).
- docs/02-format-spec.md lines 1-1001 ONLY (2 windows: 1-500, 501-1001). NOT beyond.
- docs/10-provenance-and-licensing.md ONE window offset133 limit166 ONLY. No second window. No re-read.
- sibling OURS: LZMESH-cleanroom/tmp/opensweep/GAPTABLE.md (full, 339 lines).
- files created here. Nothing else. Zero forbidden contacts to this point.
- No search/grep/rg on LZMESH docs. No reads outside allow-list. No git.

## Task restatement (from brief + GAPTABLE only)
- GAP-13-F5: rep-tie impossibility proof-via-port.
- Port known finder (6B/4B/3B + insert-at-visited + skip-parity + recents) to scratch model.
- Bounded-model-check small inputs for equal-length rep-tie construction.
- Verdict PROOF or CONSTRUCTION + Apple cross-check (decode+MOK) per construction.

## Definitions (operational; no CRs read)
- pos: parse position (byte index into input). Start pos=1 per S5.3 (first byte literal).
- recents R[0..3]: init {1,1,1,1} per S3.12. Update move-to-front per S3.12.a sel rule.
- match_len(p,d): bytes matching input[p:p+L] vs input[p-d:p-d+L], capped by remaining (n-p). d valid iff 1<=d<=p.
- REP-TIE strict: at visited pos p, exists i<j with R[i]!=R[j], both valid, L_i==L_j==L, L>=MINLEN, and both tie for best rep length (max over valid rep slots). Distinct-distance requirement excludes trivial duplicate-value ties (e.g. init {1,1,1,1}).
- REP-TIE loose (diagnostic): any distinct-distance equal-L pair, not necessarily best. Superset. Used to separate combinatorics vs reachability.
- MINLEN thresholds: L2 (>=2, format min S3.9.b) and L9 (>=9, encoder-useful S3.9.c). Report both. Primary: L2 (weakest => strongest proof if zero). Encoder-relevant: L9.
- visited: pos queried by finder. Two extremes (skip unknown): NOSKIP (all pos visited, superset) and SKIP1 (after miss/no-take, skip p+1; parity-like; documented assumption, not sourced).
- reachability: R trajectory from deterministic parse simulation (see model). Over-approx variant: ANY-R (any tuple reachable; combinatorics-only ceiling).

## Model assumptions (sourced line by line; gaps explicit)
- recent init/update: S3.12 + S3.12.a move-to-front. Sourced.
- parse start: pos=1, first byte literal: S5.3 step2. Sourced.
- take-as-is if rep: S5.8 step1 ("If no match found, or match uses rep slot, take as is"). Sourced. Interpretation: finder returns best rep + best new; if best-rep exists (L>=2?) and (no new or rep wins?), take rep immediately, no lazy. Ambiguity: rep-vs-new comparison rule unsourced within 1-1001 (cost formula S5.8 step4 referenced but arithmetic deferred to S6 beyond 1001, FORBIDDEN). Assumption A1: rep wins iff L_rep>=L_new (length-only; cost ignored). Documented gap. Variant: REP-ALWAYS (any rep L>=2 beats any new) to bound.
- backward-ext-7 / long>39 / +1/+2 lazy: S5.8 steps2-8 shape. Sourced shape, constants 7/39 sourced as byte-identity per S5.8.a but arithmetic unsourced. Assumption A2: model implements steps1-3 only (rep-take, backext-7, long>39-take); steps4-8 (cost/lazy) collapsed to "take current" (no lookahead). Rationale: over-approx for reachability? No — under-approx lazy diversion. Recorded. Mitigation: ANY-R ceiling covers any lazy choice.
- new-min-9: S3.9.c encoder min useful 9 (hashes 8B words, 9 look-ahead). Sourced. Assumption A3: new candidates with L<9 never taken (but still in hash for future? yes, insert still happens). Finder hash availability: 6B/4B/3B per brief/GAPTABLE B9 (unsourced detail). Assumption A4: hashed variant requires L>=3 to insert/query (3B floor); perfect variant finds all L>=2. Both implemented; compare.
- insert-at-visited: per brief/GAPTABLE. Assumption A5: hash tables insert key(input[p:p+k]) -> p ONLY at visited p. Skipped p leaves stale entries. Implemented in HASHED variant with dict tables (no eviction/collision modeling; unbounded dict = over-approx vs sized 2^18/2^21 S5.7.d; eviction would only remove candidates, so unbounded is superset for reachability).
- skip-parity: per brief/GAPTABLE. No detail in allowed 1-1001. Assumption A6: SKIP1 (skip p+1 after literal/no-take). NOSKIP as superset. Both run.
- hash_bits size dependence S5.7.d: total-size dependent. Ignored (unbounded dict superset). Recorded.
- block budget/split S5.4, mode selection S5.5, bit-writing S5.6: irrelevant to finder-level tie (intra-block parse). Ignored. Recorded.
- recent-restore-on-raw S3.12.c, recents-across-blocks S3.12.b: irrelevant within single small parse (no block split at n<=14; budget 16K unspent). Recorded.

## Model variants (4 + ceiling)
- V1 PERFECT+NOSKIP: brute-force longest new (all d, L>=2), visit all, A1 length-only rep-vs-new.
- V2 PERFECT+SKIP1: same finder, SKIP1.
- V3 HASHED+NOSKIP: 6B/4B/3B dicts + insert-at-visited, query longest among hash hits + rep direct, visit all.
- V4 HASHED+SKIP1: hashed + SKIP1.
- V0 ANY-R ceiling: combinatorics only (any R tuple allowed). Counts tie shapes ignoring trajectory.
- Each V1-V4 x2 take rules: A1 (rep iff Lrep>=Lnew) and REP-ALWAYS. Total 8 sims per input + V0.

## BOUND (exhaustive; committed)
- B-BIN: alphabet {0x41,0x42} ('A','B'), ALL inputs lengths 1..14 exhaustive. Count sum 2^n = 32766 inputs. All pos 1..n-1 per input.
- B-TER: alphabet {0x41,0x42,0x43}, ALL inputs lengths 1..8 exhaustive. Count sum 3^n = 9840 inputs. All pos.
- Total 42606 inputs x 9 sim configs = ~383k parse sims. Trivial compute.
- No sampling, no pruning. Seeds N/A (exhaustive). Pos exhaustive.
- LIFT (non-exhaustive, AFTER exhaustive): if model tie found but n<=14 in raw-block regime (per 03 §7.8 n<=21 stored), lift smallest cores to compressible size (80..600B, periodic + mutation) via guided search (random/periodic, <=20k candidates) for Apple compressed-block observability. Separate log. Not part of exhaustiveness claim.

## PREDICTIONS (quantitative; committed pre-run)
- P1 combinatorial (V0 loose L2): >50% of B-BIN n>=6 inputs contain >=1 distinct-distance equal-L>=2 shape. Rationale: runs/periods force equal suffix matches.
- P2 reachable strict L2: >=1 construction within B-BIN. Smallest predicted shape: periodic length 8..12 with single mutation seeding 2nd distance, e.g. ABAB-family. Predict count V1-A1: 10..500 inputs with >=1 strict tie (loose upper bound; strict rarer).
- P3 reachable strict L9: ZERO within bound (need L>=9 + distinct recents + remaining>=9; n<=14 leaves ≤5 window for setup; ternary n<=8 impossible by length). Predict 0 across all V1-V4.
- P4 variant robustness: if P2 holds, >=1 strict-L2 tie survives in ALL V1-V4 (skip/hash do not eliminate all). Predict V3/V4 counts <= V1/V2 (hash misses remove some trajectories) but nonzero.
- P5 Apple observability: B-BIN/B-TER exhaustive ties (n<=14) will ALL be raw-block regime (Apple tag 0x00 + ff, no tokens). Predict 100% raw for n<=21 spot-check. Hence direct Apple tie-break observation requires LIFT. Predict LIFT finds >=1 compressible (tag 0x01) input with all-RAW/REPEAT modes (counts<=10 => RAW per S5.5) allowing own S2/S3 token dump without Huffman.
- P6 MOK: decode+MOK = (a) Apple encode->decode round-trip byte-identical (decode OK) + (b) own S2/S3 RAW/REPEAT token dump of Apple bytes reproduces input (MOK = model-output-kind: replay OK) + (c) tie-pos rep_index observed vs predicted (pred=meas if match, else MISMATCH recorded, no hiding).

## Verdict criteria (pre-committed)
- CONSTRUCTION iff >=1 strict-L2 reachable tie in V1-V4 exhaustive + >=1 LIFT input with Apple compressed block + decode OK + replay OK + tie-pos observed (pred=meas or explicit mismatch). Report smallest exhaustive core + smallest Apple-observable lift separately.
- PROOF iff ZERO strict-L2 reachable ties across ALL V1-V4 exhaustive (both take rules) + V0 loose nonzero (sanity: combinatorics allows ties, reachability forbids) + argument beyond bound (recents/take-as-is invariant; see GAPF5.md). L9-only zero is NOT proof (length artifact); must be L2 zero.
- Else PARTIAL (e.g. exhaustive tie but no Apple-observable lift): report as CONSTRUCTION-MODEL-ONLY + unresolved lift, no proof claim.

## Cross-check harness (own only)
- C dlopen libcompression (/usr/lib/libcompression.dylib), dlsym compression_encode_buffer/decode_buffer, selectors 0xE05 (+0xE00/0xE01/0xE09 spot per S5.7.a). No other libs. Source in gapf5/.
- Python S2/S3 RAW/REPEAT tokdump per Part A 1-1001 ONLY (S2 block walk, S2.5 footer, S3.9 tokens, S3.10 len esc, S3.11 dist, S3.12 recents, S4.1 first-byte, S4.4 overlap). No Huffman decode (fail-closed on HUFFMAN mode: record UNDUMPABLE, no guess).
- Every construction claim gets Apple row: input-sha, enc-len, tag-walk, decode OK?, replay OK?, tie-pos pred vs meas.

## Logs to produce
- bound-predictions: this file (pre-run).
- model.py + model.sha256 (own code).
- exhaustive-bin.log, exhaustive-ter.log (counts, first 20 constructions, timing).
- lift.log (if any).
- apple.csv (per-construction Apple rows).
- GAPF5.md (verdict + evidence lines + unresolved).

## Risks / unresolved pre-declared
- U1 take-rule A1/A2 unsourced (S6 beyond 1001 forbidden). Mitigated by dual take rules + ANY-R ceiling.
- U2 skip-parity exact rule unknown. Mitigated by NOSKIP superset + SKIP1.
- U3 hash eviction/collision/size unsourced in bound. Mitigated by unbounded-dict superset.
- U4 MOK observability requires RAW/REPEAT-only Apple blocks; Huffman blocks undumpable without B2 tooling (out of scope). Fail-closed.
- U5 n<=14 raw regime means exhaustive ties not directly Apple-observable; lift is heuristic, not exhaustive.
