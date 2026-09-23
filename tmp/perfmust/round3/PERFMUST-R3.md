# PERFMUST-R3 — Apple-vs-port re-measure on post-M21 build (Stage-6 VERIFY)

Date: 2026-09-17 ~07:55-08:00. Rig: M1 Max, macOS 27 build 26A428 (shared rig;
other lanes active — see noise notes).
Build: `tmp/portrepo` at MERGE-M21 close (round-9: enc-u18 SHAPE-P-SUF +
dec-u6p D-B2 u32-wrap; gates green 474 PASS, smoke PASS). `make all` EXIT 0;
sources unchanged since merge build so no recompile triggered — warning-check
recompile of both sources to round3/bin objects: zero warnings (portrepo
mtimes untouched).
Frozen: `bin/liblzmesh.r9.a` md5 7cb4a1f3ee5e0e37ca475a83d828e0bb,
`bin/port_cli.r9` md5 90d3199173e72e4967b0d22d0608a2a0. Quiescence verified
before, during AND after all runs (DECISIONS ends M21, src mtimes frozen
07:30/07:46, lib md5 identical). M-version = M21.
Scratch table: port matches Apple exactly (323468/1372044/1388428/8728460,
dec 65536) — full-form port selectors this round.

Method: R2 bench re-run verbatim (perfmust.c identical; same 288-cell matrix,
clocks, inners, full-form port levels) PLUS two R3 additions: (1)
perfmust_extra.c, a 37-cell targeted probe of shapes new since R2
(u12/u15/u17/u18 — the main matrix cannot see them, see §4); (2) delta.py, an
R2↔R3 TSV join giving per-cell absolute deltas on identical-byte cells
(rig-noise control). Decode timed on each side's OWN bytes.

"encode==decode MUST" read as the three byte-identity MUSTs: (a) port-enc
== apple-enc, (b) port-dec(apple-bytes) == apple-dec, (c) self-roundtrips.
Spec reference: SPECFINAL-v2.md App. B (PM-D1..PM-D13, A1 MUST-NOT
E09<=E05, A2 F-f level-blind decode).

## 1. MUST verdicts + R2→R3 delta (288-cell matrix)

| MUST | R2 | R3 | delta |
|---|---|---|---|
| (a) port-enc == apple-enc | FAIL 90/288 | FAIL 90/288 | UNCHANGED (by-fam identical; port byte changes 0/288) |
| (b) port-dec(apple) == apple-dec | PASS 288/288 | PASS 288/288 | unchanged |
| (c) self-roundtrip Apple | PASS 288/288 | PASS 288/288 | unchanged |
| (c) self-roundtrip port | PASS 288/288 | PASS 288/288 | unchanged |
| determinism | PASS 0 NONDET | PASS 0 NONDET | unchanged |
| Apple reads port output (xAP) | 288/288 | 288/288 | unchanged |
| A1-ENC-NOINV (MUST-NOT) | PASS 1/55/16 +1B | PASS 1/55/16 +1B | identical census |
| A2-DEC-LEVELBLIND (MUST) | PASS* 1 skewed | PASS 0 skewed | different draw (noise, see §5) |
| A5-RATIO (WARN, 0.5x band) | WARN 49/576 | WARN 62/576 | +13, all enc-side (see §3.1) |
| port level-blind enc | 66/72 groups | 66/72 groups | unchanged |

(a) unchanged as predicted: E-B2 seq/text general COMP still open, and none
of u12/u15/u17/u18 fires on any matrix input (join: port bytes 0/288 changed;
Apple bytes 0/288 changed — both sides bit-stable across rounds).

## 2. Throughput MB/s (median over seeds; ratio = Apple-time/port-time, >1 port faster)

text enc A/P/ratio (R2 in parens):
| size   | L0              | L1             | L5             | L9             |
| 1024   | 316/51200/162 (312/64000/205) | 91/20078/220 (90/64000/710) | 82/21787/265 (81/64000/792) | 81/20078/247 (80/64000/799) |
| 16384  | 913/73802/81 (958/57488/60)   | 265/52513/198 (199/58724/295) | 114/64000/562 (197/64504/328) | 49/63015/1280 (99/66332/672) |
| 65536  | 974/50764/52 (939/58254/62)   | 351/51401/146 (317/55026/174) | 228/55026/241 (249/58254/234) | 192/57843/302 (157/54613/347) |
| 262144 | 880/44620/51 (281/50325/179)  | 163/48029/295 (162/46603/288) | 131/51992/398 (88/46954/534) | 55/49932/910 (89/39320/441) |

text dec A/P/ratio (own bytes):
| size   | L0            | L1             | L5             | L9             |
| 1024   | 848/44522/53 (848/44522/53)   | 278/44522/160 (278/44522/160) | 264/42667/162 (261/42667/163) | 263/42667/162 (257/44522/173) |
| 16384  | 2203/39767/18 (2247/38825/17) | 1080/39961/37 (1103/40554/37) | 1127/40157/36 (1086/40554/37) | 1160/39767/34 (1160/40756/35) |
| 65536  | 2313/43954/19 (2300/44949/20) | 1177/42974/37 (1184/42281/36) | 1467/43230/29 (1460/41400/28) | 1488/43954/30 (1344/45197/34) |
| 262144 | 2325/40077/17 (447/37449/84)  | 592/34009/57 (632/38364/61)   | 1656/40071/24 (422/37670/89)  | 775/37670/49 (1632/36363/22) |

@262144 enc A/P by family, R3 (R2 after /):
text 880/44620, 163/48029, 131/51992, 55/49932 (R2: 281/50325, 162/46603, 88/46954, 89/39320);
random 605/52862, 482/52429, 565/46946, 251/50734 (R2: 569/44620, 608/44620, 512/51992, 316/42799);
zeros 938/673, 9390/1446, 9605/1256, 1874/1048 (R2: 1967/1168, 9105/2963, 4378/1284, 2341/2982);
runs 690/48771, 1126/45590, 877/44942, 763/42227 (R2: 305/44620, 1158/23131, 1026/54240, 438/46258);
mixed 803/50734, 236/49536, 185/48771, 96/52429 (R2: 921/45590, 174/51150, 68/47301, 36/50734);
edge 765/54716, 932/53314, 980/53314, 763/52002 (R2: 473/50335, 772/48402, 550/49536, 482/48393).

@262144 dec A/P by family, R3 (R2 after /):
text 2325/40077, 592/34009, 1656/40071, 775/37670 (R2: 447/37449, 632/38364, 422/37670, 1632/36363);
random 52873/37675, 48402/39569, 53773/38130, 52862/39821 (R2: 49536/36158, 48029/38359, 52429/38596, 43991/40330);
zeros 31145/37904, 5033/315, 5558/279, 4942/279 (R2: 32601/39320, 4870/224, 5017/278, 5221/261);
runs 2284/38130, 6009/41663, 7045/40077, 6665/36792 (R2: 1539/41943, 5952/40330, 6714/37899, 3734/37226);
mixed 2294/39569, 2198/39073, 2823/40077, 2853/39569 (R2: 2202/37226, 677/39079, 1851/35545, 1942/39320);
edge 2258/39815, 9694/41663, 9986/41393, 10018/38130 (R2: 1865/37010, 9390/36158, 9252/40071, 9475/33467).

enc/dec time ratio @262144, A/P (<1 = enc faster), R3:
text 2.40/0.85, 3.35/0.72, 12.69/0.77, 20.72/0.80;
random 87.44/0.71, 102.37/0.75, 95.23/0.80, 166.60/0.78;
zeros 30.49/56.31, 0.54/0.32, 0.58/0.35, 2.64/0.28;
runs 3.31/0.78, 5.47/0.93, 8.21/0.83, 8.66/0.85;
mixed 2.86/0.78, 9.43/0.74, 15.40/0.82, 29.97/0.76;
edge 2.95/0.75, 10.40/0.78, 10.07/0.75, 13.12/0.73.

Per-cell absolute join R3/R2 (>1 = R3 faster) on identical-byte cells:
enc zeros port med 0.49 min 0.11 (42 cells) | apple med 0.98;
dec zeros port 1.05 | apple 1.01; enc random port 0.98 | apple 1.00;
dec random port 1.00 | apple 1.00; enc text port 0.94 | apple 1.00;
dec text port 1.00 | apple 1.00. Only enc-zeros moved systematically (§3.1);
all table swings elsewhere are per-cell noise (Apple min tails 0.17-0.36).

## 3. Ratios + bottleneck notes (delta vs R2 §3)

1. NEW (round's headline): port zeros-run ENC ~2x slower systematically
   (join med 0.49 over 42 identical-27B cells; Apple med 0.98 = not rig
   noise). Worst op-cell 0.11. Consistent across seeds/levels (64K L1:
   2980/2970/2859 → 1479/1200/1456; 256K L1: 1252/2972/2963 →
   789/1446/1465). Likely cause: u12/u15/u18 want_comp shape analysis
   (period detection) added to the enc path runs on run inputs too.
   Lane-owned perf follow-up; bytes unchanged (still 27B, still accepted).
2. Port zeros-run DEC flat (join 1.05; L1/L5/L9 @256K: 315/279/279 vs R2
   224/278/261 MB/s vs Apple ~5GB/s — still 3-35x+ slower on identical
   27B streams, bytewise fill; worst A5 tail IMPROVED 0.008 → 0.021).
3. Port raw DEC still ~15-30% slower on identical raw blobs (random fam
   0.59-0.93x; one 0.297 tail s76-256K-L5, same transient class as R1/R2
   tails). Fixed framing overhead, unchanged.
4. NEW sub-0.5 class: runs-1K enc s38 L1/L5/L9 (0.21-0.28x; port emits
   1030B RAW vs Apple 44B COMP — port does raw work slower than Apple
   does comp work, same shape-analysis overhead signature as item 1).
5. Port raw ENC ratios still VACUOUS pre-parity ((a) unchanged 90/288).
   No ratio MUST committable; INFO only.
6. Coverage: L0 zeros ≥64K still RAW in-matrix (M12 multi-block window is
   62881..65535 only; ≥65536 falls back to RAW — see §4). L0-cutoff
   misses persist (port 65542/262150B vs Apple 79/157B).

## 4. Extra probe: new-since-R2 shapes (37 cells, all OK/OK, nondet 0/0)

Totals: parity 16/37, xAP 35/37, xPA 37/37.

u18 SHAPE-P-SUF (periodic tile p9/16/27/31/32, n=100, L1/L5/L9): parity
14/15 — every cell byte-identical to Apple except P31/L1 (port 60B vs
oracle 61B, the M21-documented L1 take-point style delta). xAP=xPA=15/15.
Port enc 78-556 MB/s vs Apple 33-93 (tiny-input fixed overhead dominates
Apple); port dec 763-1333 vs Apple 1370-1613 on identical streams
(0.55-0.85x, framing overhead, same as §3.3).
u15 SHAPE-P-LONG: AABA100 28B vs oracle 29B, AABA400 32B vs 33B (lane's
1B style deltas reproduced exactly); xAP=xPA=1 both.
u12 SHAPE-P (also new since R2): altAB35 25B parity, P7n100 31B parity
(both M16 pins reproduced); xAP=xPA=1.
u16/u17 M12 L0-zeros sweep (L0):
n=32768..62800 → port 27B single-block, xAP=1 (Apple accepts);
n=62879,62880 → port 27B, xAP=0 (Apple REJECTS; self-dec OK) — reject
window is (62800,62880], ≤80 inputs wide. NOTE: M12 logged "62880 accept
both sides" via CLI; in-process byte-exact decode says reject at
62879+62880. Tension flagged for enc/fuzz lanes to re-probe (CLI rc vs
byte-exactness may differ); window impact minimal either way.
n=62881..65535 → port 53B 2-block, xAP=xPA=1 across the whole window
(M12 closure holds beyond the 62881/62882 unit pins);
n≥65536 → port RAW fallback (n+6), xAP=xPA=1. So M12 closed the roundtrip
only for 62881..65535 (u16 range); ≥65536 still raw (G8/split-schedule
work remains lane-owned). par=0 on all 18 L0 cells (split-schedule
deltas: oracle 53B@≤40K / 79B@50K-64K / 157B@256K).
L0 throughput: port enc 27B-path ~2300-3000 MB/s (beats Apple ~1900);
53B-path ~1300-1500; RAW path ~1400-1460 (Apple ~1950-2000 — slower,
same as §3.6). Port dec of 27B/53B streams ~1300-2000 vs Apple ~34-39K
(~20x bytewise-fill gap, same as §3.2); RAW dec port ≈ Apple (memcpy).

## 5. Cross-checks + noise notes

- Join medians ≈1.0 on BOTH sides for every fam/op except port enc-zeros
  (0.49) = the only systematic absolute move; everything else is per-cell
  noise. Examples of noise swings: text-256K enc A L0 281→880 (R1→R2 went
  1048→281 the other way); text-256K dec A L0 447→2325. Median-of-3-seeds
  cells amplify single-tail swings; the join over all identical cells is
  the robust read.
- A2: 9 identical-stream sets (same count), 0 skewed (R2: 1, R1: 2).
  Different outcome each run with no code change on the decode path that
  matters = inter-window noise, not a level effect. Quiet-rig rerun
  still recommended for a clean gate.
- Apple L9==L5 identical streams: 53/72 groups (3rd identical census).
- Extra-probe L0 throughput rows show two noisy pairs (62881/62882 encA
  638/246, 64500 pair 549/365 both sides) — rig contention during that
  window; verdict cells (bytes/legs) unaffected.

## Files

- `perfmust.c` — R3 bench (R2-verbatim); `perfmust.tsv` — 288 cells;
  `analyze.py`, `analysis.txt` — tables + MUST checks; `run.log`.
- `perfmust_extra.c` — new-shape probe; `perfmust_extra.tsv` — 37 cells;
  `run_extra.log`. `delta.py` — R2↔R3 join (§2/§3.1 evidence).
- `bin/` — frozen DUTs (`liblzmesh.r9.a`, `port_cli.r9`), built benches,
  warning-check objects. `STATUS-R3.md` — flush log.
