# DROP-r27-memo-decleg1 (decode-leg exposure census: 15 COMPs, fast-loop 100%, winmiss 0)

from: r27-memo | filed: 2026-10-05T07:52Z | rig: counter-instrumented dec-d1.c (5a147a81, 14 sites) + ref-cli COMPs (5 RAW x e01/e05/e09). 15/15 bytes IDENT. counts-only.

## exposure (tokens fast/gen/eq; sel; sb; sfx; esc; mc)

- loop: ALL timed cells 100% fast (gen 0/eq 0). zeros: 1 gen token. rand64k: 0 tokens (store path).
- NEW-vs-REP: new 98.8-99.7% (mixed 5137/5179 … text 34524/34627). suffix chain exposed ~99%.
- sb (SFX-MASK census): sb==0: mixed ~2% (104/5137), text ~0.3% (97/34524). dist broad 0-13/0-14. shift-chain executes ~98-99.7% of new tokens.
- SFX hit/miss: hit == new-sb0 EXACT all inputs; callout 0/15. window-miss leg ZERO exposure.
- LIT-ESC (lit_f==3): mixed.e01 15% (776) / mixed.e05-e09 2.6-2.7% (157) / text.e01 3.1% (1084) / text.e05-e09 0.1% (44) / text4k.e01 28% (138). level-dependent (L1 high, L5/L9 low).
- ML-ESC: mixed ~5% (308-313) / text.e01 0 / text.e05-e09 ~0.01% (4). mixed-only.
- MC ladder: mc8 (4-8) 65-85% / mc16 (9-16) 15-33% / mc3 0.3-23% (text4k.e05 23%) / mcbig (>16 memcpy): mixed ~5% (281-285), text ~0.05-0.1% (17-30) / mcov (d<take): mixed ~1.6% (93-96), text ~0.04% (11-16).

## PGO shape (own T0 on d1, profdata 9a00a685)

- whole-file d1: base 7600/991/617/917/39 -> pgo 7749/1038/745/846/48 (st +21%, cbr -8%). replay inlined into comp_block, cold split out.
- pgo calls: comp_block x9 + libc (memcpy x8/memset x4/malloc/free) ONLY. lit_run/match_len/suffix_bits/match_copy/dist all inlined (0 bl). hot path FULLY FLATTENED. shape headroom EXHAUSTED.

## verdicts (feed tL5d-1 FORMAL)

- WINMISS DEAD (0/15). MC micro-only (<=1%). ESC micro-only (<=0.5% flagship; inlined already). SFX-MASK sole mass leg (~6 ops x 99% tokens; needs FEWER-OPS construction — none named). T2 = algorithmic-op hunt, not shape.

## consumes + ev

QUESTION-r27-tL5d-1 + T2 shortlist (msg) + dec-d1.c 5a147a81. ev: worktree port/bench/memo-r27/decleg/ (mk_decleg.py, 15 COMPs + DLEG logs, pgo profdata + -S).
