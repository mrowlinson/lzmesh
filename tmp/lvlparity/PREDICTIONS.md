# LVLPARITY predictions deck — COMMITTED BEFORE PROBES
date: 2026-09-16T21:35Z (local Sep 16 21:35)
side: SPEC-cleanroom lvlparity probe
inputs: KICKOFF-CLEANROOM.md; docs/03 (full, 1200 lines); docs/02 lines 1-1001; docs/10 offset133 limit166. nothing else.
wall: no search/grep on LZMESH docs. read_file offset+limit only. writes only tmp/lvlparity. no commits.
tool: own dlopen harness on /usr/lib/libcompression.dylib + lldb Apple TEXT only. black-box only.

## selector acceptance prediction (P-SEL)
- P-SEL-1: 0xE00..0xE09 all accepted (encode returns nonzero). 0xE0A..0xE0F rejected (returns 0).
- rationale: low byte = level 0..9. KICKOFF confirms 0/1/5/9 accepted. 03 R3.38 asks probe E00..E0F, implies range test.
- falsifier: any of 2/3/4/6/7/8 returns 0, or any of A..F returns nonzero.

## level cluster prediction (P-CLUS) — primary H1
- H1: {L0} {L1,L2,L3,L4} {L5,L6,L7,L8,L9}
- L0 alone (no match finding, S5.7 L0 = literals only).
- L1..L4 = fast path, no lazy (L1 per S5.7; L2-4 alias down to L1).
- L5..L9 = full+lazy (L5 per S5.7; L6-8 alias down/up to L5; L9=L5 except full-search-at-+1 + bigger hash).
- H1a (fallback): {L0} {L1} {L2,L3,L4?} {L5,L6,L7,L8} {L9} — if L9 diverges anywhere small.
- H1b (fallback): L2/3/4 each own cluster (graded effort). ranked less likely.
- L6/7/8 placement prediction: L5-like (identical bytes to L5 on >=95% cells).

## divergence rule predictions (P-DIV)
- P-DIV-1: L0 differs from all on any cell with a matchable run (gains zero from matches). identical to others only on LIT-01/02/03 (empty/1B/2B → raw) and fully incompressible single-raw cells.
- P-DIV-2: L1 vs L5 identical on: lit-only cells, pure runs (rep0, S5.8 rule1 takes as-is), matches L<=8 (both ignore, S3.9.c), matches L>39 (both take immediately, S5.8 rule3), rep-slot matches (rule1, no lazy).
- P-DIV-3: L1 vs L5 diverge ONLY on fresh-distance matches L=9..39 where p+1 or p+2 offers better match (lazy chooser active on L5, absent on L1) or backward-extension applies differently. predict divergence on <=30% cells, concentrated in CHB + T families.
- P-DIV-4: L9==L5 on ALL small cells (<8KB). reason: hash_bits = floor(log2(size+1))+5; for size<~8KB hash_bits<=18 so L5/L9 same table size (clamp 18 vs 21 not reached); full-search-at-+1 only matters when single-probe misses — predict rare/absent on synthetic cells, <=2 cells diverge if any.
- P-DIV-5: T-01(L=8) vs T-02(L=9): all match-finding levels show step (T-01 no gain, T-02 gain ~3B). boundary same across L1..L9 (finder, not chooser).
- P-DIV-6: T-03(L=39) vs T-04(L=40): L5..L9 take-40-immediately; L1 also takes (no lazy anyway) → predict NO L1/L5 divergence here, but C-05 (L=50 at p + better at p+1) shows L1/L5 identical (both take p: L1 no-lazy, L5 rule3) — i.e. long-match cells identical.
- P-DIV-7: backward-extension (7 vs 8): levels identical (extension is pre-lazy, same on L1/L5? uncertain — S5.8 lists it as step 2 of lazy shape; L1 has no lazy so may skip extension → possible divergence). PREDICT: diverge on T-05 (L1 no-extend, L5 extends). low confidence, flagged.
- P-DIV-8: mode selection (RAW<=10, Huffman>=8x) same all levels (post-parse, S5.5) → no divergence from mode logic alone.
- P-DIV-9: block splits identical across levels on small single-block cells (budget same). multi-block cells (D-07 large) may diverge in split points because budget spend depends on parse (literal+len+1+5/dist) → splits can differ even if per-token logic same. flagged.
- P-DIV-10: decode+MOK 100% cells x accepted levels (round-trip exact, MOK = decode len == input len AND memcmp==0).

## cell list — 64 cells, single-block target (<8KB unless noted)
generators deterministic, seeds fixed. prefix = xorshift32(seed) bytes unless noted.
format: ID | family | input construction | predicted pattern (H1)

### LIT 12 cells — predict ALL levels identical except L0-vs-rest on compressible ones; L1..L9 identical
- LIT-01 | lit | empty (0B) | all identical (ff). P: single cluster.
- LIT-02 | lit | 1B "A" | all identical (raw). P: single cluster.
- LIT-03 | lit | 2B "AB" | all identical (raw). P: single cluster.
- LIT-04 | lit | 'A'*21 | all identical (stored threshold edge). P: single cluster.
- LIT-05 | lit | 'A'*22 | all identical (compressed threshold edge). P: single cluster. L0 may differ (no matches → still raw? L0 literals-only could still emit compressed block with literal tokens? uncertain — P: L0 differs, L1..L9 identical).
- LIT-06 | lit | 64B random seed1 alpha256 | all identical (tiny, likely raw). P: single cluster.
- LIT-07 | lit | 256B random seed2 alpha256 | all identical (raw, incompressible). P: single cluster.
- LIT-08 | lit | 1024B random seed3 alpha4 (2-bit alpha, compressible via Huffman but no matches) | P: L0==L1..L9? L0 literals-only still Huffman-codes literals → identical. P: single cluster.
- LIT-09 | lit | 100B sequence 0..99 | P: single cluster (no repeats).
- LIT-10 | lit | 3B "XYZ" | P: single cluster (raw).
- LIT-11 | lit | 512B text ("the quick brown fox jumps "*~14, truncated 512) | P: L0 differs (misses word repeats), L1..L9 identical? word repeats len 3-5 <9 → all ignore → single cluster. P: single cluster (low conf, flag L0).
- LIT-12 | lit | 4096B random seed4 alpha256 (incompressible → whole-input raw fallback S5.3 step4?) | P: single cluster.

### MATCH length sweep 11 cells M-02..M-12 — prefix 512B seed10 + copy prefix[0:LL] (D=512) + suffix 64B seed11. predict boundary at 9.
- M-02 | match-L | LL=2 | P: single cluster (all ignore, len<9; L1 rep0-check irrelevant, fresh dist).
- M-03 | match-L | LL=3 | P: single cluster.
- M-04 | match-L | LL=4 | P: single cluster.
- M-05 | match-L | LL=5 | P: single cluster.
- M-06 | match-L | LL=6 | P: single cluster.
- M-07 | match-L | LL=7 | P: single cluster.
- M-08 | match-L | LL=8 | P: single cluster (just below threshold).
- M-09 | match-L | LL=9 | P: L0 alone (ignores), L1..L9 identical (all take 9B fresh match, no lazy rival). 2 clusters.
- M-10 | match-L | LL=10 | P: same as M-09 (2 clusters).
- M-11 | match-L | LL=11 | P: same (2 clusters).
- M-12 | match-L | LL=12 | P: same (2 clusters).

### MATCH distance sweep 8 cells D-01..D-08 — L=64 fixed (except noted), vary D.
- D-01 | match-D | D=1 run: 'A'*512 + 'A'*64 + suffix | P: L0 differs, L1..L9 identical (rep path, rule1).
- D-02 | match-D | D=2 period2: "AB"*288 (576B) | P: L0 differs, L1..L9 identical.
- D-03 | match-D | D=8: prefix 512 seed20 + copy 64B from (pos-8) | P: L0 differs, L1..L9 identical.
- D-04 | match-D | D=64: same, D=64 | P: L0 differs, L1..L9 identical.
- D-05 | match-D | D=512: same, D=512 | P: L0 differs, L1..L9 identical.
- D-06 | match-D | D=4096: prefix 4096 seed21 + 64B from (pos-4096) + suffix 64B | P: L0 differs, L1..L9 identical.
- D-07 | match-D | D=16384 (LARGE, multi-block risk): prefix 16384 seed22 + 64B from (pos-16384) | P: L0 differs; L1..L9 identical bytes? low conf — splits may diverge. flag.
- D-08 | match-D | D=8 L=600 (long match, length escape ladder): prefix 512 seed23 + 600B run from pos-8 | P: L0 differs, L1..L9 identical (L>39 take-all).

### REP 10 cells R-01..R-10 — recent-distance exercise. base block 256B seed30 as dictionary, then match tokens.
- R-01 | rep | same D=16 ×8: 8 × (16 literals seed31 + 32B match from pos-16) | P: L0 differs, L1..L9 identical (rep0 chain).
- R-02 | rep | alternate D=16,32 ×8 | P: L0 differs, L1..L9 identical (rep0/rep1, rule1 takes rep as-is → no lazy → identical).
- R-03 | rep | cycle D=16,32,48,64 ×6 | P: same (fills recent[4]).
- R-04 | rep | cycle 5 distances 16,32,48,64,80 ×5 (evict recent[3]) | P: same; possible L1/L5 divergence if evicted-dist refind differs (finder depth)? P: identical (low conf).
- R-05 | rep | same D=32 with 5B literal gaps ×8 | P: L0 differs, L1..L9 identical.
- R-06 | rep | rep0 2-byte matches ×16 (L1 fast-path 2B rep0 check): pattern "XY" + ("XY" repeated, D=2)? actually D=2 L=2 chain | P: L0 differs; L1..L9 identical (both take rep0-2B? L5 rule1 also takes rep as-is → identical).
- R-07 | rep | rep matches L=9 D=24 ×8 | P: identical L1..L9.
- R-08 | rep | rep matches L=16 D=24 ×8 | P: identical L1..L9.
- R-09 | rep | rep matches L=40 D=24 ×4 (long rep) | P: identical L1..L9.
- R-10 | rep | mixed rep + fresh: alternate rep D=16 L=20 and fresh D=1000 L=20 ×6 | P: L0 differs; L1 vs L5 MAY diverge on fresh legs (lazy) → P: diverge (flag, med conf).

### T1-boundary 12 cells T-01..T-12 — threshold edges.
- T-01 | T1 | L=8 D=512 (below minmatch): prefix 512 seed40 + 8B copy + suffix | P: single cluster incl L0? all ignore → L0==rest. P: single cluster.
- T-02 | T1 | L=9 D=512 (at minmatch) | P: L0 alone, L1..L9 identical. T-02 smaller than T-01 by ~3B on L1..L9 (S3.9.c), equal on L0.
- T-03 | T1 | L=39 D=256 fresh, with better rival at p+1 (len 45): tests rule3 boundary (39 not >39 → lazy runs) | P: L1 vs L5 DIVERGE (L5 considers p+1, L1 takes p). L0 alone. 3 clusters {L0}{L1..L4}{L5..L9}.
- T-04 | T1 | L=40 D=256 fresh, same rival len 45 (40>39 → take immediately) | P: L1..L9 identical (both take p). 2 clusters {L0}{rest}.
- T-05 | T1 | backward-ext 7: match L=16 D=128 where 7 bytes before p equal 7 bytes before candidate → extendable by 7 | P: DIVERGE L1 vs L5 (L1 skips ext, L5 extends)? low conf. flag. P: 3 clusters.
- T-06 | T1 | backward-ext 8 (beyond 7 cap): same but 8 extendable bytes | P: same as T-05 (both cap at 7 if extend at all). P: 3 clusters, T-06 bytes == T-05 bytes on L5..L9 (cap proof).
- T-07 | T1 | tiny-count Huffman edge: 11 distinct literals + short repeats (count 11, just over RAW<=10)? input 44B pattern | P: single cluster (mode logic level-independent). flag low conf.
- T-08 | T1 | stored/compressed edge 'AB'*11 (22B) vs 'AB'*10+ 'A' (21B)? use 22B 'AB'*11 | P: single cluster or {L0}{rest} (same as LIT-05). P: {L0}{rest}.
- T-09 | T1 | rep0 L=2 (terminator-like): "HELLO" + 2B rep0-able tail? construct: 64B seed41 + copy 2B from pos-1? D=1 L=2 | P: L0 differs?, L1..L9 identical (rep taken). 2 clusters.
- T-10 | T1 | rep L=9 (len_limit 7 escape: code 7 = escape): rep D=8 L=9 (code=7 → escape path) vs L=8 (code 6, no escape) | P: L1..L9 identical (escape coding level-independent). use L=9.
- T-11 | T1 | fresh L=33 (len_limit 31 escape: code 31 = escape): fresh D=300 L=33 | P: L1..L9 identical; L0 differs.
- T-12 | T1 | fresh L=34 (just over escape): fresh D=300 L=34 | P: same as T-11. T-12 one length-byte longer than sub-escape? (escape adds length_bytes). L1..L9 identical.

### CHB chooser 11 cells C-01..C-11 — lazy p vs p+1 vs p+2. construction: dictionary prefix, then fork.
- C-01 | chb | p: L=20 D=200; p+1: L=20 D=300 (tie) → tie-break? | P: L1 takes p; L5 takes p (tie → keep? cost same?) → IDENTICAL? med-low conf. P: identical L1..L9 (flag: tie-break unknown).
- C-02 | chb | p: L=20 D=200; p+1: L=21 (beats by 1, cost? distance bits similar) | P: DIVERGE (L5 switches, L1 stays). 3 clusters.
- C-03 | chb | p: L=20; p+1: L=25 (beats clearly) | P: DIVERGE. 3 clusters.
- C-04 | chb | p: fresh L=20 D=2000 (costly dist); p+1: rep0 L=15 (cheap) | P: DIVERGE (L5 takes rep0@+1 per rule5). 3 clusters.
- C-05 | chb | p: L=50 D=200; p+1: L=60 (better but rule3 takes p immediately) | P: IDENTICAL L1..L9 (rule3). 2 clusters {L0}{rest}.
- C-06 | chb | p: rep-slot L=12 (rule1 take as-is, no lazy even if p+1 better L=30) | P: IDENTICAL L1..L9. 2 clusters.
- C-07 | chb | p: L=15; p+1: none; p+2: rep0 L=20 (rule7 +8 penalty test) | P: uncertain; P: DIVERGE? low conf. flag. guess L5 takes p+2 if 4*(20-15)>8+? → takes. L1 stays. P: 3 clusters (low).
- C-08 | chb | p: L=12 D=A; p+1: L=30 D=B where B only findable by full search (rare hash)? approximate: B at far distance 8000 with short context | P: L9 vs L5 DIVERGE (only cell where L9≠L5 predicted, low conf). else L1 vs L5 diverge too. P: {L0}{L1..L4}{L5..L8}{L9}? or {L0}{L1..L4}{L5..L9} if single-probe finds it. flag.
- C-09 | chb | p: L=10 D=100; p+1: L=14 D=100 (same dist, beats by 4, cost 0 extra?) | P: DIVERGE (4x weighting: 4*4=16 > cost? likely switch). 3 clusters.
- C-10 | chb | p: L=25 D=5000 (far, costly); p+1: L=26 D=16 (near, cheap) | P: DIVERGE strongly. 3 clusters.
- C-11 | chb | p: no match (literals); p+1: L=20 | P: IDENTICAL? (rule1: no match at p → take as-is = literal, then match at p+1 next iter — both levels same). P: 2 clusters {L0? L0 also same here? L0 never matches so at p+1 L0 emits literals while rest match → L0 differs}. 2 clusters.

## L6/7/8 placement (P-678)
- P-678-1: L6==L5 byte-identical on all 64 cells.
- P-678-2: L7==L5 byte-identical on all 64 cells.
- P-678-3: L8==L5 byte-identical on all 64 cells.
- P-678-4: L2==L1, L3==L1, L4==L1 on all 64 cells.
- falsifier: any cell where fnv differs within predicted-identical set.

## divergence-cell parse prediction (P-PARSE)
- first divergence between L1-cluster and L5-cluster on CHB cells will be at first lazy-eligible token (token index small, <8). block-parse: same literal_count? different token bytes (different lit_short/len_short/new_dist), different distance_count or distance symbols. byte_region vs bitstream sizes shift.
- T-03: divergence token = the L=39 token (L1 emits len 39 fresh; L5 emits 1 literal + len45 fresh or rep).
- transcript per divergence cell: input spec + fnv per level + sizes + first-diff token decode.

## decode/MOK prediction
- P-MOK: 100% cells × accepted levels decode to exact input (MOK=1). no truncation. scratch NULL (library allocs).

## confidence ranking (high→low)
1. single-cluster on LIT-01/02/03/06/07/09/10 (raw/degenerate). 2. L0-alone elsewhere. 3. M-02..M-08 single cluster. 4. L9==L5 small. 5. CHB divergences (direction known, exact flip point unknown). 6. T-05/T-06 backward-ext (mechanism uncertain on L1). 7. C-01 tie-break (unknown). 8. D-07 multi-block (split parity unknown).

## STOP conditions
- forbidden contact (any read outside allow-list) → STOP + report, no writes.
- >50% MOK failures → harness bug, STOP, fix, re-run (predictions stand, log amend).
- selector probe contradicts P-SEL → record, continue with accepted set, clusters re-mapped.

committed: predictions frozen before first probe byte. probe logs will carry START timestamps after this file mtime.
