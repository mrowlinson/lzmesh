# GAPF2 PREDICTIONS DECK — committed BEFORE probes run

Status: PREDICTED ONLY. No probe executed at commit time.
Commit stamp: 2026-09-16T22:45Z (deck first, harness+run after).
Style: terse fragments.
interpretation risk noted: CR-146/179/267 bodies FORBIDDEN (wall). Gap phrase only:
"3-mid vs 7-isolated vs 14-text vs min7-vs-min9". Operationalized below as H0.
If labels meant gains not lengths, deck still falsifiable via gain rows.

## H0 — single richness curve (fresh-distance min-take length)

- Fresh match at distance D in context richness r takes iff L >= L*(r,D).
- L*(r,2048) = round(7+7r) floored at 9 (S3.9c fresh-min9):
  r0.0→9, r0.2→9, r0.4→10, r0.6→11, r0.8→13, r1.0→14.
- "7-isolated" = rep-slot-0/backext take, NOT fresh take. Fresh floor stays 9 at r=0.
- "3-mid" = rep/backext artifact mid-block, NOT fresh take. Zero fresh takes at L=3 all rungs.
- "14-text" = full-text fresh threshold. L*(1.0)=14 ±1.
- Slope above threshold: +1 B gain per +1 L (KICKOFF/03 ground: L9..600 linear).
- Threshold step: gain jumps +2..+4 at L* (match token beats literals discretely).

## H1/H2 — narrowed alternatives if H0 fails

- H1 flat: L*(r)=9 all rungs (no context dependence; 7/14 were rep-vs-fresh/site artifacts).
- H2 inverted: L* falls with r (text literals expensive → short takes win; synthetic REPEAT cheap → long takes).
- H3 noisy: no monotone fit R²<0.7 → ladder OPEN, report per-rung L* + confounds.

## Construction (fixed for all cells)

- N=8192 total. Context = first 8192-Ltail bytes mixed at richness r.
- Carrier PRNG: xorshift32(seed=0xF2C0FFEE) bytes mod 16 (alpha-16, incompressible-ish).
- Text pool: own-composed sentences (written for this probe, no external source), bytespace ascii.
- Mix: 64B chunks, chunk i from text iff (i*37 mod 100) < round(100r). Deterministic per r.
- Baseline B(r): context + tail T = PRNG(seed=0xB00 distinct stream, alpha-256) length Lt=32.
- Match M(r,L): context + tail = context[8192-32-D : +L] + PRNG-fill to 32B.
  D_main=2048. Tail length fixed 32 → size deltas isolate match take, not tail length.
- Lt=32 > max L=14 → fill keeps total N constant across L sweep. Good.
- Single-block expected (N=8K < first-budget raw ~9.5K per S5.4e). Verify via block walk each cell.

## Cell IDs + per-cell predictions (gain = len(encB) - len(encM); TAKE iff gain>=+2 sustained)

### MAIN 66 cells: 6 rungs x 11 L. L set {3,5,6,7,8,9,10,11,12,13,14}. D=2048. Level 0xE05.

R0 r=0.0 L*=9:
- F2-R0-L03: gain 0±1 NOTAKE. F2-R0-L05: 0±1 NOTAKE. F2-R0-L06: 0±1 NOTAKE.
- F2-R0-L07: 0±1 NOTAKE (min7-refutation cell: fresh-7 does NOT take).
- F2-R0-L08: 0±1 NOTAKE. F2-R0-L09: +2..+4 TAKE. F2-R0-L10: +3..+5 TAKE.
- F2-R0-L11: +4..+6 TAKE. F2-R0-L12: +5..+7 TAKE. F2-R0-L13: +6..+8 TAKE. F2-R0-L14: +7..+9 TAKE.

R1 r=0.2 L*=9:
- F2-R1-L03: 0±1 NOTAKE. F2-R1-L05: 0±1 NOTAKE. F2-R1-L06: 0±1 NOTAKE.
- F2-R1-L07: 0±1 NOTAKE. F2-R1-L08: 0±1 NOTAKE. F2-R1-L09: +2..+4 TAKE.
- F2-R1-L10: +3..+5 TAKE. F2-R1-L11: +4..+6 TAKE. F2-R1-L12: +5..+7 TAKE.
- F2-R1-L13: +6..+8 TAKE. F2-R1-L14: +7..+9 TAKE.

R2 r=0.4 L*=10:
- F2-R2-L03: 0±1 NOTAKE. F2-R2-L05: 0±1 NOTAKE. F2-R2-L06: 0±1 NOTAKE.
- F2-R2-L07: 0±1 NOTAKE. F2-R2-L08: 0±1 NOTAKE. F2-R2-L09: 0..+2 NOTAKE (borderline below).
- F2-R2-L10: +2..+4 TAKE. F2-R2-L11: +3..+5 TAKE. F2-R2-L12: +4..+6 TAKE.
- F2-R2-L13: +5..+7 TAKE. F2-R2-L14: +6..+8 TAKE.

R3 r=0.6 L*=11:
- F2-R3-L03: 0±1 NOTAKE. F2-R3-L05: 0±1 NOTAKE. F2-R3-L06: 0±1 NOTAKE.
- F2-R3-L07: 0±1 NOTAKE. F2-R3-L08: 0±1 NOTAKE. F2-R3-L09: 0±1 NOTAKE.
- F2-R3-L10: 0..+2 NOTAKE (borderline below). F2-R3-L11: +2..+4 TAKE.
- F2-R3-L12: +3..+5 TAKE. F2-R3-L13: +4..+6 TAKE. F2-R3-L14: +5..+7 TAKE.

R4 r=0.8 L*=13:
- F2-R4-L03: 0±1 NOTAKE. F2-R4-L05: 0±1 NOTAKE. F2-R4-L06: 0±1 NOTAKE.
- F2-R4-L07: 0±1 NOTAKE. F2-R4-L08: 0±1 NOTAKE. F2-R4-L09: 0±1 NOTAKE.
- F2-R4-L10: 0±1 NOTAKE. F2-R4-L11: 0±1 NOTAKE. F2-R4-L12: 0..+2 NOTAKE (borderline).
- F2-R4-L13: +2..+4 TAKE. F2-R4-L14: +3..+5 TAKE.

R5 r=1.0 L*=14:
- F2-R5-L03: 0±1 NOTAKE. F2-R5-L05: 0±1 NOTAKE. F2-R5-L06: 0±1 NOTAKE.
- F2-R5-L07: 0±1 NOTAKE. F2-R5-L08: 0±1 NOTAKE. F2-R5-L09: 0±1 NOTAKE.
- F2-R5-L10: 0±1 NOTAKE. F2-R5-L11: 0±1 NOTAKE. F2-R5-L12: 0±1 NOTAKE.
- F2-R5-L13: 0..+2 NOTAKE (borderline below). F2-R5-L14: +2..+4 TAKE.
- Follow-up rule: if L14 NOTAKE at R5 → run L15/L16/L18 extension (counts extra, verdict H0-shifted).

### COST 18 cells: r in {0.0,0.6,1.0} x D in {256,2048,16384} x L in {7,10}. Level 0xE05.

Slope pred: dL*/dsb ≈ +0.5 (±0.25). sb(D): 256→~5, 2048→~8, 16384→~11 (S3.11 formula).
Gain at fixed L falls 1-2B from D256 to D16384.
D=2048 rows re-run main cells independently (independence check, same preds).

- F2-C-R0-D0256-L07: 0..+1 NOTAKE. F2-C-R0-D0256-L10: +3..+6 TAKE.
- F2-C-R0-D2048-L07: 0±1 NOTAKE (dup R0-L07). F2-C-R0-D2048-L10: +3..+5 TAKE (dup R0-L10).
- F2-C-R0-D16384-L07: 0±1 NOTAKE. F2-C-R0-D16384-L10: +2..+4 TAKE (gain -1..2 vs D256).
- F2-C-R3-D0256-L07: 0±1 NOTAKE. F2-C-R3-D0256-L10: +1..+3 BORDERLINE-TAKE (small-D discount pulls L*≈10).
- F2-C-R3-D2048-L07: 0±1 NOTAKE (dup). F2-C-R3-D2048-L10: 0..+2 NOTAKE (dup).
- F2-C-R3-D16384-L07: 0±1 NOTAKE. F2-C-R3-D16384-L10: 0±1 NOTAKE (L*≈12).
- F2-C-R5-D0256-L07: 0±1 NOTAKE. F2-C-R5-D0256-L10: 0..+1 NOTAKE.
- F2-C-R5-D2048-L07: 0±1 NOTAKE (dup). F2-C-R5-D2048-L10: 0±1 NOTAKE (dup).
- F2-C-R5-D16384-L07: 0±1 NOTAKE. F2-C-R5-D16384-L10: 0±1 NOTAKE.

Total distinct runs: 66 main + 18 cost = 84 pairs = 168 encodes + 336 decodes(MOK both B,M).
MOK pred: ALL cells decode-exact (memcmp pass), walk-exact (single compressed block + FF),
footer C1-C7/C8-C12 pass. Zero MOK failures predicted.

## Verdict rules (pre-registered)

- LADDER-CLOSED iff: (a) per-rung L* monotone non-decreasing; (b) linear fit L* on r R²>=0.90;
  (c) endpoints L*(0)∈{8,9,10} AND L*(1)∈{13,14,15}; (d) zero fresh takes at L=3 all rungs;
  (e) cost slope in +0.25..+0.75 per sb; (f) MOK 100%. Then emit single formula.
- Else NARROWED: report measured L*(r) table + best-fit + which clauses failed + H1/H2/H3 pick.
- Every claim row: pred vs meas + byte sizes + transcript path.

## Falsifiers that kill H0 fast

- Any fresh L=3 TAKE (gain>=+2 sustained) → H0 dead, H3 or re-ops.
- R0 L7 TAKE → min7-fresh true → H0 floor wrong, refit with 7-base.
- R5 L9/L10 TAKE → no text penalty → H1 flat likely.
- Non-monotone L* (e.g., R3 > R5) → confound hunt (block split? multi-block? seed artifact), then H3.
