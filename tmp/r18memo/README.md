# r18memo beds (r18-memo, base 0001e940f; NVME-built, repo holds tables+scripts)

build: cc -O2 -I. enc_loop.c enc_tip.c lzmesh_dec.c -o loop_tip (warn 0).
loop = tmp/r13l0res/enc_loop.c verbatim. corpus: port/bench/corpus.
tip md5s: enc c9f8cefd / dec db4ae6b7 / bank union 0e5d9667 (EXACT).
recon: mL1 34181/bf3f + tL1 82232/dd24 + tL9 79169 (EXACT vs R17/gate1).
excluded-regen: /Volumes/NVME/lzmesh-cleanroom/waves/r18-memo/{src,bin,asm,cov/*.profraw,cov/*.profdata,cov/*.json,pmu/*}.

## cov/ — arc census (llvm-cov, mL1/mL5/tL9 linecounts)

loop_cov (-fprofile-instr-generate -fcoverage-mapping -O2 warn0) n=1 x levels.
mL1 x2 runs segment-IDENTICAL (27093 segs, 0 diffs). level-dead matrix:
k2 L5-only / t4 L9-only / L1 fully clean (guards 0, unswitched).
verdicts: DROP-r18-memo-census3/4.

## pmu/ — xctrace rig STAGED (0 runs; tL9-priority)

run_pmu.sh + agg_r18.py (r17 verbatim, paths re-pointed) + branch/l1d opts.
LZ eigene bin/lzpack (selftest PASS). runs only on Q-demand + tL9 idle.

## -S census (census1/2; .s files NVME src/)

u37_parse 19288 asm / ld2087 / st1790 / br1352 / bl332. 8 drain sites table
(census1). stub-body delta -5382 asm / -744 ld / -664 st (census2).
