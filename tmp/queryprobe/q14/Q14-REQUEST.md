# Q14-REQUEST — TC-EDGE-BISECT + ROLLBACK-2ND + ERRATA-CONFIRM

Wall: sibling ONLY. Reads: Q11-ANSWERS.md + GAPLOG-pack6e + SPECFINAL-v2
S5.5/S5.6 + oq.py rig. FORBIDDEN: LZMESH/, evidence, all other
lanes/rounds/pins. No commits. No S5.13 read (wall) — determinism
checked empirically (m16 dup of m1).
Rig: oq.py dlopen Apple libcompression, alg 0xE01 all, rt=verdict roundtrip.
Budget: wave1 26 + adaptive ≤8 = ≤34 / 40 cap.

## Generators (self-contained, random.Random(seed), symbols 1..u)

- SHUF(n,u,seed): multiset round-robin 1..u (n syms), shuffle.
- STRIDE(step,n,u,seed): sorted multiset S; out[i]=S[(i*step)%n].
- STAIR(k,seed): blocks Bi len 8+2i (i=1..k), bytes randrange(1,45);
  out=concat(Bi+Bi). Targets tc≈k, multi-distinct lens.
- PERIOD(T,n,u,seed): key T syms randrange(1,u+1); out[i]=key[i%T].
  Targets litc≈T (first period lits, rest matches).
- DEAL(p,n,u,seed): sorted multiset S; out[i]=S[(i*p)%n].
- MUT(data,seed,nm): nm single-byte random mutations.

## Leg (m) — tc-ladder 9..35 (16 encodes, incl m16 det-check)

S5.5: tok-RAW @10-13, HUF @14 → flip (13,14]. Predict: tc≤13
multi-distinct → m2=0; tc≥14 multi-distinct → m2=2; single-valued → m2=1.

| vec | spec | pred tc | pred m2 |
|-----|------|---------|---------|
| m1 | SHUF(512,4,7) | 9..20 | 0/2 per edge |
| m2 | SHUF(512,6,7) | 6..14 | 0/2 per edge |
| m3 | SHUF(512,8,99) | 5..10 | 0 (cf k1 tc8) |
| m4 | SHUF(512,10,7) | 3..9 | 0 |
| m5 | SHUF(512,12,7) | 3..9 | 0 |
| m6 | SHUF(512,20,7) | 1..5 | 1-or-0 |
| m7 | SHUF(512,24,7) | 1..5 | 1-or-0 |
| m8 | SHUF(512,32,7) | 1..5 | 1-or-0 |
| m9 | STRIDE(37,510,44,7) | 30..40 | 2 (cf h4 tc36) |
| m10 | STRIDE(7,510,44,7) | 10..40 | per edge |
| m11 | STRIDE(131,510,44,7) | 10..40 | per edge |
| m12 | STAIR(10,7) | ≈10 | 0 |
| m13 | STAIR(16,7) | ≈16 | 2 |
| m14 | STAIR(20,7) | ≈20 | 2 |
| m15 | STAIR(24,7) | ≈24 | 2 |
| m16 | dup m1 bytes | ==m1 | ==m1 (det) |

Key pair: m12 (RAW) vs m13 (HUF) straddles (13,14]. Adaptive wave-2
(≤8): STAIR k=12,13,14,15 + SHUF u-fill to pin exact edge point.

## Leg (n) — 2nd-rollback-shape hunt (8 encodes)

h6: litc=51 multi-distinct, m1=0 TAKEN, threshold 8*51=408b.
Pred rule: taken iff est_C ≥ 8*litc_est; est_C = litc*H(key)+120b
(table ~15B); litc_est=T. Runner logs pred pre-encode, compares post.

| vec | spec | pred litc | pred flag |
|-----|------|-----------|-----------|
| n1 | PERIOD(51,510,44,1) | ≈51 | TAKEN m1=0 |
| n2 | PERIOD(51,510,16,1) | ≈51 | KEPT m1=2 (cheap table) |
| n3 | PERIOD(51,510,64,1) | ≈51 | TAKEN m1=0 |
| n4 | PERIOD(51,510,44,2) | ≈51 | TAKEN m1=0 (repl) |
| n5 | PERIOD(40,520,44,1) | ≈40 | TAKEN m1=0 |
| n6 | PERIOD(64,512,44,1) | ≈64 | TAKEN?/KEPT (margin call post) |
| n7 | DEAL(10,510,44,7) | ≈51 | TAKEN m1=0 (h6-class) |
| n8 | MUT(n1-bytes,5,4) | 51..60 | TAKEN m1=0 |

Want: ≥1 second TAKEN sample (g5) + ≥1 KEPT near-miss (margin bracket).

## Leg (o) — errata-confirm (2 encodes + 0-enc analysis)

(o-a) Recount (0 enc): parse all 18 Q11 Appendix-A FULL hex footers,
count m1==2. Predict 16 (erratum Q11-COUNT1 confirmed, headline 17 wrong).
(o-b) Carve (0 enc): h1 + h6 FULL: printed BODY == FULL[9:-12] (drops
last byte), true body FULL[9:-11] len == out-20. Predict dropped bytes
h1=32 h6=08 (erratum Q11-BODY1 confirmed).
(o-c) Fresh (2 enc): o1=SHUF(512,8,7) (k1-class), o2=SHUF(510,44,7)
(h1-class). Verify body len == out-20, FULL[9:-11] carve, tail
(modes+4counts+END) parses, fo+10+1==out. Also det cross-check vs
m-wave duplicates where bytes coincide.

## Verdicts owed

Edge point? (largest tc@m2=0 vs smallest tc@m2=2). 2nd TAKEN sample?
Errata confirmed? Budget used. Raw hex for all new encodes.
