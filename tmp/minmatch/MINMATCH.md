# MINMATCH — min-match mechanism probe (clean-room black-box)

Host: macOS 27.0 26A428, arm64. Selectors via `compression_encode_buffer`.
Harness: `mm_probe.c` (own C) + `walk.py`/`sweep_gain.py`/`sweep_rep.py` (own Python).
Corpora: HEAD `A`*H + P1(random) + GAP + P2 + TAIL(random32); CTRL = P2 random.
P1 fixed 40B (8B for D<40); D = P1-start to P2-start; TEST P2 = P1[:L].

Framing [MEASURED]: own walk (00:+5+u32, 01:+u16@7+10, FF end) exact on
400+ streams: sum raw_size == input len, terminator on final byte, 0 trailing.
Single comp blocks, modes RAW/REPEAT, tokens read from byte_region directly.
Scratch 65536/1388428 [MEASURED] (matches 03 expectation). Determinism: True [MEASURED].

## 1. Gain curve E05, D=512, H=256, seed1234 [MEASURED]

L test/ctrl gain tc test_toks (ctrl 07c0, tc2, dc0 throughout)
1 574/574 0 2 07c0 (miss)
2 575/575 0 2 07c0 (miss)
3 581/576 -5 3 07e1c0 (HIT, len_short 1 -> len 3, dc1)
4 581/577 -4 3 07e2c0
5 581/578 -3 3 07e3c0
6 581/579 -2 3 07e4c0
7 581/580 -1 3 07e5c0
8 581/581 0 3 07e6c0 (break-even)
9 581/582 +1 3 07e7c0
10-32: test 581 flat, gain +1/L (L32: 581/605 +24, tok 07fec0)
33 582/606 +24 3 07ffc0 (STALL: len_short 31 escape, +1 len byte)
34-40: gain +1/L (L40: 582/613 +31, lens ..07.., match 40)
Modes [0,0,0,1], dists 37, bslen 5 whenever hit; [0,0,0,0] bslen 0 on miss.

Step = L3 (decision). Break-even = L8 (gain 0), gain>0 at L9.
Prior "no gain L<=8" = break-even, NOT decision. Matches taken at L3-7
despite -5..-1 gain [MEASURED]. No step at 14 (linear +1/L, 5 seeds).
Only stalls: fresh L33 (5-bit len escape), rep L9 (3-bit len escape).

Multi-seed D512 L3/4/5 hit 19/20 (miss seeds 101/9999), L8/9 20/20 [MEASURED].
Miss = gap-dependent: fixed P1/P2/TAIL seed101 + 10 gap variants -> 10/10 hit
(orig gap miss). Eviction, not rule [INFERRED: gap-only change flips decision].

Near D=10..48 (P1N8): min 3, all [MEASURED]. Floor 3 for D<=512.

## 2. Fresh vs rep [MEASURED]

Rep layout: +P2(=P1,40B @D, sets recent0=D) +GAP2(D-40) +P3(=P1[:L]) +TAIL.
E05 D512: L0-1 tc3 (miss); L2 tc4 07ffc0c0 (HIT: 3rd tok c0 =
rep0 len_short 0 -> len 2, NON-TERMINATOR, followed by terminator c0).
L3: 07ffc1c0 (rep0 len 3). L4-8: c2-c6 exact. L9+: c7 escape.
Gain: L2:0, L3:+1, +1/L (rep overhead 1 tok +1 len byte; no distance).
E01 D512 rep: IDENTICAL (L2 hit 07ffc0c0). Rep-0 min 2 both levels.
L2 real rep-0 outside terminators: YES (bytes above; roundtrip ok).

Rep-1 (B/C run gaps, D512-16K): L2,3 miss; L4 hit (tok 0a = rep1 len 4).
D512 L3 hit as FRESH (21, dc2), not rep-1 -> rep-1 min 4 [MEASURED, 1 seed].
Far rep-0 random-gap D4096: L2-4 miss, L5+ hit-but-truncated (P2 40B ->
36B starting +4; P3 5B -> 2B starting +3) = eviction [INFERRED].

Fresh vs rep minima DIFFER: fresh 3, rep-0 2 (near). Rep bypasses hash
finder (byte-compare at known distance) -> reaches format min [INFERRED].

## 3. Level contrast, D512 seed1234 [MEASURED]

E00: tc1 always (tok c0 alone), modes [2,1,0,0], gain +-1 noise. NO matches.
E01: L1-5 miss (tc2, g0); L6+ hit (L6 581/579 -2 07e4c0; L9 581/582 +1).
  Step 6, stable 6/6 seeds (1,42,1234,9999,100,101). No misses.
E05: step 3 (above). E09: identical to E05 (L3 -5 .. L9 +1, same toks).
Tokens same shape across levels for same L (E01 L9 e7 == E05 L9 e7):
levels change finder/rule, NOT grammar [INFERRED]. S3.9.b/c split valid,
S3.9.c numbers wrong (see below).

## 4. Distance interaction [MEASURED clean B-gaps; E05]

L3: D<=4095 hit (5/5; 4032 hit), D>=4096 miss (0/5). Exact: 4095/4096.
L4: D<=65535 hit, D65536 miss. (32K hit.)
L5: D<=1048575 hit, D1048576 miss. (256K/512K hit.)
L6+: D16777216 hit. L40 @20M hit (window >20M, ancillary).
E09 spot: L3 4095/4096 same; L5@512K hit; L6@16M hit. Same tiers.
E01: L<6 never (3/4/5 miss @512); L6 @512/1M/16M hit. No tiers above min.

RULE [INFERRED chain: 4 exact power-of-2 boundaries, 2-5 seeds each]:
fresh match requires D < 16^L i.e. dist_bits <= 4*L (E05/E09):
L3<4K(2^12), L4<64K(2^16), L5<1M(2^20), L6+<=window(2^24).
E01: L>=6 full window. E00: none.

Random-gap EFFECTIVE thresholds (seed1234, eviction-confounded) [MEASURED]:
D64-512:3; D1024:5; D2048:9 (0/10 @8, 10/10 @9); D4096:~15-16;
D8192:~32-40 (fuzzy: L32 7/10). Non-monotonic (D6144 <=13 < D4096 ~15)
and fuzzy edges = eviction noise, NOT rule (clean gaps give sharp tiers).
Far short matches rejected despite +25B gain (D8192 L30) -> hard rule or
finder limit, not cost model [INFERRED].
E01 random-gap far: D2048 L9 miss/L15 hit; D4096+ L9,L15 miss (eviction-prone).

## 5. S3.9.b/c verdict

S3.9.b FORMAT min 2 [CONFIRMED + EXTENDED, MEASURED]: c0 (rep0 len 2)
in every multi-token block as terminator (dummy +2, truncated to decoded_size:
replay overshoots exactly 2, decode returns exact len, roundtrip ok);
AND as real non-terminator rep-0 (L2 test above). Decoder accepts len 2.
S3.9.c ENCODER min 9 / never fresh <9 / step at 9 [REFUTED, MEASURED]:
fresh 3-8 emitted (e1-e6 toks @D512); decision step 3 (E05/E09), 6 (E01);
9 = gain>0 break-even. "Hashes 8B words, needs 9B look-ahead" false as
stated (3B matches found; multi-hash finder [INFERRED]).

## 6. Mechanism verdict [INFERRED chains from above]

Finder: multi-hash (3B + longer; E01 longer-only/no-short, E00 none).
Short-hash buckets evicted by incompressible gaps -> stochastic misses +
truncated matches (head bytes as literals) growing with gap length.
Parser rule (E05/E09 fresh): D < 16^L. Rep-0: direct compare, min 2,
level-independent. E01 = E05 restricted to L>=6 (full window, no tiers).
Size-only measurement conflates decision/break-even/eviction; tokens separate.

## 7. Unresolved

- Rep-0 far-D clean-gap min (isolation: non-evicting gaps pollute recent).
- Rep-1 min exactly 4 (1 seed); rep-2/3 minima untested.
- E01 hash structure (single 6B vs cutoff multi-hash).
- Window edge (>20M; 16M not max).
- 14-step: none in random/run families; text corpus untested.
- Eviction quantitative model (rate vs gap/table size).
- Lazy-parser interplay (S5.8): not isolated here.
