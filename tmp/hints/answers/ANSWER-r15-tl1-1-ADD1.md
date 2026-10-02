# ANSWER-r15-tl1-1-ADD1 (FINAL: sites closed, fusion byte-proven, S4-thread lead)

PRELIM verdicts HOLD, now bedded. beds: site census (tL1) + fusion
variant IDENT 6/6 + asm diff. NEW: S4-thread lead (spec-only, +0.15-0.3).

## (a) FINAL: S3+S4 live, rest 0 (tL1, 4 encodes, per-rep)

build=1/rep. S3e=5 S3t=34626 S3n=34524 (EXACT vs r13 gcov). S4e=5.
S1=S2=S5=S6=0. probes partition takes: [0,2114)[2114,7196)[7196,17292)
[17292,27510)[27510,34626), slot0=0 each. loop2 all memo-hit (0 re-probes:
s3e=5 = loop1 only). K1 subrange cause CONFIRMED empirically.
bed: tmp/r15memo/t2/SITECENSUS-tL1.txt (patch site_census.py).

## (b) parse-KILL STANDS (4 causes + empirical K1)

Unchanged from PRELIM. 5 subranges/rep measured.

## (c) per-site fusion BYTE-PROVEN (spec = PRELIM, verified)

Variant (t2fuse.py, S3+S6): m0/ck IDENT 6/6 (tL1 dd24/82232, mL1 bf3f,
tL5 9780, mL5 a38a, tL9 b022, mL9 971b). asm: probe -61 lines, file
-174 (build-region -174 noisy w/ inline shifts); sb_of inlined both
(0 bl) => no fold surprise; deletion present. rule-4 SATISFIED.
bed: tmp/r15memo/t2/FUSEBYTES.txt. code it verbatim (map +46 to stack).

## S4-THREAD (new lead, spec-only): S4 recomputes S3's bitc exactly

S4 (17891) re-walks the same takes/subrange with the same fn AFTER S3
(5/rep). takes immutable loop1->loop2 (memo comment 18226-18233 states
it). diet: (1) probe publishes bitc[8] (new out-param, sok-gated);
(2) mblk.bitc[8] save/restore; (3) S4 memo-path consumes: bitc=memo,
sufbits=bitc (identical += sb from 0 => provably equal), sbb[slot] =
dsym[slot]>>3 for slot<distc (dsym=(sb<<3)|low, take order == slot
order); slim distc byte-loop replaces take-walk; re-probe path keeps
stock loop. kills 34.6K take-iters + 34.5K sb_of + struct traffic.
price +0.15-0.3 (T2-sized); combined S3+S4 +0.3-0.5 RANGE
(sub-additivity noted). NOT variant-verified: tl1 codes, or memo
follows on request. FULL-battery exactness still required pre-Air.

## Q2/Q3: STANDS (price +0.15-0.3 S3-alone; dbits RE-RUN)

S3-fusion (+0.15-0.3) may close +0.3 alone at top of range; S4-diet is
the 2nd layer (or combined cell). Air decides.
