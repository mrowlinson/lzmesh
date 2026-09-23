# Q4-ANSWERS — QUERYPROBE-Q4 Huffman-frontier oracle answers (ORACLE-ONLY)

Owner: cleanroom-re (this session). Wall: oracle-harness probes ONLY
(oq.py: own ctypes dlopen of /usr/lib/libcompression.dylib). NO
port-source reads, NO port binaries, NO lane .c, NO base search, NO
evidence dirs. Reads: SPECFINAL-v2 (S3.7/S3.8/S4.1-Q18/S5.5/S5.6),
AMENDLOG, P1-ANSWERS, Q3-ANSWERS, GAPLOG-u31, COMPVERIFY-R17,
REFRESH15-NOTES. HUF-CENSUS-R1.md ABSENT (ENOENT; own attack order:
lit-edge first). Writes: q4/ only. No commits.

Oracle decodes this batch: 508 (Q4a 235 + Q4b 170 + Q4c 78 + Q4d 17 +
Q4e 8; encodes uncounted per Q3 precedent). UB/nondet: NONE (0
crashes, 0 timeouts, deterministic; all oracle self-emissions RT-OK).

## Q4a — minimal ACCEPTED Huffman-bearing shapes — ANSWERED

e00 L0 (litc==n), uniform-cycle texture (tex1 spot-identical class):
RAW->HUF onset is a SHARP 1-step per u (R-081 lit edge BISECTED):

| u | last RAW n | first HUF n | first-HUF bytes (bo/fo/len) |
|---|---|---|---|
| 1 | 21 (27B) | 22 REPEAT (23B fixed, m1=1) | 12/12/23 |
| 2 | 41 (47B) | 42 (m1=2, litc=42) | 11/32/43 MINIMAL HUF |
| 3 | 49 | 50 | 11/40/51 |
| 4 | 49 | 50 | 11/40/51 |
| 5 | 57 | 58 | 11/48/59 |
| 6 | 57 | 58 | 11/48/59 |
| 7 | 58 | 59 | 11/49/60 |
| 8 | 65 | 66 | 11/56/67 |
| 10 | 72 | 73 | 11/63/74 |
| 11 | 73 | 74 | 11/64/75 |
| 14 | 81 | 82 | 11/72/83 |
| 26 | 106 | 107 | 11/97/108 |

- Single-symbol lit-HUF: emission side — all-eq NEVER HUF (n=8..51:
  RAW<=21, REPEAT>=22); u31 Cand-A confirmed dead by measurement.
  Decode side — S3.8 degenerate rule is spec-PROVEN (no probe owed).
- k=11 minimal: NO lit-HUF at k~11 small-n anywhere; smallest
  winning lit-HUF is u=2/litc=42 (43B). u31 Cand-B k=11 REFUTED as
  minimal (true minima are (u=2,n=42) e00 / (litc=14) e05 below).
- Every emission ACCEPT + RT-OK (235/235).

## Q4b — winning-vs-veto boundary — ANSWERED (oracle side)

e05 core29(k distinct)+trail-R: oracle RAW->COMP(non-HUF) flips sharp
at R=k+1 (n=30+k): k11 R11->R12 (40B RAW/42B COMP litc=12 m=0001
bo=26 fo=31); k12 R12->R13 (litc=13); k13 R13->R14 (litc=14); k14
R14->R15 (litc=15). C1-k11-R0 n=29 -> RAW35: oracle AGREES RAW in
the u28-veto neighborhood. k=3 core29: ALL COMP non-HUF (litc<=10).
Small-core B1 (n<=26, k=3/11..14): 65/65 RAW — veto-consistent.
- D2 (u8 n60 + trail R): R5/litc13 m1=0 (bo==fo) -> R6/litc14 m1=2
  HUF (bo=15 fo=36, 47B) SHARP. Lit-HUF onset at litc=14 in this
  family (mirrors S5.5 tok (13,14] numerically; litc-gating is
  texture-dependent: C4-lead reaches litc=18 with m1=0).
- C3 low-u periodic + trail (u2/u4, n60/100): ALL COMP NON-HUF
  (match parse eats; litc<=12) — low-u never reaches HUF under L5.
- C4/D3 lead12+body30+R: COMP non-HUF; litc grows 12..18 (R3..9)
  then match-absorbs back to litc=10 fixed-37B (R12..20). No HUF
  thru R20. k14-R20 flips len mode (m=0001->0011).
- B3 run22+R: R0 REPEAT-COMP (litc=1); R1..R9 ALL RAW (R17 both-RAW
  confirmed oracle-side). B4-gap+R1/R2: RAW. B2/B4-lead+R1/R2:
  oracle COMP m=0001 non-HUF (bo==fo) — winning-COMP, never HUF.

## Q4c — HUF x trailing-R interaction — ANSWERED

Emission: trailing-R length drives lit-substream mode via litc
(D2 R5->R6 flips m1 0->2; D3 long-R match-absorbs, litc falls).
Decode maps (XOR01 full-range + footer sweeps):
- H1 minimal-HUF (litc=42, dc=0): payload [11,27) 16/16 REFUSE;
  index [27,31) 4 ACCEPT-DIFF + ib-byte ACCEPT-SAME (low3-ignored);
  footer [32,42) 11/11 REFUSE; litc sweep 14/14 REFUSE incl 41/43
  (EXACT-gate, off-by-one refuses); tc 0/2 REFUSE.
- H2 HUF+match (litc=14, dc=1, R6-trailing): [15,35) 20/20 REFUSE
  (ZERO tolerant bytes vs H1's 5); ib-byte ACCEPT-SAME; footer
  10/10 REFUSE.
Rule: HUF+trailing/match context (dc=1) is STRICTER than pure-HUF
(index DIFF-window closes); HUF payload itself is bit-strict in
both. (Confound noted: H1 dc=0 vs H2 dc=1 differ beyond trailing.)

## Q4d — N-rule edge (p12) — ANSWERED (17 decodes, cap 20)

Minted Q3-p12 class (02-led, m1=2, dc=0, bo=11 fo=88; all 7 heads
native low2=10). L1/L2/L3: pin-10 CONFIRMED (00/01/11 REFUSE).
L4: 00 ref / 01 ACCEPT-DIFF / 11 ref — Q3 "L1-4 pin-10" REFUTED
for L4 (accepts {10,01}). L5: {01,10} CONFIRMED (00/11 ref).
Still OPEN: full L0-key, p12 L4-vs-context basis, abc-pin, 59B/75B
multi-context, u32 outpos-shift.

## Q4e — seq/text probe — ANSWERED

text240: e00 lit-HUF (m=2110, litc=240, 190B); e01 HUF lit+tok
(m=2101, litc=86, 103B); e05/e09 IDENTICAL class+len (m=2000,
litc=69, 112B; L5==L9). seq256 ascending: RAW all 4 levels (262B).

## VERDICT

ANSWERED: Q4a (sharp onset table + minimal HUF u2/litc42/43B +
single-symbol emission-dead + k=11-refuted), Q4b (R=k+1 RAW->COMP
flips + litc14 HUF flip + texture-dependence + run22/gap/lead
classes), Q4c (trailing drives m1 via litc; H2 stricter than H1;
litc EXACT-gate), Q4d (L1-3 pin, L4 {10,01}, L5 {01,10}), Q4e
(text HUF classes, L5==L9; seq RAW x4). Still-OPEN: higher-u onset
formula (u>26), C2-vs-C4 HUF texture mechanism (S5.5 bits>=8n
per-substream accounting), Q4d L4-context basis, Q3 carryovers.
508 oracle decodes, 0 crash/nondet. Files: probe_q4*.py + res_q4*
+ FLUSH1-5 in q4/.
