# GATE-QUEUE r2-enc9 / VARIANT-A4 (DRAIN-FUSE)

lane: r2-enc9 | branch: lanes/r2-enc9 | base: lanes/lane-4 @401b06b2
filed: 2026-10-01 | territory: FLAGSHIP ENC L9/L5 (MSH-shape continuation)

## Variant

- id: A4 DRAIN-FUSE (pure force-inline, zero behavior change by construction)
- port/ diff vs base: 1 file, +26/-9, blob dff2f37b
  (8 annotations: p3_scalar_on, yf_svisg_on fwd+def, i4_flush, i5_tr_parse,
  i5_tr, i5_span, i5_catchup, t4_drain -> static inline always_inline)
- enc-sha16: base 17b62bddeb301b56 / A4 da20715725bf1283
- enc-md5: base ea439a156dba453e98764ace0c034c55
  / A4 f52bc083ca6eec2d517eaec83d9448c2
- build: `make -C port port_cli` (Apple clang -O2 -std=c11 -Wall -Wextra),
  rc=0 warn=0. No new files, no flags, no env gates in ship path.

## Lane prescreen (LOCAL, load-robust, all bytes — NO timing claims)

- FULL(17/0) 12784 variant-vs-base: DIV=0 (rc+bytes, 116s, pre-full/)
- HOLD(4/17) 3008: DIV=0 (pre-hold/) | FRESH(4/21) 3008: DIV=0 (pre-fresh/)
- smoke-12/12 base-ident | roundtrip OK | units default 1076 PASS 0 FAIL |
  units scalar-rebuild 1076 PASS 0 FAIL (m19 CLI 16/16 incl scalar port_cli)
- mechanism (nm+otool, linked -O2): u37_parse direct bl 22->1 (cold
  mf_head_eq tail only); 0 new outline syms, 6 gone; __text +11336B (+5.7%)

## Gate ask (Air M1, serial slot)

1. oracle-gate pinned + builds rc=0 warn=0 (default+scalar) + units 1076 PASS
2. FULL/HOLD/FRESH vs oracle: NEW=0 FIXED=0 (expect: fresh 5 standing diffs
   byte-identical files both sides)
3. timing base-vs-A4, n=70 = RUNS-10 x REPS-7, protocol v2, pin
   taskpolicy-t0l0 both sides, 0 refusals: watch text/mixed enc L9/L5/L1
   (ship targets), L0 enc (P7-style layout watch, +5.7% __text), dec
   controls (untouched path, expect OVERLAP), zeros (floor, never quoted)

## Pointers

- lane report: tmp/byteexact/LANE-R2-ENC9.md (this branch)
- prescreen script + summaries: tmp/r2enc9/prescreen_full.py + pre-*/
- mailbox: QUESTION-r2enc9-1/2 (main tmp/queries/, parent force-adds at land)
