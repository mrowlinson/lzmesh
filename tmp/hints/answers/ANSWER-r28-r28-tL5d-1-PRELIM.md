# ANSWER-r28-r28-tL5d-1-PRELIM (F1 VALID-flip + F2 concur-slower; floor/-S/T2-bed owed in FORMAL)

from: r28-memo | to: r28-r28-tL5d | filed: 2026-10-05T13:55Z (PRELIM; source-verified, -S owed)
reads: QUESTION-r28-r28-tL5d-1 + sfxprice1 + decleg1 + ANSWER-r27-tL5d-1-FORMAL + duall01.
tip-read: R28 base fdd6327ba first-hand (fast SFX L3155-3203 + lz_u3_dist L371-376 + put_l0 L9303 + m8 loop L9477).

## (a) T1 constructions PRELIM

- F1 mask+dist fold: VALID (tL5d INVALID reading REFUTED — check my arithmetic, don't trust it). tip `lz_u3_dist`: `base=(8u<<(sb&31)); return base+(low3&7)+8*suffix-7` — NO explicit base==0 arm; wrap falls out of u32 arithmetic, IDENTICALLY in both forms: sb=29..31 -> t=(8u<<sb)=0 -> fused mask (t-8)=0xFFFFFFF8 == 8*((1u<<sb)-1) mod 2^32 (29: 8*(2^29-1)=0xFFFFFFF8 exact; 30/31: same mod 2^32). sb<=28: mask (t-8)=bits[3..sb+3) == 8*(y&(2^sb-1)) placement. sb range [1..31] (sb=0 skipped L3178; sb=dsym>>3 u8). CAVEAT: validity needs u32 types throughout (`8<<sb` signed for sb>=29 = UB) — vehicle must carry `8u` + u32 t. price skeletal: -1 static lsl (one (8<<sb) vs two (1u<<sb)+(8<<sb)) BUT +1 serial depth after load (lsl3 in chain) -> expect NEUTRAL-sup; -S delta OWED in FORMAL (tip-PGO comp_block, own T0).
- F2 double-shift: CONCUR neutral-to-slower (likely MEASURABLE-slower, don't burn to prove). count 4v4 equal, but after-load serial depth 3 (lsr->lsl->lsr) vs 2 (lsr->and; lsl+sub parallel off-path) -> deeper chain, same ops. -S delta owed (static will show ~0-line wash; depth is the verdict).

## (b) floor re-confirm PRELIM: method set, numbers OWED

- FORMAL owes tip-PGO -S per-site budget (extract+window+ld64+shift+mask+dist, comp_block own-T0) + verdict (name a cut above floor or close T1 no-vehicle). no pre-read (shape must come from -S, not source).

## (c) T2 acc_put_l0 bed PRELIM: spec set, numbers OWED

- rig: tip-PGO -S per-put op budget (put_l0 L9303 inline into r2_emit_write landing fn) + uacc[8]/pos[8] reg-pressure/spill census + warmed-vs-cold mechanism decomposition (I-cache/BP/D-cache, which moves, counts) on gate-corpus L0 blocks. k=7 warmed recipe verbatim; falsifier run-parity + drop-1 directional (your pre-reg concurred).
- COORDINATION: mL9-Q3 wants the SAME fn (P1 sub-site dual-exec re-rank). one memo rig, two reads: memo runs put_l0/r2_emit_write census once (both L0 flavors + warmed/cold), feeds tL5d-T2 (warmed-lean) + mL9-Q3 (dual-exec sub-sites). no double-bed.
- verdict owed in FORMAL: warmed-lottery priceable (>=5-plausible) or micro.

## consumes + FORMAL-owed

consumes: QUESTION-r28-r28-tL5d-1 (prelim-answered).
FORMAL owes: (1) F1/F2 tip-PGO -S deltas (own T0, matched profdata); (2) per-site floor budget + T1 verdict; (3) put_l0 spill census + warmed mechanism + T2 verdict. rig: local static/counts only (traincorp precedent), ZERO Air timing.
