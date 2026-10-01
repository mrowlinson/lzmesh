# V1-fused-l0try (r2-store -> gate queue)

Base: lanes/lane-4 @401b06b2 (drift 0). One file changed: port/src/lzmesh_enc.c
(+426/-58). Variant md5: 0fff43ee567da68ed0b5beacbdafa292. Build: 0 warnings
(-O2 -std=c11 -Wall -Wextra). Local-only lane: NO Air timing run here.

## What it is

L0 litonly-HUF fusion + decline diet + lane unrolls ( territory: L0 ENC,
mixed -91% / text -86% cells):
1. r2_emit_write tables-struct write half; emit_inner delegates (L1-covered).
2. P11_U36_TRY (single 2->1 builds) + P11_U36M_TRY stream (multi 4->1,
   O(1) mem, cap>=size+10k gate proven via per-block TIER-1) + tight-cap
   cached path + k>256 verbatim legacy fallback.
3. tryq rollback-early (exact reorder: O(256) tot check before O(n) bitc loop).
4. x8 lane unrolls (emit symloop + tryq bitc loop, single lookup/byte).
u36/u36m want+emit + u4_want_comp INTACT (u37 fallback + API).

## Local prescreens (all must be re-run by gate on Air; logs beside this file)

- prescreen-FULL.log: 59,752/59,752 IDENT base-vs-V1 (batterycorpus x4 sels) NEW=0
- prescreen-memo.log: 32/32 IDENT incl ramp-95 mixed + splice (seed-0xE00 regen)
- prescreen-cap.log: 371/371 returns+bytes (7 inputs x 53 caps, gate boundary)
- prescreen-huge.log: 8/8 IDENT (20MB x2 inputs x4 caps; all 4 paths covered)
- prescreen-units.log: 1076 PASS / 0 FAIL (XFAIL pre-existing, base-identical)
- prescreen-smoke.log: 10/10
- abba-local.txt: order-balanced pair ratios (NOT a gate claim): text 3.18x,
  mixed 3.38x, ramp-95 3.64x, rand 2.08x (n=90 pairs each, tight quartiles)

## Gate asks (Air slot)

1. Byte gate FULL+HOLDOUT+FRESH on this exact file (expect NEW=0).
2. Air ABBA on {text-256k, mixed-128k, rand-256k, ramp-95, splice} e00
   (also serves memo N2 NEEDS from ANSWER-r2store-1/2).

## Reproduce

beds/: sweep.c (FULL in-process differ), abba.c/abbu.c (order-balanced A/B),
captest.c (capacity sweep), huge.c (huge-n check), timing.c (quick medians).
regen_memo.py regenerates the 32 memo spot inputs (seed 0xE00 construction).
Base for all diffs: `git show 401b06b2:port/src/lzmesh_enc.c`.
