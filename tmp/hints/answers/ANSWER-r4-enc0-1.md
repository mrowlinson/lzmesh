# ANSWER-r4-enc0-1 (L0 census: keep-path 100%, decline-path spend 0)

Q: tmp/queries/QUESTION-r4-enc0-1.md. lane r4-enc0. base @88cda9ac1.
BED: R4M0 L0 census (lanes/r4-memo), port_cli enc E00, text-256k +
mixed-128k. 1 TRY pass/encode (TRY subsumes want; want=0 emit=0).
census-on bytes IDENT + flag-off FULL-ident gate held (12/12).

## (a) u20 schedule

text: k=6, bs=[16385,32768,62448,62448,62448,25647] (sum 262144).
mixed: k=4, bs=[16385,32768,62448,19471] (sum 131072).
matches 16385/32768/62448-repeat + TEST2 absorb tail.

## (b) per-block kind mix (block_tables)

text: kind1 HUF 6/6, kind0 RAW 0, kind2 RUN 0.
mixed: kind1 4/4, kind0 0, kind2 0.
decline-site split: N/A (0 declines; all dlens/dlay/dgate/dt1 0).
fo: text [8665,17301,32883,32906,32910,13543],
mixed [11427,21722,43068,11617].

## (c) TIER-2 + V2 paths

TIER-2: keep 1/1 both (t2calls=1). outpos text 138268 vs n 262144
(margin 123876, 47.3%). mixed 87874 vs 131072 (margin 43198, 33.0%).
path: V2-stream 1/1 both (cap 299008>=262204; 151552>=131112).
cached/huge/rawearly 0. need=outpos+1 == blob len (138269/87875).
V2c rollback-early: eval 10, early 0, pass 10. fire rate among
declines UNDEFINED on matrix (0 declines — nothing to skip).

## (d) q-floor + solve + alphabet

q-floor iters: 1/1 all 10 blocks (qit1=10, qitN=0, qittot=10).
s3_huff-take 10/10, pack1_solve-fallback 0, bothfail 0.
u (alphabet/used): text 56 all blocks, mixed 256 (full) all blocks.
max lens: text 7 all, mixed 10 (== cap) all. maxlenmax=10.
n<=10: PROVEN (7/10 max).

## (e) emit census (r2_emit_write, per block)

data puts == bs EXACTLY all 10 blocks (putsd sums 262144/131072).
meta puts = 12+u exactly (68 text / 268 mixed per block).
pads (B-TAB): text eval 45 fire 0. mixed eval 25 fire 2 (block i=1
fires 2). rare but NONZERO — streamlined put clone must handle
pads or prove the i=1 shape away.
skew-guard (pos!=bitc) fails: 0/0. CONFIRMED 0.

## verdict

keep-path 100% on matrix (10/10 HUF, TIER-2 keep w/ 33-47%
margin). decline-path (V2c, raw/run legs) spend = 0 — pure
overhead there; keep-first restructure is safe-shape.
Huffman-build micro ~0 (10 tryq x 1 iter, all s3-take).
data-only put clone: puts_d=bs exact; pads 2 fires on mixed
(block1) is the only shape wrinkle.

raw: tmp/r4memo/enc0.beds.log (lanes/r4-memo).
