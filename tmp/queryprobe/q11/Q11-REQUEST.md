# Q11-REQUEST — low-match skewed vectors forcing HUF (pack5)

Owner: enc-pack5. Rig: oq.py (dlopen Apple libcompression), alg
0xE01 all, rt = roundtrip decode check. No commits.
Goal: force a HUF substream (lit-HUF first) to unblock H1
golden len[44] + first H2-rollback data. Budget: 18 encodes +
2 provisions vs cap 60. HEADROOM 42.
Wall: every vector FULLY specified below. No Q9 reads needed
(Q10 leg-e lesson: e1-e4 blocked on Q9 bytes; not repeated).
Precedence: PROVEN MOOT (pack5: N*=22, Cmin=23>16). All Q11
n>10 -> A/B identical by construction; no precedence legs.

## Why Q10 emitted ZERO HUF (design basis)

- Matchable layouts -> COMP via matches with RAW/REPEAT modes
  only (e5: 44 RAW lits + 2 matches, 80B; f1-f4; g1/g2
  repeated-block). Matches beat HUF wherever they exist.
- True entropy (g3 LCG-512) -> RAW verbatim: uniform-random
  HUF payload + table cannot beat n+6 store.
- Gap between them: LOW-MATCH + SKEWED-FREQ at scale. Kill
  the matches by shuffling (same multiset, dispersed order)
  while keeping a skewed profile HUF can price below store.
  Q11 brackets that gap: shuffle e5's exact multiset (leg h),
  skew ladder (leg i), scale ladder (leg j), alphabet ladder
  (leg k), uniform/LCG negatives (legs i1/l).

## Shared specs (self-contained)

- Multiset M (e5-identical, restated): symbols 0x01..0x07 x20
  each + 0x08..0x2C x10 each. n=510, u=44. Canonical order C
  = bytes 01..07 repeated x10, then bytes 01..2C repeated
  x10 (this order = Q10 e5 input layout, restated here).
- SHUF(seed): xorshift32, state = seed as u32 (nonzero). Per
  draw: x ^= x<<13; x ^= x>>17; x ^= x<<5 (all u32 wrap);
  draw value = x. Fisher-Yates on array a (len n): for
  i = n-1 down to 1: j = draw() % (i+1); swap a[i], a[j].
  Start array = stated order (C unless noted). Seeds below.
- STRIDE(s): output[i] = C[(i*s) mod 510], s coprime to 510.
- DEAL10: stable-sort C by symbol ascending (runs); deal
  card-by-card round-robin into piles P0..P9; output =
  P0..P9 concatenated in order.
- LCG-XS(seed,n): xorshift32 as above, state = seed; output
  byte k = bits 23..16 of k-th draw. (Own spec; NOT claimed
  identical to Q10 g3's LCG.)

## Leg (h) — skew-shuffle u44 n510 (6 encodes, H1 leg)

Same multiset M, matches dispersed. Expect: COMP lit-HUF or
RAW; provisions len[44] on h1 + h4 when lit-HUF fires.

| vec | construction | n | u | prediction |
|-----|--------------|---|---|------------|
| h1 | SHUF(7) of C | 510 | 44 | COMP lit-HUF (H1 canonical) |
| h2 | SHUF(1234) of C | 510 | 44 | COMP lit-HUF (seed replicate) |
| h3 | SHUF(99) of C | 510 | 44 | COMP lit-HUF |
| h4 | STRIDE(37) of C | 510 | 44 | COMP lit-HUF (H1 stride 2nd) |
| h5 | STRIDE(113) of C | 510 | 44 | COMP lit-HUF |
| h6 | DEAL10 of C | 510 | 44 | COMP lit-HUF or RAW (max dispersion) |

## Leg (i) — skew ladder, shuffled (4 encodes)

SHUF(7) applied to each multiset (start array = runs: hot
symbols first in ascending order, then cold ascending).

| vec | multiset | n | u | skew | prediction |
|-----|----------|---|---|------|------------|
| i1 | 01..2C x11 (uniform) | 484 | 44 | none | RAW (control) |
| i2 | 01..0E x15 + 0F..2C x10 | 510 | 44 | mild 15/10 | RAW or HUF |
| i3 | 01..02 x45 + 03..2C x10 | 510 | 44 | strong 45/10 | COMP lit-HUF |
| i4 | 01..02 x66 + 03..2C x9 | 510 | 44 | extreme 66/9 | COMP lit-HUF |

## Leg (j) — scale ladder, M-profile scaled, SHUF(7) (3)

| vec | multiset | n | u | prediction |
|-----|----------|---|---|------------|
| j1 | 01..07 x10 + 08..2C x5 | 255 | 44 | RAW (table not amortized) |
| j2 | 01..07 x40 + 08..2C x20 | 1020 | 44 | COMP lit-HUF |
| j3 | 01..07 x80 + 08..2C x40 | 2040 | 44 | COMP lit-HUF |

Read: monotone RAW->HUF with n if skew suffices; record flip.

## Leg (k) — alphabet ladder, skewed-shuffled (3)

Start array = runs (hot first), SHUF(7).

| vec | multiset | n | u | prediction |
|-----|----------|---|---|------------|
| k1 | 01..02 x100 + 03..08 x52 | 512 | 8 | COMP (HUF or match) |
| k2 | 01 x92 + 02..10 x28 | 512 | 16 | COMP lit-HUF |
| k3 | 01..08 x14 + 09..40 x7 | 504 | 64 | RAW or HUF (explore) |

## Leg (l) — negative controls (2 encodes)

| vec | construction | n | prediction |
|-----|--------------|---|------------|
| l1 | uniform 01..2C x11, SHUF(99) | 484 | RAW (2nd seed) |
| l2 | LCG-XS(1, 2048) | 2048 | RAW verbatim (g3-family) |

## Returns (per vector)

kind + tag + outlen + FULL hex + modes u16 + m1m2m3m4 +
tc/lc/litc/dc + bo/fo + body split (lit/tok/len/dist
payloads) + lane region bytes + idx + per-lane C/m/padbit/hi
+ HUF-flag per stream + rt-ok. When lit-HUF fires on any
h-vector: FULL len[44] table (h1 first, h4 second) + FULL pad
bytes + rollback flag + pre/post counts (first H2-rollback
data). When no HUF: pads expected clean per RULE-PAD1
(extends H2-clean set).

## Decision rules

- H1 UNBLOCKED iff >=1 h-vector emits lit-HUF -> golden
  len[44] (prefer h1; h4 second). Extra HUF vectors =
  replicate goldens, not extra provisions owed.
- All-h RAW -> skew-at-u44 insufficient vs store; follow-up
  owns stronger skew (i4-tier at higher n). Not a framing
  falsification (size-driven holds: RAW wins honestly).
- Any-h COMP-via-matches (m1 in {0,1}, no HUF) -> shuffle
  failed to disperse; report tok/dist counts for diagnosis;
  follow-up owns dispersion (bigger stride set /
  double-shuffle). Matches-beat-HUF re-confirmed, not new.
- i1/l1 COMP -> surprise: inspect for surviving matches
  before any HUF claim (uniform-shuffled must not HUF-win).
- j-ladder flip (if any) pins HUF-vs-store scale edge.
- k-ladder maps u-dependence; no strong prediction.

## Budget

6 (h) + 4 (i) + 3 (j) + 3 (k) + 2 (l) = 18 encodes +
len[44] x2 provisions (h1, h4). Total 18+2prov / 60.
HEADROOM 42 (more seeds, analog lengths, level probe,
re-runs). Unspent Q10 headroom does not carry (per-request
cap per Q9 precedent).
