# DROP-r20-tL9-bytesfinal (FINAL-vehicle bytes green + -S PASS; 2026-10-03)

lane: r20-tL9 (lanes/r20-tL9 @5b61381ee). base: lanes/lane-4@b1998617f.
vehicle: T2-ALLOCCACHE noinline, port/src/lzmesh_enc.c md5 e4940491
(dec db4ae6b7 untouched). tree == base + T2 + evidence.

## bytes FINAL (base-vs-tree, first-hand)
- units x2 IDENTICAL-base (1076/6/0 default + TRUE-scalar, PASS+XFAIL diffs
  empty; base total 1082 — brief 1083 stale)
- smoke 1232/0 PASS oracle (84.6s, tier smoke e05)
- FULL2 12784/0 PASS (seeds 17 off 0, e00,e01,e05,e09)
- HOLD2 3008/0 PASS (seeds 4 off 1000) + FRESH2 3008/0 PASS (seeds 4 off 2000)
- bench corpus 12/12 md5 MATCH (text-256k/mixed-128k/zeros-64k x e00/e01/e05/e09)
- d77 57904/0 PASS on INLINE 26f8cf67 only (not re-run on noinline:
  attribute-only delta, R18-D24 moot-termination precedent; re-gate on merge)
- evidence: port/results/r20tL9-{full,hold,fresh,smoke}-ni.json (land commit)

## -S FINAL (recovered suffix regex; parse = _lzmesh_u37_parse extract)
- file: 76994 tip / 83235 inline -> 77452 noinline
- parse fn lines: 19230 tip / 22361 inline -> 19238 noinline
- ld/st/br: 2745/1186/1020 IDENTICAL to tip; bl 332->335 = free(x27) ->
  t2_free(x30) swap only (per-call teardown, byte-loop untouched)
- frame: 928 = tip (inline had 896). verdict: PASS (layout-pure vs tip)

## verdict pointer
- HOLD (bank T2 e4940491). stack KILLED on Air (see DROP-r20-tL9-stackkill):
  prescreen-1 tL9e +0.3% OV, prescreen-2 tL9e +0.8% OV, 0 SEP-slower both.
  LANE-R20-TL9.md final in land commit 5b61381ee.
