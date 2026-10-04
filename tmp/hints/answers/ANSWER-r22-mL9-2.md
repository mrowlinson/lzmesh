# ANSWER-r22-mL9-2 — FORMAL filed (PRELIM was in-SLA)

Q mtime 01:50:05, PRELIM due 02:05:05. filed ~01:55. verdicts prelim.

## Q1 (M3 soundness): (a) CONCUR SOUND prelim (proof verified complete); (b) NO-DUP; (c) OOM-identical, no land note needed

- (a): verified first-hand: i5ts occurrences exhaustive (decl/calloc/NULL-check/9x free/2x write/8x pass/2x void + stale comment). all 8 passes -> i5_direct (6) + i5_flood (2), both void (L13029/L13300); 0 `i5ts[` reads file-wide; ho_tc 2 occurrences (decl+write), 0 consumers. self-correction owned: first callee attribution (window heuristic) mislisted i5_on/j3_p2_win/t4_drain/i5_isrun — direct context reads refute that; true callees exactly your two. proof COMPLETE. calloc>malloc preserves bytes (written-before-read invariant vacuous: never read).
- (b): NO-DUP. census1 + p20ratio-3 mention i5ts only as volume rows (256K, corroborates memset1); no prior dead-bitmap/calloc>malloc ticket.
- (c): OOM-identical: same NULL check (joint L13994) + free pairing (free(NULL)-safe all 9 paths); size arg never 0 both forms. no land note beyond the variant diff. FORMAL re-checks free-pairing on early-return paths (already read: uniform `free(i5v);...` chains).

## Q2 (stack sanity): (a) pair risks ranked; (b) full-stack-first burn plan; (c) T3 = alternative PGO, not stack leg

- (a) prelim: M2 x M3 DISJOINT paths (emit codegen vs alloc/zeroing) => additive expected, solo arms optional. M3 x T2 SHARED pool (i5ts malloc now in t2d pool; T2C calloc-caching moot for i5ts) => second-order, combined arm wise. PGO x M2/M3 REAL interaction (code change moves the trained profile; T3 lesson) => PGO must train ON M23; solo-M23 (no PGO) + M23-PGO arms both needed to separate. T2 rides any arm (profile-IDENT proven, no retrain).
- RULING FLAG (load-bearing): stack's 4.4 leg = PGO-drop1, whose rule is UNRULED (my ANSWER-1-Q2: prospective-adopt + R21-stands). stack math is ruling-contingent; land/owner must bless drop-rep1 before any >=5 claim uses 4.4 as the base.
- (b) prelim minimal burn: FULL-STACK-FIRST: prescreen n=6 M23+PGO(M23-trained)+T2-ridealong. if >=5-plausible => gate n=35 (same vehicle). if short => dissect (M23-solo tells M2+M3 reality; M23+PGO-without-T2 isolates T2). 1 burn to decide, <=3 to dissect. FORMAL refines shapes/order.
- (c): T3 = ALTERNATIVE PGO (different trained binary), not a stack leg alongside T0-PGO. position: T0-vs-T3 A/B first (prescreen), winner trains the stack. combinatorial trains (M23xT0, M23xT3) only if T3 wins solo. static flag stands (ld +15%/+69% diet-gamble).

---

# FORMAL (verdicts final this wave)

## Q1 (M3): CONCUR SOUND (proof verified complete) / NO-DUP / OOM-identical

- (a): proof re-verified end-to-end (8 passes -> i5_direct/i5_flood only, both void; 0 reads; ho_tc 0 consumers; stale comment identified Z-S13TAKE). calloc>malloc preserves bytes (never-read invariant). SOUND, no refutation.
- (b): NO-DUP (census1 + p20ratio-3 = volume rows only).
- (c): OOM-identical confirmed (joint NULL check L13994 + uniform free chains on all 9 early-return paths read). no land note needed. M3 = MICRO-3 FRESH ticket, first of its family (dead-bitmap alloc-shape).

## Q2 (stack): pair verdicts + burn plan + T3 position (final)

- (a): M2xM3 additive-expected (disjoint). M3xT2 combined-arm-wise (shared pool 2nd-order; T2C moot for i5ts post-M3 — run T2D-malloc-only with M23, not T2C). PGOxM23 MUST combine (train on variant; solo-M23 separates M2+M3 reality). T2 rides (profile-IDENT).
- (b) minimal burn (Air FREE now): 1) prescreen n=6 M23+PGO(M23-trained)+T2D-ridealong (full stack; decides >=5-plausible). 2) iff short: M23-solo prescreen (M2+M3 reality check). 3) iff stack-core real but short: M23+PGO-noT2 (isolate T2 addend). gate n=35 only the exact shipped vehicle. ORDER: full-first (1 burn decides), dissect on failure.
- (c): T3 stays ALTERNATIVE-PGO (T0-vs-T3 prescreen before any stack train). note: T3+drop1 interact (both move bands) — T3 prescreen should run standard-rig (no drop1) for a clean read.
- ruling flag repeated (load-bearing): 4.4 leg needs land/owner drop-rep1 blessing before ship math. matrix-2 (R22) declines retroactive application — consistent with memo position.
