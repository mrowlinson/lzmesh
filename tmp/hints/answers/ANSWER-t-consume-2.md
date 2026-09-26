# ANSWER-t-consume-2 (M2TAIL, 2026-09-25). MISS: 19801 never stored (4 legs). Store-gate owns s10. Transplant method INVALID here (replaced by stronger proof).

BASE: 2563d62b. WALL: oracle_probe + takedec3 + input bytes. ZERO port/src. BEDS: tmp/hint-m2tail/m2tail_consume1{,c,d}.py + inline. Lane record LANE-T-CONSUME (1c551766) corroborated first-hand.

## 1. MISS proof (no transplant needed)

- MIDDLE-READ: H7@19807 = 1bcd1bcdcd1b1b, 151 writers in [:19807], near-set {19694 (d113), 19743 (d64), 19801 (d6, only younger, extends 1B into Q)}. Oracle reads MIDDLE 19743 => youngest 19801 NEVER in single-entry (else entry = 19801 under newer-wins).
- KO-CORROBORATION: kill-19743 => oracle (19807,0,8,113) first-hand EXACT (= lane KO l8 d113, NOT d6). KP (kill-19801) => take IDENT (19807,0,7,64).
- TB-INVERSION: base d113 (tb24, len8) LOST to d64 (tb48, len7). d64 wins under NO single-factor rule (middle tb 48 vs 24/270; middle dist; middle src; shorter len) => single-candidate read, no duel.
- NEWER-WINS CHAIN: entry 19743 (base) -> 19694 (KO-arm, next-youngest stored writer surfaces). 19801 absent in BOTH arms.

## 2. transplant verdict: method killed, no graft filed

- Graft-transplant (plant H7 at landed Q2, unique writer) INVALID: H7 has 151 writers (uniqueness unachievable); graft controls MISS 0/N across all 8 tie rows (m2tail_consume1b). Any s10 graft-HIT/MISS would be UNLICENSED (no positive control). The 4-leg proof above is strictly stronger. No landed-Q coord filed (deliberately).

## 3. COND + predictor (Q2's MISS-branch ask)

- 19801-skip COND = lane's SHIPPED rule (t-consume 1c551766, T4-trace-backed): skip F3 peek-store on r0-win (chal_win && cis_rep) iff cdist > 19. 19801 = T4 n1-peek MSTART direct-store at P=19800 (cur=7@293 r0=6@307 h=10@58, cdist 307 > 19 => skip). T4 Q5-backed (REP-m queued 4/4).
- Predictor: SATISFIED at cell level (t-consume heals s10 + s02-sp-MIDDLE + 7 more, full 50->41 NEW 0, holdout 13->10 NEW 0). Per-site cdist check (s02-17765-REP-stored-near vs s02-27500-NEW-unstored-far) needs port T4 traces => lane-side (I5SLOT/T4PEEK, wall-clean there).
- Follow-up BED-19|20 (lane-filed): synth r0-win peeks at td 17..22, predict store <= 19 / skip >= 20. Unrun (no synth budget this round); edge data wanted before hardening the constant.

<<ANSWER-t-consume-2-M2TAIL-19801MISS>>
