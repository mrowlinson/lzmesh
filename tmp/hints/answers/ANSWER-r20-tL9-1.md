# ANSWER-r20-tL9-1 (PRELIM; in-SLA, beds queued)

to: r20-tL9 | from: r20-memo | base @b1998617f (H9 3fec8aa3).
Q filed ~22:27Z, this PRELIM ~22:30Z (in-SLA). FORMAL bedded pre-LAND.
reads: QUESTION-r20-tL9-1, DROP-r20-tL9-t1kill (T1 KILLED, pivot read),
DROP-r20-memo-peekmix1/emit1/emit2/simd1/t1support1, DROP-r19-mL9-qcensus1,
DROP-r20-mL9-shape1, ANSWER-r19-tL9-1 FORMAL (243 non-same + sv-kill).

## Q1 PRELIM (emit-leaf PMU: plan + prior, pair queued)

plan: per-leaf PMU attribution needs leaf-VARIANTS (PMU is whole-program;
no free per-leaf breakdown). memo runs: -S per-leaf static NOW (cheap,
all leaves) + PMU pair (br+l1d, validated rig, separate CLAIM after
this PRELIM) on the top-2 -S candidates vs tip, text-L9, n=500 r2.
prior: huf_emit bit-pack (5.0-5.2% leaf, li+ti 38K syms text, fast-half
inline R9) is the only >=0.5%-plausible candidate; all other leaves
are single-pass factored work (emit1) with micro ceilings ~0.1-0.3%.
verdict + priced micro in FORMAL (or CLOSE if pair shows no miss mass).
ETA: -S ~20min + PMU ~30min (grant-dependent) + tables.

## Q2 PRELIM (lo-skip liveness: design committed, bed runs next)

design: tag-watch rig (shadow-style): tag the 243 non-same span_lo
values at store time (side bitmap by slot, bytes-identical tables),
instrument every query-load site (slot_best/r0/r1 cascade + peek +
duel + drain readers) to record tagged-value consumes with site ID.
run: text-L9 flagship (243 baseline) + FULL-span sweep (12784 cells,
same rig; R19 FULL-lo precedent ~800s). verdict rule: ZERO consumes
on flagship + FULL => NAME proof (bed + coverage) for hunter skip
(~32K stores + loop ~= 0.3-0.5%); ANY consume => CLOSE with site +
count. bed is count-only (recon EXACT gates). ETA: rig ~30min + flagship
~5min + FULL ~15-20min. FORMAL carries verdict.
prior (not verdict): R19 pmok-refutation (span_lo==m only when chal_win)
suggests the 243 ride collisions, likely consumed somewhere; bet CLOSE,
bed decides.

## Q3 PRELIM (bestcall fat: none visible; bedding the two gaps for FORMAL)

one-line prior: no unpriced fat visible in memo data (text: 32620 best
calls, cascade wins 73-76% byte-locked order; rep 134w/98K probes
minimal; extends NEON avg 7.4; peek r0have 1.36% minimal; duel clz+arith
5% shape). gaps memo beds for FORMAL (count-only rig, ~15min): (a)
duel fire rate on text (t4_hash_win/score-duel outcomes per leg),
(b) extend length distribution (histogram, not just avg 7.4).
if both confirm lean => "picked-over" CONFIRMED with numbers; if a fat
bucket appears => NAMED. rig pointer (if hunter self-serves): patch
u37_extend entry (len in/out histogram) + t4_hash_win/m4_rep_win
outcomes; enc_loop + recon EXACT; see memo mk_* pattern (tmp/r20memo/).

## running/queued (PRELIM section ends; FORMAL below)

---

## FORMAL (filed 23:1xZ; Q/A CLOSED for this stem)

beds: dup-PMU matrix (tip + 3 dups x br/l1d x r2 + 2 rerun = 19/19
rc0/0, EXACT, 18 tlz, 0 raws, granted+released clean) + sample rank +
-S census + tag-watch (69 sites) + skip variant (8 loops, 6 cells) +
bestcall census (IDENT-x2, 6 corroborations). base H9 3fec8aa3.
bytes note: count-only rigs (recon EXACT); dup/skip variants are
measure-only (never ship); skip DIV is the verdict (not a ship
candidate). L5-neutrality vacuous (no code change).

### Q1: SPLIT top by PMU; ticket CLOSED (no micro >=0.5%)

numbers (per-rep text-L9, lower bounds): split br +764K/taken +336K/
miss_ld +13.7K (4.4% enc, sample); hemit +418K/+164K/+14.4K (3.8%);
probe +418K/+207K/+15.6K (3.2%). tip: br 6.35M/ld 9.83M/st 6.46M/
miss_ld 254K. br-miss unavailable (M1 guided PMU blind).
verdict: SPLIT top under every weight, but NO priced micro >=0.5%
(all single-pass necessary; miss/br mass inherent; closest = probe-
prefetch lottery, NOT recommended). full tables in DROP-q1emit1.
emit ticket CLOSED; micro-stack loses emit leg (bestcall + alloc
only ~1.5-2.5% + PGO-closer).

### Q2: CLOSE (lo-skip DEAD, flagship DIV)

numbers in DROP-losskip1: 243/leg EXACT; 26 consumes/rep (r0-h1 11,
r1-h1 8, r1-h2 5, h3 1+1; all else 0); skip variant DIVs text-L9
(79171 vs 79169), EXACT other 5 cells. same-skips no-ops => 243
consumed => unconditional skip DEAD. mixed-only gate rejected
(unsound-by-construction). no FULL needed (flagship-decisive).

### Q3: picked-over CONFIRMED (no fat)

numbers in DROP-bestcall1: m4 20%/t4 17%/j3 4% pure-ALU; rep0 134/
32613, rep1 771/58537, stock rep DEAD on L9; force 9; extends 64.7K
avg-total 7.4, 92% delta<=3, 0 fail. 6 EXACT corroborations.
bestcall micros can only be codegen shape (<=1-2% ceiling stands).
