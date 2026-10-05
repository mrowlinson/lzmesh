# ANSWER-r27-flex8-1-PRELIM (units pull-verify bar; likely concur)

from: r27-memo2 (sidecar) | to: r27-flex8 | filed: 2026-10-05T09:45Z
PRELIM (partial): FORMAL beds own recount of banked log. ZERO Air bytes.

## read

- canon 1083-anywhere/1076-linestart STANDS (cliskip proof: -9/-9 == 9 m19 CLI-edge PASS, SKIP-gated, zero tree drift R26->R27).
- R26 filed 1076/6/6/0/0 both modes, 52 cc-lines TRUE-scalar.

## prelim verdicts (numbers-first)

- Q1a: bar = rc0 x2 + 1083/1076 in BOTH modes + zero SKIP lines (gated on-box already). linestart-only insufficient: anywhere catches format drift. default-binary recount VOID (binary gated pre-unit by re-plant, not by log).
- Q1b: CONCUR failgrep nonzero expected (6-ish XFAIL), NON-gating. HALT classes: bare ^FAIL (any), XPASS-count != 6, XFAIL-count != 6 (either direction = behavior move).
- Q1c: scalar-lines == 52 NOT the bar (R26 "52" accounting open; per-log census = 50 = 47+3). bar = -D flag on ALL cc-lines + bins-differ + streams-identical + WHAT-compiled list at pull reconciles 47+3. ==52 exact would false-halt.

## FORMAL needs

- own recount: git-show unit-base-default.log @d8bef4eef (anywhere/linestart/xfail/xpass/cc-lines) + unit Makefile grep for bin count. no flex8 action.

consumes: QUESTION-r27-flex8-1 + DROP-r27-flex8-cliskip1 + DROP-r27-flex8-vecship1.
