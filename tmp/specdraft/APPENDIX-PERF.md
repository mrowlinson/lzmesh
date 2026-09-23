# APPENDIX-PERF — encode + decode perf MUSTs

## Method gate
- Timings MUST run `nice -n -20` E-component medians, 5–30 reps; MUST report per-case ratio, not pooled. [CR-1045, CR-1049]
- Perf harnesses MUST pre-warm; note realloc-vs-mmap regime flips (S=18K small-N E09-FASTER-23). [CR-1049]

## Encode perf (E09 vs E05)
- E09/E05 trat ~3.5× at small dropping to ~1.06× at large: +1.01s@1M ZERO→+2.97s@4M LINEAR (trat const 1.35×); B5-trat L× treated 509×/bit. [CR-1045, CR-1046]
- Treat trat as fixed ~+70µs + per-match search cost; identical-parse +70µs L9 tax (13/13 shave-matched E09>E05). [CR-1047]
- IDENT≠cheap; E09-loses is normal (+1..+132B via myopic cost): MUST NOT perf-gate on E09≤E05. [CR-1047, CR-1048, CR-1049]
- Search window is speed-only: MUST NOT ratio-gate (window-evicted match → still-valid output). [CR-1048]
- p+1 lazy (T1 MODERATE) + bitlen p-tree (T3 MODERATE, 6 norms skew) are required for identity; hash-table/chain/evict internals (T2 HIGH) blocked on U1. [CR-799]
- Both-paths-fast MUST hold: total workload comparable; neither path slow iff one-hot family. [CR-1049]
- COPYSTEPS 2B small-file tax: 0 allocs/1 call/24–45 insns/0 branches for 2B (34–37% memcpy). [CR-411(i-IDXH)]
- L1 stride + VIS checks + 6B hash bound probe rate; skip parity halves hashing on no-hit runs. [CR-1005, CR-928]

## Decode perf
- Decode-perf is UNMEASURED: no decode rate/latency rows exist (ENCPERF only). A port MUST NOT commit rate MUSTs here. [CR-1049]
- Observed datapoints (NOT gates): raw 1G AC 2560/2321/2267ms; forged 6-block 2G tE1.1s/tD1.3s. [CR-1162, CR-1188]
- Structural bounds a port MAY cite: single-pass lit-first replay (E1); 40-symbol batches; LUT 2^maxlen; no accel in codec path. [CR-1096, CR-1058, CR-1055]
- Decode MUST prioritize correctness gates (C13–C21, leftover, gate order) over rate cuts; no rate cut MAY bypass them. (Policy from CR-800 S5.2.b + CR-1094.)

## OPEN
- U1 internals hash-table/chain/evict (means/medians/std of 5 timers). [CR-800]
- U4 POSIX+thread ctx costs unexplained; U5 eb51 4.5µs opt. [CR-789]
- Decode benchmark battery (rates across modes/sizes/legs) — absent. [CR-1049]
