# r16memo beds (r16-memo, base 2a4cf0966; NVME-built, repo holds tables+scripts)

build: cc -O2 -I. enc_loop.c enc_<v>.c lzmesh_dec.c -o loop_<v> (warn 0 all 9 loopers).
loop = tmp/r13l0res/enc_loop.c verbatim. corpus: port/bench/corpus (pins).
staged md5s verified: tip 992a8804, tl1stack e4cc8936, ship c5ed7082,
mrun 3fcff538, mg1 3f930821, mfull d4060747.
excluded-regen: /Volumes/NVME/lzmesh-cleanroom/waves/r16-memo/{src,bin,*.s}
(recipes here).

## autopsy/ — T2+S4 pricing autopsy (S32 carry #3)

AUTOPSYCENSUS.txt: deleted vs added dynamic counts, 4 cells (tL1/tL5/tL9/mL1).
per-rep tL1: -69K sb_of chains, -69K loop iters, -34.5K sbb stores;
+34.5K fused acc, +34.5K shift-stores, +200 words. S6 0, memo 100%.
asm: stack.s 77094 -> ship.s 77036 = -58 (recon EXACT vs tl1 LANE);
regions probe -43 (clz 2->1) / p16 +87 / multi +11 / build -113, sum -58 EXACT.
verdict: miss cause = data-chain cut priced as predicted-br + H4 floor
misapplied (rule-2 amendment in DROP-r16-memo-autopsy1). PMU A/B queued
post-tL9-RELEASE.

## l1x/ — L1-interaction bisection bed (S32 carry #1)

L1XCENSUS.txt: g1/want/scan counts IDENTICAL 4/4 variants x 3 cells =>
path-change interaction DEAD. G1 gate active on L1 (6/12, 14/20).
DRAINL1.txt: dcalls=0 on L1 (mL9 recon 79% EXACT) => drain DEAD on L1.
verdict: interaction TIMING-only; bisection = tip/run/g1/run+g1
(tL1 +7.4 / mL1 +3.3 unexplained); PMU 4-variant queued; layout test
stays the ship-gate discriminator (DROP-r16-memo-l1x1).

## patch/ — rerun patchers (python, anchor-asserted, apply to staged enc.c copies)

autopsy_census.py OUT <stack|ship> (S3/S6 T2 + S4 walk / fused + memo).
l1x_census.py OUT (g1 + u29/30/32 + scans; shape autodetect).
drain counts via tmp/r15memo/patch/draincensus.py verbatim (recon EXACT).
warts: autopsy ship S4S anchor needed sbb-context (3x `} else {` in slice).
