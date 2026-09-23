# LAZY.md — lazy-parser boundary probing (0xE05, live host)

## Framing walk verification (own)
- t0check (A*100): COMP decoded=100 boff=12 foff=12 blen=22 byteregion=3 bitstream=0 flags=0x0049 modes=REPEAT,REPEAT,REPEAT,RAW tok=1 len=1 lit=1 dist=0 bytecursor OK sum=100 trailing=0 roundtrip ok=1 [MEASURED]
- walk.py bytecursor OK on all rows below unless noted; sum_decoded==input_len; trailing==0.

## 0. No-match / rep fast-path sanity
| id | input | enc | tokens | finding |
|----|-------|-----|--------|---------|
| n0 | 100B random seed1 | RAW 100+5+1=106 | — | no-match → raw fallback, overhead +6 [MEASURED] |
| t0 | A*100 | COMP 22B tok=1(07) len=1(5a) lit=1 dist=0 | tok0 lit0 REP0 mlen99 | rep0 run taken, 1+99=100 [MEASURED] |
| n1 | AB*50 | COMP 24B lit2 tok1(7f) len1(41) dist1(01) | lit1 newDist d2 mlen98 | fresh d2 sb0 bitstream0, 1+1+98=100 [MEASURED] |
| b1 | 10+50+5+50=115, D55 L50 k0 | COMP 93B lit65 tok1(ff) len2(3d11) dist1(16) | lit64 new mlen50 | baseline fresh, 1+64+50=115 [MEASURED] |

## 1. Backward extension k-sweep (direct-find allowed; prefix15 M50 gap15 M50, Q15 P80 D65, L50)
| k | lit | len bytes | lit_run | mlen | enc |
|---|---|-----------|----------|------|-----|
| 0 | 80 | 4c 11 | 79 | 50 | 109 |
| 1 | 79 | 4b 12 | 78 | 51 | 108 |
| 2 | 78 | 4a 13 | 77 | 52 | 107 |
| 3 | 77 | 49 14 | 76 | 53 | 106 |
| 4 | 76 | 48 15 | 75 | 54 | 105 |
| 5 | 75 | 47 16 | 74 | 55 | 104 |
| 6 | 74 | 46 17 | 73 | 56 | 103 |
| 7 | 73 | 45 18 | 72 | 57 | 102 |
| 8 | 72 | 44 19 | 71 | 58 | 101 |
| 9 | 71 | 43 1a | 70 | 59 | 100 |
| 10 | 70 | 42 1b | 69 | 60 | 99 |
- All tok=ff dist=18 bitstream=5. lit_run=79-k, mlen=50+k. Full-k exploited, NO cap at 7 in this path [MEASURED].
- Consistent with direct find at P-k (hash hits); does NOT isolate S5.8-step2 extension (needs hash-miss). OPEN: collision-forced extension + immediate-take still needed.

## 2. Long-match take (38/39/40/41 threshold) — BLOCKED, OPEN
- No baseline deferral for long p found; overlap Lp-1 forces long early match (taken before p) whenever p long (38+) vs p+1 longer. Design infeasible with adjacent layout. No data. OPEN.
- Requires non-overlapping p/p+1 (impossible adjacent) or rep-based trick avoiding source-share long. Not attempted.

## 3. Lazy deferral p vs p+1/p+2
| id | p | p+1 | p+2 | tokens | defer? |
|----|---|---|-----|--------|--------|
| lazyA_s0..2 | 100 L9 D20 fresh | 101 L30 D70 fresh (single-probe miss→8 via D50) | — | 3t: 81L8/100L9/109L22 | NO (greedy) [MEASURED] |
| lazyB_s0,1,5 | 100 L8 D20 fresh | 101 L30 D70 fresh (single-probe should hit) | — | 3t: 81L7/100L8/108L23 | NO (greedy, L5+L9 same) [MEASURED] |
| lazyE_s0,1 | 100 L3 D20 fresh | 101 L30 D70 fresh | — | 1t: lit100 newD70 m30 | YES (defer) [MEASURED] |
| lazyD_s0,1 | 100 L3 D20 fresh | 101 L30 D50 rep0 | — | 2t: 81L7 + lit13 rep0 m30 | YES (defer to rep0) [MEASURED] |
| lazyF_s0,1 | 100 L3 D20 fresh | 101 L2 weak | 102 L30 D50 rep0 | 2t: 81L7 + lit14 rep0 m30 | YES (+2 defer) [MEASURED] |
| lazyC_s0,1 | 100 L4 D20 rep1 | 101 L30 D50 rep0 | — | 4t: 51L3/81L7/100L4rep1/104L27rep1 | NO — rep fast-path immediate [MEASURED] |
- Deferral exists for 3 vs 30 (fresh→fresh, fresh→rep0, fresh→+2rep0). NOT for 8/9 vs 30 hashed. Threshold between; exact formula OPEN.
- +2 rep0 considered (step7) confirmed (lazyF). +2 hashed? Not tested. OPEN.
- Level9 (full search) same as L5 on lazyB (no defer). Single-vs-full not the cause there.

## 4. Min fresh length taken (look-ahead vs length)
- Fresh 3,4,5,6,7,8 taken when 9B look-ahead available (minmid L4/L5/L6/L7 tok0 m4/m5/m6/m7; lazyA 8; lazyB 7; lazyC 3; lazyD/E 3) [MEASURED].
- Isolated 6/7/8 near end (remaining <9) NOT taken → lits + dummy L2 rep0 terminator (min2_L6/7/8) [MEASURED].
- S3.9.c "never fresh <9" REFUTED as length floor; 9 is remaining-input look-ahead gate [INFERRED: 8-vs-9 remaining contrast + 7/8 taken mid-input].
- Dummy terminator: last token lit fills decoded_size exactly, L2 match clamped to 0 output (min2: 1+64+50+26=141==decoded, m2 dummy) [MEASURED+INFERRED chain: counts + roundtrip ok + S4.4.b clamp].

## 5. Rep fast-path immediate (S5.8 step1)
- lazyC: rep1 L4 at 100 taken despite p+1 rep0 L30 (101). No lazy for rep. [MEASURED]
- t0: rep0 run L99 taken. n1: fresh taken. Consistent.
- Fresh immediate (ext/long skipping lazy)? Not isolated. OPEN.
