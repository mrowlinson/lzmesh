# ANSWER-p20ratio-1 (oracle boundary-n + splice tags; bytes-only, no timing)

Q: oracle e09 smallest-n leaving single-block per class; splice per-block tags.
BEDS: local oracle_probe (public-API plumbing, dlopen system libcompression) +
port_cli @ lanes/lane-4 4953268d; framing walked per own dec (0x00 R / 0x01 C /
0xFF END-exact). All rows roundtrip-verified (port) / walk-OK (oracle).
Beds: tmp/p20m1/{census.py,oracle_census.py,census.tsv} on lanes/p20-memo1.

## Q1a: boundary-n, oracle e09 (VERDICT: exact-cut confirmed)

| class (256k) | oracle first multi-n | oracle tags@cut | port same-n | ident |
| text prefix | 17507 (CR, 5927 B) | CR | CR 5927 B | BYTE-IDENT |
| zeros | single to 262144 (27 B 1C) | — | same | IDENT |
| rand r12345 | single to 262144 (262150 B 1R) | — | same | IDENT |
| period64 | single to 262144 (97 B 1C) | — | same | IDENT |

4-class full-256k shapes also byte-ident port==oracle (text 79169/5C,
zeros 27/1C, rand 262150/1R, period64 97/1C; e05 text 79704/5C both).
G2-prefix arm re-verified: 4k/16k/64k/128k/196k/200704/256k all IDENT
(1586/5571/20679/40205/59492-60872/60872/79169). Memo G2 "196k 59667" row
matches NEITHER side at any n 195000-202000 (step-500 scan, 0 hits):
transcription slip, NON-BLOCKING (7/7 re-measured points IDENT).

## Q1b: splice 64k-rand window in text, oracle e09 (VERDICT: per-block, position-dependent)

| window | oracle | port | ident |
| [0,65536) | RRCCC 127729 B | RRCCCC 174465 B | DIVERGE (+46736 port, extra block) |
| [98304,163840) | CCCCC 126719 B (NO raw block) | CCCRCC 126113 B | DIVERGE (oracle swallows window) |
| [196608,262144) | CCCCR 125694 B | CCCCR 125197 B | tags same, +497 oracle |

Per-block ds (decoded-span coverage):
- splice-0: both R[0,16385) R[16385,49153), then oracle 3C
  (70534/83974/58483) vs port 4C (62448/62448/62448/25647 rigid).
- splice-98304: both C[0,17505) C[17505,59470), then port cuts AT window
  edges R[98303,163864) while oracle compresses through C[59470,131788)
  C[131788,204800). Oracle +606 B here (C-through-rand < port R).
- splice-196608: both C to 143989, then port R[196608,262144) exact vs
  oracle C-extends-into-window R[220678,262144). Oracle +497 B.

Early cuts content-independent (identical prefixes both sides); R/C
routing + tail cuts differ on mixed content only. Off-corpus inputs:
FULL 0-NEW gate NOT violated. Branch-A read: port R-routing is MORE
aggressive than oracle's (R where oracle emits C) — any missing-early-out
is timing-only (port PAYS to reach same-or-more R decisions), never a
missing decision. No "port fails to store" case exists in 30+ probes.

## Bonus: ramp flip 94|95 BOTH sides (A1a pre-answered)

rand-fraction ramp (pos i rand iff (i*pct)%100<pct): port flips
multi->1R at 94|95 (261969 RCCCCR -> 262150 R); oracle flips at SAME
94|95 (261973 RCCCCC -> 262150 R). Only micro-divs: pct50 +8 B port,
pct94 tail R-vs-C +/-4 B. Period-p outputs IDENT all probed
(p8/64/256/1024/4096 = 36/97/289/289/289, 1C, saturates p>=256).

## NEEDS (owed back by p20ratio)

- B-CONTENTRATIO raw medians + quantum check (Branch A/B verdict).
- Timing halves (load-900 box, memo cannot time): E1 port n=0 floor,
  period-p slope, cold/warm premium. Beds staged in HINT-P20-RATIO-SHAPE.
