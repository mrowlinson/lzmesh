# r19memo beds (r19-memo, base abdcc25b9 H9 3fec8aa3; NVME-built, repo holds scripts+tables)

build: cc -O2 -I. enc_loop.c enc_tip.c lzmesh_dec.c -o loop_tip (warn0).
loop = tmp/r13l0res/enc_loop.c verbatim. corpus: port/bench/corpus.
tip md5s: enc 3fec8aa3 (H9-sink SHIP in tip) / dec db4ae6b7 (EXACT).
recon: tL9 79169/b022 + mL9 32708/971b + mL1 34181/bf3f + tL1 82232/dd24 +
mL5 32799/a38a + tL5 79704/9780 (EXACT).
excluded-regen: /Volumes/NVME/lzmesh-cleanroom/waves/r19-memo/{src,bin,asm,
cov/*.profraw,cov/*.profdata,cov/*.json,pmu/raw,pmu/exp,pmu/tsv,pmu/tlz,
bytes/*,build/*,covjoin*.bin,tmp/*}.

## patch/ — patchers + drivers (all warn0, bytes-gated)

mk_shadow.py: enc_tip.c -> enc_shcnt.c (0, count) / enc_shelide.c (1, full
elide) / elide=2 lo-only bed. 50 store sites (45 single + 5 g6 tails):
counters (writer,leg) + last-writer side tables + span same-value + sameLW
+ lo flags + set-hash (xor+sum) + coverage + samebufs + covjoin dump +
R19_TARGET value-trace. loop_shadow.c driver (reset/report).
mk_fuse.py: clean ship-shapes (NO counters): lo `if (i!=span_lo||tbl[s]!=v)`
+ full `if (tbl[s]!=v)` at 17 span sites. EXACT 8/8 + FULL/HOLD/FRESH NEW=0.
asm_census.py: u37_parse -S census (tip + lo/full deltas).
arcs_extract.py: llvm-cov guard/call/body counts (S1-S8 + k2/t4 heads).
agg_tables.py: cells.csv -> r18-style per-rep SEP/ovl tables.

## pmu/ — qformal 24/24 (tip/lo/full x tL9/mL9 x branch/l1d x r2 n=500)

run_pmu19.sh (r18 rig re-pointed) + qformal.list + agg_r18.py (verbatim) +
cells.csv (108 rows) + qall_tables.txt. rc0/0 VOID, recon EXACT, cycles
UNREAD (load 72-183). verdict: lo/full BOTH net-negative (DROP-pmu1).

## tables/ — (reserved; tables live in pmu/qall_tables.txt + drops)

## cov/ — (reserved; linecounts in NVME cov/*.cov.json, IDENT x2)
