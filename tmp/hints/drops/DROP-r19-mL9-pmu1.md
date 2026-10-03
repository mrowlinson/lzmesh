# DROP-r19-mL9-pmu1 (T-prefetch V1 PMU pair: +branches/+fills cost, -5% cycles; AIR DECIDES)

lane: r19-mL9 | tip 3fec8aa3 vs V1 (u37_best hoist, L9-only) | mixed-L9 500reps, xctrace CPU Counters l1d r3 + branch r2, taskpolicy-t0l0, load 111-199.
rig: 10/10 rc0, recon OK all, raws packed+rm same run. PMU RELEASED (memo next).

## retired (load-immune, TIGHT)
- branch: tip 1.103G/1.103G vs V1 1.133G/1.133G => +2.7% (level-check + reshape; +60K/rep unexplained by +1/query alone).
- taken: tip 656.7/657.5M vs V1 678.3/678.4M => +3.3%.

## speculative l1d (r3/side)
- ld_uop: tip 1.68-1.71G vs V1 1.79-1.80G => +6% (prefetch uops).
- st_uop: tip 1.28-1.31G vs V1 1.33G => +2.5% (spill +34 static realized).
- miss_ld: tip 35/51/51M (r1 cold outlier) vs V1 70.9/71.2/72.0M => +39% ex-cold (prefetch FILLS by construction; demand-miss inseparable in counter).

## cycles (load-noisy, directional)
- l1d: tip 2.30/2.53/2.79 vs V1 2.37/2.39/2.44. branch: tip 2.573/2.628 vs V1 2.441/2.503.
- medians 2.60 vs 2.47 => -5.0%. ex-cold-outlier (tip l1d-r1 2.30): 4/4 tip >=2.53 > all 5 V1 <=2.503 (disjoint).

## read
- V1 trades +3% branches/+6% ld/+fills for -5% stall cycles. costs throughput, benefit latency. PMU cannot close (benefit in noisy metric). AIR n=35 DECIDES.
- -S: parse ins -3, prfm +3, ld -15, st +26, br -2, bl flat, spill +34, reload +4. file 76994 -> 76984.
- next: FULL-V1 bytes (differential vs tip) -> Air gate tip-vs-V1 -> layout-perturb if SEP. V2 (h2+h3-only) held as pollution fallback.

## consumes
- DROP-r19-mL9-qcensus1 (ticket) | HINT-P22-PMU (method) | matrix-1 (H9 base medians).
