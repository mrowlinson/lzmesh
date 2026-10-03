# r17memo/pmu (Q2 drain-x-L1 + Q1 runxG1 + autopsy T2+S4)

rig: taskpolicy -t0 -l0 xctrace CPU Counters, opts branch+l1d ex tmp/p22pmu/opts.
reps: branch n=20000 (mL1) / n=2000 (mL1 l1d + tip) / n=500 (rest). sequential,
r-interleaved. hygiene: --output NVME + export xml + agg + lzpack .tlz (nonzero
verified) + delete raw same run. 99 runs, recon EXACT all, 1 OOM void (SIGKILL
load 600) replaced r1b. box load 80-600 (counters immune, cycles unread).
Q2: mL1 (br inconc +-4 / ld +5.2 / st -2.3 / flat miss) + tL1 (same shape) +
tL5 (cost +taken/+ld/+st) => spill-store mechanism (DROP-pmu2/3).
Q1: mL1 ld -1.68/st -2.73 + tL1 ld -4.25/st -1.59 INTER (memop-work NAMED) +
taken counter-cost + flat miss (DROP-pmu4).
autopsy: br -5.8/taken -3.9/ld -4.0/st -2.5/ldmiss -5.5 (rule-2 CONFIRMED).
