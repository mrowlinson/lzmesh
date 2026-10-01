# ANSWER-p20ratio-3 (p-cliff = SHAPE-vs-general switch at 64|65, NOT d>=128; text >=128 frac 93.8%/94.6%, suspect DEAD)

Q: (a) is 128 a structural threshold class? (b) text-256k e09 match-distance census, fraction >=128?
VERDICT: (a) NO — true edge p=64|65 (u12/u18 SHAPE vs general u37); power-of-2 sweep aliased it onto 128.
No port gate fires at d=128. (b) fraction LARGE (93.78% count / 94.59% match-bytes) but the
suspected d-slow-path DOESN'T EXIST — text always general-path (non-periodic). Text cell stays S1+(c)-FALSE.

Beds (own code, load-robust counts, no timing): O-COUNT (encoder op counters), D-CENSUS (decoder
match dump), B-SIZE (fo linearity). Probe byte-ident port_cli 4/4 enc+dec. Beds:
tmp/p20m1/{mkinstr.py,q3bed.py,ocount.tsv} on lanes/p20-memo1.

## O-COUNT: path edge at exactly 64|65

p | parse | tab | best | ext_calls/ext_B | per-scan B | out
8/16/32/63/64 | 0 | 0 | 0 | 0 | 524k/28 | 36/49/65/96/97
65/66/72/80/96/112/128/192/256 | 1 | 8421376 | p | 1x~262k | 203 | 98/99/105/113/129/145/161/225/289
text-256k | 1 | 8421376 | 32620 | 64703/66938 | 215 | 79169 (rep=91157 slot=64434 h1/h2/h3=48807/11869/2907)

- p<=64: SHAPE path (u12 p2..8 / u18 p9..64, "scratch-free"): ZERO finder ops, ZERO table-init.
- p>=65: general u37_parse x1: tab 8421376 = 8388608+16384+16384 (big 2^21 + small + f3arr)
  + calloc 5n = 1310720 (i5v/i5m/i5ts/ysp, L9) = 9.73MB zeroing/encode vs 0.
- Period scans NOT the cliff: miss arms scan 168-280B (fail at byte 1); SHAPE-hit scans 524kB
  (2 full passes gate+emit — part of the 183us SHAPE floor).
- Cost read (INFERENCE, M1 memset rates; memo box can't time): +409us delta ~= 9.73MB
  zeroing + p queries + 1x262kB extend. Oracle flat 142-146us ==> no SHAPE/general cost split.

## D-CENSUS: text-256k e09 (79169B, both sides IDENT)

32083 taken matches (244 rep), match-bytes 256219/262144.
ge128: 30089/32083 = 0.9378 count; 242351/256219 = 0.9459 bytes. dist min/med/p90/max = 3/6710/52834/258430.
sb-hist(count): 0:80 1:141 2:301 3:562 4:928 5:1488 6:1840 7:2089 8:2435 9:3316 10:4173
11:4697 12:4432 13:3230 14:1741 15:630. Periods: p64 = 1 tok d64 sb3; p128 = 1 tok d128 sb4.

## B-SIZE: no byte-threshold at 128; p>=256 degeneracy

fo = p+22 EXACT p16..256 (p8: u12 no-suffix form fo=25). 97->161 = +64B first-period literals,
byte-linear. p256/p512/p1024/p4096 inputs are THE SAME BYTES (range(p) tile wraps mod 256:
verified inputs p256==p512, outputs 289B ident) — "flat to 4096" = 1 distinct input, REQUIRED flat.

## (a) threshold-class analysis

- 64|65 = sb3|sb4 FORMAT boundary (d=(8<<sb)+low3+8*suf-7: sb3 tops at 64) MIRRORED by u18
  PMAX=64 (suffix<=3b, lane0 1B). The port's SHAPE classifier IS the structural class edge.
- 128 = sb4-top. Byte-linear, no timing gate: take-gate LOSSD caps are 4096/65536/1M
  (len3/4/5); W9 chain-walk OFF by default (w9steps=0 all beds); win256 fires at 256 not 128.
- T3 p8/16=164 vs p32/64=183us: single-call coarse-quantum (LANE sec2 NOTE), NO-CLAIM on u12|u18
  micro-step — batched method in NEEDS below re-tests.

## NEEDS (owed back by p20ratio)

- Period-p timing p in {63,64,65,66,72,80}, same-box in-process, BATCHED method (T3 single-call
  quantum-coarse). PREDICT: cliff 64|65, flat 65->256 (all parse=1/tab=8.42MB; only best=p scales).
