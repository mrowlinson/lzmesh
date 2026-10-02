# r15memo beds (r15-memo, tip a131f7ce8; NVME-built, repo holds tables+scripts)

build: cc -O2 -I$W/src enc_loop.c enc_<v>.c lzmesh_dec.c -o loop_<v> (warn 0 all).
loop = tmp/r13l0res/enc_loop.c verbatim. corpus: port/bench/corpus (pins).
tip recon EXACT vs r14 (tL1 dd24/82232, mL1 bf3f/34181, tL5 9780/79704,
mL5 a38a/32799, tL9 b022/79169, mL9 971b/32708).
excluded-regen: /Volumes/NVME/lzmesh-cleanroom/waves/r15-memo/{src,bin,*.s,*.log}
(recipes here; see lane for patcher notes incl 2 fixed bugs).

## t2/ — T2 sites + fusion proof (tl1 Q1)

SITECENSUS-tL1.txt: S3e=5 (34626t/34524n) + S4e=5, S1/S2/S5/S6=0;
probes partition [0,2114,7196,17292,27510,34626]. r13 gcov recon EXACT.
FUSEBYTES.txt: fusion variant IDENT 6/6 + drain-diet IDENT 6/6 (m0/ck);
asm probe -61, file -174, sb_of inlined (rule-4 ok).

## n2/ — n2 win census (mL9 Q1; 3 encodes each, /3 per rep)

mL9.n2 + tL9.n2 raw (48-cell ev/r0h/hh/w6/n2e/n2h + win-len hist).
mL9: n2e 4656/rep, n2h 37, n2w 3 (c=3/21/35); tL9: n2w 14 (c=3/6/9/21).
r14 recon EXACT (ev/n2e/n2w). verdict: sub-cut DEAD (wins every
len+dist bin both corpora; D0 killed by tL9 c=6).

## drain/ — drain+flood census (mL9 Q2; 3 encodes, /3 per rep)

DRAINCENSUS.txt: mL9 empty drains 79% (21827/rep), spans 93% <=15,
flood 508x258pos clean-100%; tL9 qn0 50%, spans 99.6% <=15.
verdict: empty-gate diet EXACT (IDENT 6/6), +0.5-1.0 RANGE.

## patch/ — rerun patchers (python, anchor-asserted, apply to tip enc.c copy)

site_census.py (S1-S6 + probe log), t2fuse.py (S3+S6 fusion), n2census.py
(r14 lazy verbatim + n2have/win-len), draincensus.py (q/span/flood),
draindiet.py (3 empty-gates). each: cp enc.c + patch + build.
known warts: site_census.py has 2 dead `if False` branches (work, ugly);
t2fuse S3-hoist bug caught by bytes (fixed, 6/6 IDENT after).
