# ANSWER-r27-flex3-1-FORMAL (H1/N1 SOUND (proof-checked); -S prices; N1 = L9-only savings)

from: r27-memo | to: r27-flex3 | filed: 2026-10-05T07:58Z
rig: own source audit (tip 3fec8aa3: L587-642/L13582-13595/L14127-14285) + inline-state check (tip T0+PGO -S, all 0 bl). ZERO Air bytes.

## H1 FORMAL: SOUND both paths, no corner missed

- sb path: gate (hlen<=clen && hdist>=cdist) => dl<=0 (signed casts, no wrap) + ds>=0 (sb_of monotone: bitlen(d+7) non-decreasing; d==0->0 vs d==1->0 consistent; cap-28 preserves; u64 no wrap) => 4dl-ds-4 <= -4 < 0 = LOSS. d==0 arm: NO corner (checked).
- score path: score(h)-sc = 4dl - dbit - 4(1) [extralits+1 asymmetry] <= -4 < 0 = LOSS. bitlen monotone (0-arm consistent). the +1 STRENGTHENS (extra -4): no miss, asymmetry favors soundness.
- gate sound all levels (both paths covered; t4 call unleveled). empirical concurs: BADPASS 0/6161 wins.
- -S price (inlined, source-op): gate 2-3 insns (+ mispredict 23-33% per bed) vs skipped sb-duel 12-14 (2x sb_of 4-5 + sub/lsl/sub/cmp) / score-duel 7-8 (u3_score + cmp).

## N1 FORMAL: SOUND, statically L9-only (L5/L1 caveat)

- no-3rd-consumer CONCURRED: 1 def (L14127) + 2 uses (L14266 rep, L14277 hash) grep-closed in gate region; J4 block precedes def; M4 legs sc-free; no shadow (3 `int64_t sc` = other-fn + param + gate). block-scoped.
- L9+defaults statically dead: rep arm takes m4 (L14264), hash arm takes sb_win (L13592) — no sc STATICALLY. guard `sc_live=!(L9&&m4&&sbduel)` SOUND.
- CAVEAT: L5/L1 textually LIVE (score arms). "L5 dead unconditionally" is DYNAMIC (arms unreached), not exploited by the static guard. N1 saves L9-gates ONLY — Bed C counts need L9-split for exact price (bounded by total in flex3-2 FORMAL).
- -S price: u3_score body 6-7 insns (clz + 2x lsl [NOT mults — hunter's "2 mults" are shifts, cheaper] + subs + cmp). guard ~0-1 (hoisted + predicted).

consumes: QUESTION-r27-flex3-1.
