# HASHMISS — missed-match probing, live host codec 0xE05 vs 0xE09

Scope: which input-present matches finder MISSES (literals despite profitable match).
Tools (all own, this dir): enc_probe.c, walk_parse.py, analyze_query.py,
gen_crowd.py, gen_far.py. Decisions from token bytes, RAW/REPEAT-mode only;
HUFFMAN blocks tolerated as opaque spans (query-overlap => UNREADABLE, aggregates used).
Tags: [MEASURED] own black-box bytes; [INFERRED chain=>x] fit + reasoning;
[APPLE-DOC]/[SYMBOL] unused (no binary work, no web).

## 0. Controls [MEASURED]

- 150+ streams walked, 150+ walk_ok=True, 0 failures. sum_ds==orig always,
  terminator on final byte, 0 trailing. Basics: empty=>`ff` (1B); "A"=>7B;
  "AB"=>8B; A*16 raw; A*22 compressed (stored/compressed edge 21/22).
- dec_scratch 65536 both selectors; enc_scratch 1388428 (0xE05), 8728460 (0xE09).
- First-byte rule + terminator clamp verified: last-token +2B phantom clamped
  to decoded_size on every single-match block (replay exact after clamp).
- Min-match (isolated dup, run filler, both selectors identical):
  L=2 MISS (gain 0); L=3 FOUND gain -3; L=4 -2; L=5 -1; L=6 gain 0;
  L=7 +1; L=8 +2; L=9 +3; L=10 +4; L=12 +6; L=16 +10; L=24 +18; L=32 +26.
  Encoder takes fresh matches from L=3 even when unprofitable (L=3..5 cost extra).
  Break-even L=6, profitable L>=7. No L5/L9 difference (26/26 identical).

## Q1. Many-candidate crowding (same-hash N, 8B prefix unless noted)

- N=2..8, pad128, qlen41, target LAST (nearest): FOUND single 41B, 14/14 runs,
  both selectors, all N. [MEASURED]
- N=2..8, target FIRST/MIDDLE (older): FOUND-SPLIT(2) 8+33 (P via MRU 8B to
  nearest non-target, body 33B to target via distinct shifted hash), 26/26 runs,
  both selectors. 1 variant (N=7,tgt=3): 9B starting 1B early (backward extension),
  still split. [MEASURED]
- 0 full literal misses at N<=8 (query always fully matched, 1-2 matches).
  L5/L9 identical 40/40 runs. [MEASURED]
- Nested multi-profitable (lengths 9,10,..,44/45, N=3..5): longest-nearest =>
  single 43/44/45B (3/3); longest-oldest => split 9+34/35/36 (3/3 L5, 2/2 L9 same).
  Among same-hash profitable candidates MRU (nearest) wins at that position;
  longer older shadowed, recovered 1 step later (fragmented, 0 literals). [MEASURED]
- N=16/32/64 aggregates (single-block HUFFMAN tokens, counts+sizes only):
  gains vs query-random baseline 33..39B (full 41B-query savings => query FOUND);
  target-last gains 36..39 (single cheaper), target-first 33..34 (split costs
  extra token). tc_dup = N+3 (tgt first: 11,19,35,67), N+1 (tgt last: 9,17,33,65);
  tc_base = tc_dup-2/-1. tc scales ~N => inter-candidate 8B shorts taken ~100%
  even at N=64. L5/L9 identical 16/16 (gains, tc, enc bytes). [MEASURED]
- Prefix-length sweep (N=4, target oldest, 0xE05, seeds 1-2):
  plen 3,4,5,6 => single 41B clean, 8/8 (NO crowding).
  plen 7 => PARTIAL 1-lit + 40B match, 2/2 (lazy skip: MRU 7B at Q vs 40B at Q+1).
  plen 8 => split 8+33, 2/2 (+40 runs above). [MEASURED]
- Seeds robustness plen8 N=4 (seeds 2,3,5): split/single pattern holds 6/6. [MEASURED]
- Short-query limit: mlen 10/12/16 sparse-random => whole-raw block (finder
  unobservable, block economics, NOT a finder miss); mlen 24 => split/single
  as mlen 41. [MEASURED]
- VERDICT Q1 [INFERRED chain=>MRU-only single-probe table]:
  chain = target-oldest always split (41B invisible at Q, 8B MRU taken) +
  target-nearest always single (41B visible) + nested longest-oldest split 9+rest
  + plen<=6 clean / plen>=7 interference + min-3 taken.
  => lookup returns most-recent same-hash only, no chain walk; longer older never
  preferred at same position. Strength: strong (60+ consistent runs, both levels).
  Crowding to N=64 => FRAGMENTATION (extra token, +2..5B cost), ZERO full misses.
- Task premise note [INFERRED chain=>hash key 8B, "3-byte hash" unsupported]:
  chain = plen3..6 zero interference (8/8 single) + plen7 skip + plen8 split.
  => primary lookup key 8B. A 3B-shared set does NOT crowd. Strength: moderate
  (plen7 skip admits alternate multi-hash readings; 8B primary fits all splits).

## Q2. Occupancy contrast (same 4KB match, filler varies) [MEASURED]

- zeros filler (1 distinct hash): FOUND clean single 4096B at D =
  4K,64K,256K,1M,16M-4K,16M+4K (Q-C to 16781312), 6/6 L5 + 6/6 L9. enc ~4410
  regardless of n (zeros run ~free). [MEASURED]
- text filler (period 45B, ~45 hashes): D=1M FOUND single 4096B both levels,
  enc 4733. [MEASURED]
- random filler (many hashes): PARTIAL head-miss at every D tested 4K..8M:
  D=4K: 22+4074 (12/12 seeds IDENTICAL bytes/counts => structural, not lottery);
  D=64K: 20+4076; D=256K: 4+4092; D=1M: 4+4092; D=2M: 152+3944; D=4M: 43+4053;
  D=8M: 87+4009. L5/L9 byte-identical at all D<=8M (14/14). [MEASURED]
- Head miss = 4..152B literals at match head despite profitable 4KB input match,
  remainder via shifted hash. Same bytes found-clean at low occupancy.
  => systematic occupancy-driven miss pattern (collision/MRU shadowing). [MEASURED]
- VERDICT Q2 [INFERRED chain=>truncated-hash MRU slots]:
  chain = low-occ clean at ALL D (window/span ruled out) + high-occ head miss at
  ALL D + miss length content-independent at small D (12/12 same) but
  content/D-dependent at large D + zeros-16M clean vs random-16M L5-miss.
  => distinct-content hash truncation collides filler onto query slots; per-slot
  MRU shadows candidate until shifted key escapes. Strength: moderate-strong
  (pattern systematic; exact slot/hash function not derived).

## Q3. Far eviction + L5/L9 contrast (random filler, 4KB match) [MEASURED]

- D<=8M: PARTIAL both levels, byte-identical (enc + verdict): 4K,64K,256K,1M,
  2M,4M,8M. No L5/L9 difference anywhere below 12M (100+ runs total study). [MEASURED]
- 12M (Q-C=12587008): DIVERGE. seed1: L5 3670+426 vs L9 3860+236 (same blocks,
  L5 match starts 190B later). seed2: L5 whole-raw MISS (enc=n+6, 0 savings) vs
  L9 PARTIAL 4085+11. Direction consistent 2/2 (L9 finds more). [MEASURED]
- 16M+4K (Q-C=16781312): L5 whole-raw MISS 2/2 seeds (enc=n+6); L9 PARTIAL 2/2
  (3920+176 s1, 3984+112 s2). First full-miss regime, L5 only. [MEASURED]
- Exactly 16M (Q-C=16777216): BOTH PARTIAL identical 4028+68, enc identical.
  L5 lottery win at LONGER distance than its 16M-8K/-4K misses (both whole-raw
  MISS L5; L9 PARTIAL 4095+1 / 4033+63 there). => distance NOT the driver;
  occupancy lottery across filler content/block alignment. [MEASURED]
- 16M+4K zeros: BOTH FOUND clean single 4096B (enc 4411). Window covers
  >=16781312 for both levels; random-16M L5 miss is table eviction, not span. [MEASURED]
- Combined per-slot16 x global-1M (16 clustered 4KB same-P candidates + 1MB pad,
  target oldest): FOUND-SPLIT 8+4088, gain 3962 (~full 4KB savings), L5/L9
  identical. MRU split persists under load; no interaction full-miss. [MEASURED]
- VERDICT Q3 [INFERRED chain=>oversubscription eviction, onset ~12M L5]:
  chain = zeros-clean to 16.78M both (no span limit) + random identical to 8M +
  12M L5-worse/L5-miss 2/2 + 16M L5-miss/L9-found 2/2 + 16M-exact L5-win (lottery,
  not edge) + table sizes 2^18 L5 (64x over at 16.8M) vs 2^21 L9 (8x).
  => L5 miss-rate exceeds L9 at >=12M random (48x+ over); L9 holds to 16M+.
  No fixed span; misses are occupancy lottery with level-dependent odds.
  Strength: strong for contrast existence + onset band; moderate for exact odds
  (few seeds at 12-16M; each run ~17MB).

## Miss-pattern catalog (which input-present matches go literal)

1. MRU fragmentation (split): older-longer same-hash shadowed by newer-shorter;
   8+33 / 9+rest / 8+4088; 0 literals, +1 token cost. N=2..64+, low+high occ. [MEASURED]
2. Head-partial: 1..426B query-head literals + remainder matched; random filler
   all D 4K..16M; magnitude grows with oversubscription (L5>L9 at >=12M). [MEASURED]
3. Whole-raw full miss: 4096B query fully literal via block fallback after finder
   eviction (0 savings, enc=n+6); L5-only at >=12M random (3/5 near-16M cases +
   12M s2); L9 finds all same inputs. [MEASURED]
4. 1B lazy skip (plen7): 1 lit + 40B; MRU-7B at Q vs 40B at Q+1, deliberate lazy
   choice under shadowing (Q's 41B invisible). Distinct from collision lottery. [MEASURED]
5. Non-miss whole-raw (sparse short, mlen<=16): block economics hide finder;
   do NOT count as finder misses. [MEASURED]

## Ruled out [MEASURED unless noted]

- 3B-hash crowding: none (plen3 clean 4/4). [MEASURED]
- Chain walk / best-of-N: none (older-longer never preferred at same position,
  40+ splits). [INFERRED chain=>splits, strong]
- Fixed distance span <=16M: none (zeros clean 16781312 both levels). [MEASURED]
- L5/L9 behavioral difference below 12M input: none (100+ runs byte-identical
  encodings+verdicts across N, plen, D, seeds). [MEASURED]
- Per-slot crowding full-miss to N=64: none (gains 33..39 stable, tc~N). [MEASURED]

## Unresolved

- U1: head-miss mechanism at small D (22B constant 12/12 seeds D=4K): parser skip
  vs correlated-hash vs insertion-start-22 vs lazy artifact. Needs stride/phase
  tests (shift Q by 1..32, candidate pos 0 vs 1K) + distance-value decode.
- U2: short-query (<=16B) crowded finder decisions masked by whole-raw fallback.
  Needs decoy-forced compressed blocks to expose finder.
- U3: N>64 per-slot (untested); HUFFMAN tc/gain aggregates could extend cheaply.
- U4: exact hash/slot function (content hash? truncation? insertion stride?).
  plen7-vs-8 + min-3-taken + no-plen3-crowding jointly unexplained; dedicated
  hash-width track owns this.
- U5: L5 near-16M lottery odds (16M-8K/-4K miss vs 16M-exact found, 1 seed each).
  Needs 4+ seeds per point for miss-rate numbers.
- U6: distance values never decoded (suffix bits in Huffman lanes unparsed by
  design); "which candidate" inferred via lengths/positions, not distances.
  Exact-distance confirmation would need a lane/Huffman reader (out of brief).
- U7: tail-match / block-terminator interaction (phantom-2B clamp assumed from
  replay fit; alternative terminator semantics not excluded).
