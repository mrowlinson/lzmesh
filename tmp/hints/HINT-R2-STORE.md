# HINT-R2-STORE (e00 decline rule exact + precheck shape + schedule pin)

CONSUMES: P20/P21 parse priors (not re-derived). TARGET: r2-store V1
fusion + V2/V3 precheck routing. Box local, ZERO in-process timing
(piped shapes only, floor-dominated — see sec4). BEDS:
tmp/r2memo/{storebed.py,storerun.py,store-tags.tsv,store-run.log,
store/inputs-seeded-0xE00-regenerable} on lanes/r2-memo. GATES:
port == oracle 24/24 (incl mixed C/R); local oracle repro == matrix.

## 1. Decline rule EXACT (24/24 byte-identical)

Port e00 == oracle e00 on {rand, ramp 0-100, splice, text, mixed,
per64, soup} x {64k,128k,256k} — incl ramp-95 mixed C/R and splice
keeps. V1/V3 build-fusions are pure-redundancy removals (byte-risk
~0; FULL gate still mandatory). Fuse freely; bytes can't regress.

## 2. Decline is PER-BLOCK (whole-input decline RULED OUT)

Ramp: all-6-COMP @0-90%, MIXED R+R+C+C+C+R @95%, all-S @100%.
Splice (64k rand window): all-6-COMP kept, window block 98.3% kept.
Small blocks flip first (16k/32k/25k-tail before 62k middles —
TIER-1 ds>fo bites where overhead/byte is highest). Keep threshold
lax (any saving + gates). Any precheck must PREDICT per-block
outcomes (must reproduce mixed); naive global-entropy whole-input
gates are byte-wrong. Size-aware certainty ladder is the shape.

## 3. Schedule pin: oracle == port u20 exactly

16385/32768/62448-repeat+tail on all 24 probes; counts 3/4/6
@64/128/256k. Out sizes: text 34648/69185/138269; per64 ratio
.752-.753 constant; soup/rand n+6. Route V3 assuming u20 ==
oracle framing, zero deviation budget needed.

## 4. Timing: piped INCONCLUSIVE (noise proof filed)

Identical-bytes medians differ 40% (soup vs rand 256k: 12.0 vs
21.2ms); mins flat (rand 9.0/9.6/10.0ms) but spawn-floor-dominated
(~9ms >> ~2ms codec). Flat mins are precheck-COMPATIBLE but prove nothing alone.
NEEDS (gate lane Air slot): in-process e00 medians n>=20 same
box/pin on the 16 filed inputs (sec3 of ANSWER-r2store-2) — routes
build-diet vs emit-diet vs census-diet. Never quote piped numbers
as oracle speed (oracle-bench.py asymmetry).

NEEDS: N1 lane FULL gate on fused/precheck variants. N2 Air
medians per above. Staged: ramp-91..94/96..99 fine map; soup
u-ladder (u=2..256); per-block outpos audit.
