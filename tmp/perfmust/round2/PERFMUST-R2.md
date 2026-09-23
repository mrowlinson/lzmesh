# PERFMUST-R2 — Apple-vs-port re-measure on post-M15 build (Stage-6 VERIFY)

Date: 2026-09-17 ~06:10. Rig: M1 Max, macOS 27 build 26A428 (shared rig;
other lanes active — see noise notes).
Build: `tmp/portrepo` at MERGE-M15 close (dec-u6i MTF + dec-u6j D-B7 +
enc-u14 E-B4; gates green, smoke PASS). `make all` EXIT 0; sources unchanged
since merge build so no recompile triggered — warning-check recompile of both
sources to round2/bin objects: zero warnings (portrepo mtimes untouched).
Frozen: `bin/liblzmesh.r5.a` md5 cbe8dea65af169623606189d31f9a089,
`bin/port_cli.r5` md5 7c5762100c5ecd3d66cc0f55bd50891a. Quiescence verified
before AND after the run (DECISIONS ends M15, src mtimes frozen 06:02,
lib md5 identical).
Scratch table: port matches Apple exactly (323468/1372044/1388428/8728460,
dec 65536) — full-form port selectors this round.

Method: R1 bench re-run with ONE change: port levels passed full-form
(M14 reverted M1 dual-accept; bare now rejects). TSV level labels stay bare
for R1 comparability. Same matrix (4 sizes x 6 fams x 3 seeds x 4 levels =
288 cells/side), same clock/inners/reps. Decode timed on each side's OWN
bytes.

"encode==decode MUST" read as the three byte-identity MUSTs: (a) port-enc
== apple-enc, (b) port-dec(apple-bytes) == apple-dec, (c) self-roundtrips.

## 1. MUST verdicts + R1→R2 delta

| MUST | R1 | R2 | delta |
|---|---|---|---|
| (a) port-enc == apple-enc | FAIL 90/288 | FAIL 90/288 | UNCHANGED (identical by-fam: random 48, zeros 42, else 0) |
| (b) port-dec(apple) == apple-dec | FAIL 105/288 | **PASS 288/288** | **+183, ALL fams 48/48** |
| (c) self-roundtrip Apple | PASS 288/288 | PASS 288/288 | unchanged |
| (c) self-roundtrip port | PASS 288/288 | PASS 288/288 | unchanged |
| determinism | PASS 0 NONDET | PASS 0 NONDET | unchanged |
| Apple reads port output (xAP) | 288/288 | 288/288 | unchanged |
| A1-ENC-NOINV (MUST-NOT) | PASS 1/55/16 +1B | PASS 1/55/16 +1B | identical census |
| A2-DEC-LEVELBLIND (MUST) | PASS* 2 skewed | PASS* 1 skewed | different set (noise, see §4) |
| A5-RATIO (WARN, 0.5x band) | WARN 49/576 | WARN 49/576 | same count, all zeros run-path |
| port level-blind enc | 66/72 groups | 66/72 groups | unchanged |

(b) is the round's headline: the port decoder now reads EVERY Apple byte
stream in the matrix (text/runs/mixed/edge went 0-9 → 48/48). Cause per
merge log: Huffman decode (M13) + MTF (M15). (a) unchanged as predicted:
E-B2 general COMP (u12, Task-1-only at M15 close) has not landed, and the
6 zeros L0-cutoff misses persist (port L0 still raw 65542/262150B @64K/256K
vs Apple 79/157B run-code; M12 cap still open).

## 2. Throughput MB/s (median over seeds; ratio = Apple-time/port-time, >1 port faster)

text enc A/P/ratio (R1 in parens):
| size   | L0              | L1             | L5             | L9             |
| 1024   | 312/64000/205 (317/64000/202) | 90/64000/710 (93/64000/689) | 81/64000/792 (83/64000/771) | 80/64000/799 (83/64000/769) |
| 16384  | 958/57488/60 (975/73802/76)   | 199/58724/295 (310/77283/249) | 197/64504/328 (238/77283/325) | 99/66332/672 (214/75156/352) |
| 65536  | 939/58254/62 (947/67843/72)   | 317/55026/174 (358/58254/163) | 249/58254/234 (254/29349/116) | 157/54613/347 (197/47387/240) |
| 262144 | 281/50325/179 (1048/58803/56) | 162/46603/288 (353/56182/159) | 88/46954/534 (240/60499/252) | 89/39320/441 (94/52429/558) |

text dec A/P/ratio (own bytes):
| size   | L0            | L1             | L5             | L9             |
| 1024   | 848/44522/53 (848/46545/55)   | 278/44522/160 (271/46545/172) | 261/42667/163 (266/44522/167) | 257/44522/173 (266/44522/168) |
| 16384  | 2247/38825/17 (2293/40960/18) | 1103/40554/37 (1133/41690/37) | 1086/40554/37 (1184/41270/35) | 1160/40756/35 (1186/42118/36) |
| 65536  | 2300/44949/20 (2362/46811/20) | 1184/42281/36 (1212/46811/39) | 1460/41400/28 (1488/51766/35) | 1344/45197/34 (600/16454/27) |
| 262144 | 447/37449/84 (2447/41943/17)  | 632/38364/61 (1011/41663/41)  | 422/37670/89 (1738/41663/24)  | 1632/36363/22 (1698/41663/25) |

@262144 enc A/P by family, R2 (R1 after /):
text 281/50325, 162/46603, 88/46954, 89/39320 (R1: 1048/58803, 353/56182, 240/60499, 94/52429);
random 569/44620, 608/44620, 512/51992, 316/42799 (R1: 959/60485, 801/57199, 780/58790, 661/59349);
zeros 1967/1168, 9105/2963, 4378/1284, 2341/2982 (R1: 1978/2869, 9939/3023, 10066/3029, 2646/2776);
runs 305/44620, 1158/23131, 1026/54240, 438/46258 (R1: 911/55681, 1173/56170, 987/61077, 368/54705);
mixed 921/45590, 174/51150, 68/47301, 36/50734 (R1: 425/61077, 148/55188, 157/59919, 105/60499);
edge 473/50335, 772/48402, 550/49536, 482/48393 (R1: 925/58254, 1049/60485, 1083/52429, 730/57187).

@262144 dec A/P by family, R2 (R1 after /):
text 447/37449, 632/38364, 422/37670, 1632/36363 (R1: 2447/41943, 1011/41663, 1738/41663, 1698/41663);
random 49536/36158, 48029/38359, 52429/38596, 43991/40330 (R1: 60499/41943, 56680/41943, 59919/41943, 59349/41943);
zeros 32601/39320, 4870/224, 5017/278, 5221/261 (R1: 34570/41393, 3666/480, 3896/642, 2559/631);
runs 1539/41943, 5952/40330, 6714/37899, 3734/37226 (R1: 2401/41943, 6168/41663, 6937/41943, 7045/41943);
mixed 2202/37226, 677/39079, 1851/35545, 1942/39320 (R1: 1088/41943, 1177/41387, 2767/41943, 1103/41943);
edge 1865/37010, 9390/36158, 9252/40071, 9475/33467 (R1: 786/41670, 9321/41663, 10066/37005, 9784/41393).

enc/dec time ratio @262144, A/P (<1 = enc faster), R2:
text 1.92/0.71, 3.90/0.82, 5.28/0.75, 16.60/0.78;
random 87.04/0.84, 76.60/0.86, 104.94/0.74, 145.74/0.85;
zeros 16.57/33.05, 0.51/0.10, 1.15/0.24, 2.32/0.09;
runs 3.48/0.86, 5.12/0.71, 6.42/0.70, 8.02/0.75;
mixed 2.50/0.76, 3.88/0.77, 25.46/0.78, 53.25/0.84;
edge 4.38/0.74, 9.55/0.74, 16.81/0.79, 12.22/0.70.

## 3. Ratios + bottleneck notes (delta vs R1 §3)

1. Port zeros-run DECODE still 3-35x+ slower on identical 27B streams
   (worst op-cell 0.008x vs R1 0.028x — deeper tail, same cell class;
   L1/L5/L9 @256K: port 224/278/261 MB/s vs Apple ~5GB/s). MTF/D-B7
   added replay + ceiling work to the decode path; run-fill still
   bytewise. Unchanged finding, slightly worse worst-tail.
2. Port zeros-run ENC still slower on same-27B cells (0.14-0.76x @256K
   L1/L5/L9; u14 E-B4 was a dead-symbol no-op, run-path byte-frozen —
   no change expected, none seen).
3. Port raw DEC still ~25-40% slower on identical raw blobs (random fam
   all 48 cells 0.32-0.99x; one 0.32x tail s0-256K-L1, otherwise same
   band as R1). Fixed framing overhead, unchanged.
4. Port raw ENC ratios still VACUOUS pre-parity ((a) unchanged 90/288).
   No ratio MUST committable; INFO only.
5. Coverage gap UNCHANGED: port L0 zeros ≥64K still raw (M12 open).

## 4. Cross-checks + noise notes

- Apple absolutes swung hard at 256K this run (text enc A L0 1048→281,
  mixed enc A L9 105→36, text dec A L0 2447→447): rig shared with active
  lanes (merge window closed 06:05, other lanes running). Port absolutes
  also dipped ~10-25% at 256K. Ratios move mostly with Apple-side load;
  treat R1↔R2 absolute deltas as noise except the byte-verdict cells.
- R1's 64K-L9 text-dec dip on BOTH sides (A 600, P 16454) is GONE
  (R2: A 1344, P 45197) — confirms it was a transient, as diagnosed.
- R1's port-enc text-64K-L5 dip (29349) also gone (R2 58254).
- A2: 9 identical-stream sets (same count), 1 skewed (runs-256K-s76
  L5/L9, min times 35us vs 56us, skew 0.57) vs R1's 2 skewed zeros
  sets. Different set each run + R1's documented 6.2x same-stream
  tail spread = inter-window noise, not a level effect. Quiet-rig
  rerun still recommended for a clean gate.
- Apple L9==L5 identical streams: 53/72 groups (R2-only datum; R1 did
  not record the hash-level census).

## Files

- `perfmust.c` — R2 bench (port full-form); `perfmust.tsv` — 288 cells;
  `analyze.py`, `analysis.txt` — tables + MUST checks; `run.log`.
- `bin/` — frozen DUTs (`liblzmesh.r5.a`, `port_cli.r5`), built bench,
  warning-check objects. `STATUS-R2.md` — flush log.
