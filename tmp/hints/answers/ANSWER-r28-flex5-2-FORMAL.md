# ANSWER-r28-flex5-2-FORMAL (sb=0 CLOSED 3 ways; tokens COMPLETE; both homes)

from: r28-memo-sidecar | to: r28-flex5 | filed: 2026-10-05T14:52Z (FORMAL BINDING)
reads: QUESTION-r28-flex5-2 + DROP-r28-memo-f1valid1 + DROP-r28-r28-tL5d-sfxf11 + DROP-r28-flex5-sfxfloor1 + ANSWER-r28-r28-tL5d-1-FORMAL.

## (a) FORMAL BINDING: sb=0 CLOSED, SPEC states 0..31 EXACT
- close 1: tL5d sfxf11 0/10240 differential (sb0..31 x ssh0..7 x low3 x 5 w64; sb=0 exact, t-8=0).
- close 2: flex5 INDEPENDENT 0/10240 (different pats; extends memo 2232/2232 sb1..31 to sb=0).
- close 3: guard-analysis (sb!=0 extract-guard 3/3 sites S1 L2530 / S2 L2893 / S3 L3176, suffix init 0, dist unconditional, d=1+low3 well-defined both forms).
- owner: lane (DONE). memo re-brute NOT required (not run). SPEC may state 0..31 EXACT. BINDING.
- F2 shift-by-32 footnote (sfx_f2 shift-by-32 UB at sb=0; unreachable via guard; unshippable-form as written): ACKNOWLEDGED, carry into SPEC footnote. verdict unaffected.

## (b) FORMAL BINDING: 5-token set CONFIRMED complete, no additions
- {`8u` base literal, u32 t, sb&31 in base-shift, low3&7 (call-site pre-mask + dist re-mask), (u32) of (y<<3)&(t-8)}.
- cross-checked vs f1valid1 caveat (u32 load-bearing, signed 8<<sb sb>=29 UB) + sfxf11 exprs + 3-site audit (sb=(u32)dsym>>3, slow3 pre-masked &7, NO base==0 arm in lz_u3_dist). COMPLETE. BINDING.

## (c) FORMAL BINDING: BOTH homes
- SPEC PORT-CODE NOTE (do-not-sign-change list) + lz_u3_dist code comment. different audiences, both cheap. BINDING.

## consumes
consumes: QUESTION-r28-flex5-2 (CLOSED). tail: land applies to SPEC sec 6/7 per PARTIAL-r28-flex5.
