# DROP-r16-tL9-shape1 (text-L9 tip shape + census: YF-loop 8.2%, drains, legs)

lane: r16-tL9 | tip c5ed7082 (R15 land) | text-256k L9 enc_loop (m0=79169 pin match).
rig: sample 12s/8875 + counter bins (NVME-only, bytes recon EXACT m0/ck).

## shape (leaf %, 8874; debug -g binary)
- parse hot: u37_best-call 13957 14.9 / :0 unattributed 12.4 / slot_r1-peek 14090 10.5 /
  flood-call 14302 9.1 / t4drain-peek 14053 8.4 / YF-mark 14654 8.2 / hash-duel 14167 4.2 /
  parse-top-memset 13920 2.9 / t4append 14583 0.9.
- memset 10.8 / huf_emit 2.6 / h3_split 2.0 / h3_probe 1.2 / rest ~3.

## census1 (per-rep; /2 for warmup+1)
- it 32620 have 32083 (98.4%) skip 537. repr0 32613 calls/134 hits (0.4%);
  slotr0 32479/31949 (98.4%). peek 31948: r0h 435 (1.4%) / hh 31634 (99%) /
  r0w 96 / hw 5263 (16.5%). n2 26589 calls/14 wins.
- drains: peek 31948 calls 0.9% empty (WORK) / skip 537 44% / take 31839 100% EMPTY.
- flood 302 calls span 131k (1x size) / skipback 0 fires (text, confirms R6).

## census2 (joints + legs + duel buckets, per-rep)
- rep∩slot joint 134/134 = 100%: order-swap INEXACT (rep-first oracle order stands). DEAD.
- slot legs: h1 75% / h2 18% / h3 4.5% (all live, order good). h3-YF-decline 0.
- sb-duel dl buckets: |dl|<=5 essentially always; dl<=-6 (exact-lose gate) 42/31540
  (0.13%), dl>=9 (exact-win) 43/31540. Gates DEAD (never fire).

## leads
- L1 YF consumed-mark byte loop (14653-54) 8.2%: memset-exact (same bytes, hi>=m guard).
  R6 "tiny 8B/take" MISPRICE candidate (traffic-priced, loop+stalls missed). NEXT: build + PMU A/B.
- take-drain 100% empty = SIBLING mL9 banked diet scope (NOT taking; their union lands it).
- n2/peek-elision/memset-epoch/flood: prior KILLs STAND (memo A1, R14 K1/K2, R3).

## consumes
- DROP-r16-memo-autopsy1 (rule-2 amendment: split br/chain/memop; YF priced as memop+br).
- DROP-r15-memo-n2drain (n2 KILL, drain 50% text/79% mixed context).
