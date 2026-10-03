# r17memo beds (r17-memo, base 5ec2d5d4d; NVME-built, repo holds tables+scripts)

build: cc -O2 -I. enc_loop.c enc_<v>.c lzmesh_dec.c -o loop_<v> (warn 0 all).
loop = tmp/r13l0res/enc_loop.c verbatim. corpus: port/bench/corpus + battery alph.
staged md5s: Q2 tip c5ed7082 / run e52c9f60 / drain d5e60830 (reconstructed) /
union 0e5d9667 / layout 790077a0; Q1 tip 992a8804 / run 3fcff538 / g1 3f930821 /
full d4060747; autopsy stack e4cc8936. dec db4ae6b7 all.
excluded-regen: /Volumes/NVME/lzmesh-cleanroom/waves/r17-memo/{src,bin,asm,pmu/*.tlz}.

## pmu/ — Q2/Q1/autopsy xctrace matrix (99 runs, 1 OOM void+replaced)

tables/cells.csv: agg MetricTable sums (445 rows). lists/chunk*.list: run cells.
agg_r17.py + run_pmu2.sh: recorder (NVME --output + lzpack .tlz + verify + rm raw).
verdicts: DROP-r17-memo-pmu1/2/3/4 + ANSWER-r17-mL9-1 FORMAL.

## flood/ — tL9-1 redundancy beds (bisect/leg/nt/overlap + sweeps)

patch/*.py: 5 patchers (wrap-pattern, anchor-asserted). tables/*: sweep maps,
div lists, bisect outputs. verdicts: DROP-r17-memo-flood1/2 + ANSWER-r17-tL9-1 FORMAL.
