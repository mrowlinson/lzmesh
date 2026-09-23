# PERFMUST — Apple-vs-port throughput + MUST verdicts (Stage-6 VERIFY)

Date: 2026-09-17. Rig: M1 Max, macOS 27 build 26A428 (shared rig; mergebuild
lane active concurrently — see noise notes).
Build: `tmp/portrepo` rebuilt `make clean && make` EXIT 0, zero warnings.
port_cli md5 dcd5bebeb31de0e7864a96002ad7eb88 (identical to pre-rebuild 05:22
binary; differs from fuzzperf-frozen 44fc56... = mergebuild landed between
lanes). DUT frozen to `bin/liblzmesh.round3.a` before benchmarking.
Scratch table: port matches Apple exactly (323468/1372044/1388428/8728460,
dec 65536).

Method: own C bench (`perfmust.c`, no perfbench/fuzzperf code; their lane
files were read for method + cross-check only). Matrix 4 sizes
(1024/16384/65536/262144) x 6 fams (own word-salad text, random, zeros,
runs, mixed, edge) x 3 seeds x 4 levels = 288 cells/side. mach_absolute_time
clock (clock_gettime quantum is 1us on this rig — v1 rerun), warmup 3,
reps 11, per-op medians, inner iters Apple 4/2/1/1 + port 200/20/5/1 by size
(both sides steady-state hot; per-op ns reported). Decode timed on each
side's OWN bytes. Levels: port bare 0/1/5/9, Apple 0xE00/0xE01/0xE05/0xE09.

"encode==decode MUST" read as the three byte-identity MUSTs: (a) port-enc
== apple-enc, (b) port-dec(apple-bytes) == apple-dec, (c) self-roundtrips.

## 1. MUST verdicts

| MUST | result | detail |
|---|---|---|
| (a) port-enc == apple-enc | FAIL | 90/288: random 48/48, zeros 42/48, else 0 |
| (b) port-dec(apple) == apple-dec | FAIL | 105/288: random 48, zeros 48, runs-1K-L1/5/9 9 |
| (c) self-roundtrip Apple | PASS | 288/288 OK |
| (c) self-roundtrip port | PASS | 288/288 OK — fuzzperf §5 run-path bug FIXED |
| determinism | PASS | 0 NONDET over 288 cells x 2 sides x 2 ops |
| Apple reads port output (xAP) | 288/288 | port output always Apple-valid |
| A1-ENC-NOINV (MUST-NOT) | PASS | 72 pairs: inv 1 (+1B), eq 55, norm 16; never fails |
| A2-DEC-LEVELBLIND (MUST) | PASS* | 9 identical-stream sets, worst min-skew 0.41 on 2 zeros sets; *noise (see §4) |
| A5-RATIO (WARN, 0.5x band) | WARN | 49/576 op-cells below 0.5x, ALL zeros run-path |
| PM-D1..D13 | STATIC | code-inspection rules, not timing-verifiable |

(a) gap detail: 6 zeros misses are L0 @64K/256K only (Apple E00 run-codes to
79/157B multi-block; port L0 falls back to raw 65542/262150B — port L0 run
path has a ~16K cutoff). Runs xPA detail: port reads Apple's tiny 44-50B
L1/5/9 runs streams @1K but NOT L0's 415-454B flavor. Port enc is level-blind
in 66/72 input groups (only the 6 zeros L0-cutoff groups differ).

## 2. Throughput MB/s (median over seeds; ratio = Apple-time/port-time, >1 port faster)

text enc A/P/ratio:
| size   | L0            | L1            | L5            | L9            |
| 1024   | 317/64000/202 | 93/64000/689  | 83/64000/771  | 83/64000/769  |
| 16384  | 975/73802/76  | 310/77283/249 | 238/77283/325 | 214/75156/352 |
| 65536  | 947/67843/72  | 358/58254/163 | 254/29349/116 | 197/47387/240 |
| 262144 | 1048/58803/56 | 353/56182/159 | 240/60499/252 | 94/52429/558  |

text dec A/P/ratio (own bytes):
| size   | L0          | L1           | L5           | L9           |
| 1024   | 848/46545/55| 271/46545/172| 266/44522/167| 266/44522/168|
| 16384  | 2293/40960/18|1133/41690/37|1184/41270/35 |1186/42118/36 |
| 65536  | 2362/46811/20|1212/46811/39|1488/51766/35 | 600/16454/27 |
| 262144 | 2447/41943/17|1011/41663/41|1738/41663/24 |1698/41663/25 |

@262144 enc A/P by family (L0/L1/L5/L9):
text 1048/58803, 353/56182, 240/60499, 94/52429;
random 959/60485, 801/57199, 780/58790, 661/59349;
zeros 1978/2869, 9939/3023, 10066/3029, 2646/2776;
runs 911/55681, 1173/56170, 987/61077, 368/54705;
mixed 425/61077, 148/55188, 157/59919, 105/60499;
edge 925/58254, 1049/60485, 1083/52429, 730/57187.

@262144 dec A/P by family (own bytes):
text 2447/41943, 1011/41663, 1738/41663, 1698/41663;
random 60499/41943, 56680/41943, 59919/41943, 59349/41943;
zeros 34570/41393, 3666/480, 3896/642, 2559/631;
runs 2401/41943, 6168/41663, 6937/41943, 7045/41943;
mixed 1088/41943, 1177/41387, 2767/41943, 1103/41943;
edge 786/41670, 9321/41663, 10066/37005, 9784/41393.

enc/dec time ratio @262144, A/P (<1 = enc faster):
text 2.33/0.71, 2.87/0.72, 7.22/0.69, 18.28/0.77;
random 63.70/0.70, 72.73/0.73, 75.96/0.71, 90.65/0.71;
zeros 17.47/14.72, 0.38/0.16, 0.39/0.21, 0.97/0.21;
runs 2.64/0.76, 5.22/0.74, 6.83/0.69, 8.92/0.79;
mixed 5.51/0.69, 8.32/0.85, 18.09/0.69, 27.54/0.70;
edge 1.38/0.70, 8.88/0.69, 9.68/0.78, 12.41/0.74.

## 3. Ratios + bottleneck notes

1. Port zeros-run DECODE 3-35x slower (0.03-0.33x; ~0.3-2GB/s vs Apple
   ~3-7GB/s on the SAME 27B streams — a true same-work gap). Worst op-cell:
   0.028x. Suspect bytewise fill vs wide fill (PM-D6 REPEAT=fill).
2. Port zeros-run ENC 1.5-4x slower (0.26-0.69x; ~3GB/s vs Apple ~10GB/s).
   Run-detection cost; same 27B output both sides.
3. Port raw DEC ~25-40% slower on identical raw blobs (random fam 0.58-0.95x
   all 48 cells; ~42GB/s vs ~52-75GB/s). Fixed framing overhead, not copy
   bandwidth. Same friction likely in raw ENC setup, hidden by memcpy scale.
4. Port raw ENC 50-770x "faster" is VACUOUS: port emits store/raw without
   compressing (no byte parity). No ratio MUST committable pre-parity; INFO.
5. Coverage gap, not speed: port L0 zeros ≥64K emits raw while Apple E00
   run-codes (79/157B). Unifies the 6 zeros non-parity cells + L0 enc ratio
   <1 there (port copies 256K, Apple writes 157B).

## 4. Cross-checks + noise notes

- Apple absolutes match both prior lanes (text-256K enc A: here
  1048/353/240/94 vs fuzzperf 1040/406/335/338 vs perfbench 914/330/207/207;
  dec A: 2447/1011/1738/1698 vs 2383/1317/1900/1956 vs 2092/1337/1671/1673).
- Outliers (concurrent-load tails, rig shared with mergebuild): text enc
  L9-256K Apple 94 (vs 207-338 priors); text dec 64K-L9 BOTH sides dipped
  (A 600, P 16454); port enc text-64K-L5 29349 (vs ~47-77K siblings).
- A2*: identical 27B zeros stream through the identical Apple decoder shows
  6.2x same-stream tail spread over 60 reps (min 46us/med 53us/max 288us),
  matching the appendix's documented heavy tails. The 2 over-threshold
  min-skew sets are inter-window noise, not a level effect; quiet-rig rerun
  recommended for a clean gate.
- Superseded v1 (`perfmust_coarse.tsv`): clock_gettime 1us quantum zeroed
  fast ops; v1 text (200B period) triggered Apple long-match fast paths.
  v1 verdicts on bytes (288/288 roundtrips, 90/288 parity) reproduced in v2.

## Files

- `perfmust.c` — bench; `perfmust.tsv` — 288 cells; `analyze.py`,
  `analysis.txt` — tables + MUST checks; `probe_level/probe2/probe3/probe4/
  probe6.c` — level-form, clock, text-smoke, tail-spread probes
  (probe4 carried a qsort-elem-size bug, fixed; bench `median_of` unaffected).
- `bin/` — frozen DUTs (port_cli + liblzmesh round2/round3, oracle_probe
  round2) + built bench/probes. `run.log`, `STATUS.md`,
  `perfmust_coarse.tsv`, `analysis_coarse.txt` — run artifacts.
