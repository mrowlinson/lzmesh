# r20memo beds (r20-memo, base b1998617f H9 3fec8aa3; NVME-built, repo holds scripts)

build: cc -O2 -I. enc_loop.c <enc_var>.c lzmesh_dec.c -o loop_<var> (warn0).
loop = tmp/r13l0res/enc_loop.c verbatim. corpus: port/bench/corpus.
tip md5s: enc 3fec8aa3 / dec db4ae6b7 (EXACT, 0 R19 ships).
recon: tL9 79169/b022 + mL9 32708/971b + mL1 34181/bf3f + tL1 82232/dd24 +
mL5 32799/a38a + tL5 79704/9780 (EXACT, all rigs).
counts: destructor-aggregated over warmup+reps (n=2 => 3 encodes; per-rep /3).
excluded-regen: /Volumes/NVME/lzmesh-cleanroom/waves/r20-memo/{src,bin,asm,
cov,pmu,bytes,tmp/*}.

## patch/ — patchers (all warn0, bytes-gated EXACT, IDENT-x2)

mk_peekmix.py: enc_tip.c -> enc_peekmix.c. L9 lazy-peek census (entry
snapshot clen/cdist/litrun/t4q + h1/h2/h3 slot probe at pp + winner
track r0/h/n2). DROP-peekmix1: mixed CLOSE (16.76 vs 16.82, h1empty
wins 7.4%, all3empty dead 62/rep, clen>=8 2.33 vs 2.32).
mk_emit.py: enc_tip.c -> enc_emit.c. build-side entry counters + arg
volumes (radix/msort/rassign/g1/hord/split/probe/meas/emit/multi).
CAVEAT (owned, corrected): rassign counter mislanded inside 256-loop
(single-line `{` head) => counted loop-trips 3072; truth (emit2) 12-16
FULL calls. all other sites verified correctly placed.
mk_emit2.py: enc_tip.c -> enc_emit2.c. lengths/tryq/s3huff/p1solve +
rassign outcome split (null/uns/n2/full). DROP-emit1 joint: lengths/
tryq/p1solve 0 on flagships; rassign all FULL.
mk_simd.py v2: enc_tip.c -> enc_simd.c. i5_span/flood arm-trip split +
h1-main d1..d4 collision census + C1 fires. DROP-simd1: 100% hot
h1-main; text <=0.36% / mixed ~52% collide; SIMD KILLED. (v1 targeted
g6_store: 0 trips, dead on L9, scrapped + owned.)
t1support1: static census only (no rig): big[] reader/writer/init
inventory + R19 PMU store-share cross-check + holes (GEN-WRAP etc).
mk_dup.py: enc_tip.c -> enc_dup_{split,hemit,probe}.c. duplicate-call
PMU variants (2nd call same args, return discarded); recon EXACT gates
idempotence (all 3 EXACT). DROP-q1emit1: split TOP, no micro >=0.5%.
mk_best.py: enc_tip.c -> enc_best.c. rename-wrap duels (m4/t4/j3
calls+wins) + rep (calls+have) + extend (need/delta hist) + force
counter. DROP-bestcall1: picked-over CONFIRMED.
mk_loskiptag.py: enc_tip.c -> enc_loskiptag.c. tag-watch (69 sites:
tag non-same-lo, clear on all stores, watch 18 query loads, reset at
parse entry). DROP-losskip1: 243/leg EXACT, 26 consumes/rep.
mk_loskip.py: enc_tip.c -> enc_loskip.c. unconditional span_lo skip
(8 loops). DIVs text-L9 (79171) => Q2 CLOSE. measure-only.
emit_s_census.py + q1_agg.py: -S per-leaf census + PMU delta
aggregation (smoke-block skip + outlier note in drop).
