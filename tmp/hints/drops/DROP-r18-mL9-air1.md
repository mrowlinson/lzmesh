# DROP-r18-mL9-air1 (ab1 union'-vs-tip n=35: 3 SEP faster + tL5e -1.4 slower + mL9e +4.0 OV)

lane: r18-mL9 | base c9f8cefd vs union' 91e0c10c | Air gate, load 1.09-1.10 flat, pin t0l0, gates 12/12 PASS.
job: r18ab.sh pid 71244, exit 0, R18AB-DONE. recon IDENT (mL9 32708 both).

## flagship enc (uplift, verdict)
- tL1e +3.6 SEP faster. mL1e +8.5 SEP faster. mL5e +5.0 SEP faster.
- tL5e -1.4 SEP SLOWER (106.56 (106.04-106.97) -> 105.04 (104.62-105.41)). SHIP-BAR KILL.
- mL9e +4.0 OV (107.85 (104.29-108.79) -> 112.21 (108.17-113.22); overlap 108.17-108.79, needs ~+0.6pp at band bottom).
- tL9e +0.7 OV. rest 18 OV (dec + zeros, all overlap, no other slower).
- verdicts: 4 SEP (3 faster + 1 slower) / 20 OV. 0 SEP-slower bar FAILED.

## base in-band check (vs R18 matrix port)
- ab1 bbase vs matrix18 port: tL1e 139.59 vs ~139 (matrix), mL1e 175.32, mL5e 133.26, mL9e 107.85 vs 106.66 (+1.1% in-band), tL9e 87.38 vs 87.08 (+0.3%). staged base == tip (no drift).

## reads
- tL5e -1.4 = memo Q2c tL5-cost axis REALIZED on D20 base (+4.5% taken/+9.4% ld class). diet guards perturb L5 codegen (spill-store shape). L5-neutrality FAILED => union' unshippable as-is.
- mL9e +4.0 OV (was R16 +3.7 OV): diet+runscan on D20 hold the prize, need ~+0.6pp (H9-sink queued: -33k br-evals/rep).
- R16 ab1 had tL9e +1.0 SEP 4th; D20 tip absorbed it (tL9e +0.7 OV now). tL1e +3.6 (was +4.7): partial absorb.
- QUESTION-r18-mL9-1 filed: tL5e attribution (drain vs runscan) + L5-neutral reformulation + H9-sink PMU price.
- Air RELEASED after pull (H9 bytes + memo input before re-claim; tL9 next).

## evidence
tmp/r18mL9/air/ab1/ (cmp.txt + GATE.log + build logs + md5s + 10 TSVs) + NVME waves/r18-mL9/air-ab1/ (full ab/ incl .o/.a).
