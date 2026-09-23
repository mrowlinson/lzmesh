# LAZYPEN — lazy-deferral penalty probing (second attempt, track lazypen2)

Owner: cleanroom-re. Live host codec 0xE05. Scratch: LZMESH-cleanroom/tmp/lazypen2/.
Wall: S5.8 = UNPROVEN hypotheses under test. Tags: MEASURED/SYMBOL/INFERRED+chain/APPLE-DOC.

## F0. Own framing walk verification (MEASURED, this session)

- Tool: enc.c (xcrun clang -O2, -lcompression) + walk.py (S2.8 grammar) + replay.py (S3.9/S3.10).
- dec_scratch=65536, enc_scratch=1388428 for 0xE05 (all runs).
- 12 vectors, ALL walk-exact (sum decoded_size == inlen, 0xFF on final byte, 0 trailing):

| input | inlen | enclen | blocks | notes |
|---|---|---|---|---|
| empty | 0 | 1 | END only | `ff` |
| A x1 | 1 | 7 | 1 RAW | `00 01 00 00 00 41 ff` exact S2.7 |
| AB | 2 | 8 | 1 RAW | S2.7 shape |
| A x21 | 21 | 27 | 1 RAW | stored side of threshold |
| A x22 | 22 | 23 | 1 COMP tok=1/REPEAT | compressed side; threshold 21/22 |
| AB x100 | 200 | 25 | 1 COMP tok=1 | dist=2 exact (sb=0) |
| A x16777216 | 16777216 | 27 | 1 COMP | BYTE-EXACT S3.13 worked example |
| zeros 64k | 65536 | 27 | 1 COMP | same shape as run-27 |
| text 45k | 45000 | 79 | 1 COMP tok=2/RAW | replay ok, len_exact |
| rand 1k | 1000 | 1006 | 1 RAW | incompressible |
| rand 100k | 100000 | 100006 | 1 RAW | incompressible |
| text50k t0 side-obs | — | — | — | fresh mlen=3 dist-sb=2 seen (parser CAN emit short fresh; see OPEN-1) |

- Replay validated: tA16m -> lit=0 mlen=16777215 rep0 (== S3.13). AB200 -> lit=1 mlen=198 d=2.
- Verdict: framing+footer+token-grammar reader TRUSTED for RAW/REPEAT blocks. [MEASURED]

## Design E1 (+1 fresh-vs-fresh threshold; Lc fixed, L1=K swept, Dc x4)

- Layout (N=6000 const -> hash_bits const; p=5000; O1=4973 D1=28; O0=p-Dc):
  S at p = X + Q[0:K] + T + tail; O0 = S[0:Lc]+guard0 (caps Lc source-side); O1 = Q[0:45]+guard1.
  Guards forced: input[p-1] != input[O0-1] (no bwd-ext current); X != input[O1-1] (no bwd-ext +1).
  Order O0<O1<p -> most-recent Q[0:8] hit = O1 (intended +1 source).
- +1 effective length = max(K, Lc-1) (O0+1 shadow gives Lc-1; K>=Lc clean, K=Lc-1 tie, note it).
- Classify by replay: match_start==p & mlen==Lc -> TAKE; match_start==p+1 & mlen==K -> DEFER; else OTHER+dump.
- Lc=12 (and 20 if cheap). K=11..26. Dc in {48,150,500,2500} (sb 2/4/5/8). D1=28 (sb2) fixed.
- Asserts per input: 8-gram X+Q[0:7] unique (only O0,p); Q[0:8] exactly 2x before p+1 (O1,O0+1).

## E1 rows — VOID (cold-desert artifact; see E0). Original DEFER readings NOT lazy.

| Dc | K=11..26 verd | note |
|---|---|---|
| 56,150,500,2500 x seeds C10C/1234/BEEF | DEFER 15/15 even K=11<Lc=12 | current never found (cold); +1 via fixed-offset-40 |

## E0. Single-match takeover, NO +1-fresh (Lc=12 unless noted, P=5000, N=9000) [MEASURED]

- Dc map step4 16..320 (seed7): TAKES={20,40,60,80,100,120,196,272}; all else SKIP.
- Sharp: {19,21,39,41,99,101,195,197,271,273} all SKIP 3/3 seeds. Takes TAKE 3/3.
- Seed sweep x5: Dc=40 TAKE 5/5; Dc=100 TAKE 4/5 (1 SKIP unexplained); {16,24,32,48,56,64,150,500} SKIP 5/5.
- Lc sweep {9,10,12,14,16,20,24,30,40} @Dc=56,500: ALL SKIP. P=4999/5001 @Dc=500: SKIP.
- Dc=40 (O0=4960) TAKES; Dc=39 (O0=4961) SKIPS => DISTANCE-relative, not absolute grid.
- dist-40 confirm without lanes: (sb=2,low3=7)+8-gram-count==2 => d=40 unique. [INFERRED+chain: S3.11 formula + uniqueness assert]
- Tail-run match = REP (dist1=recent init): tok 0xc7=rep0 (ctl), 0xcf=rep1 (E1 after t0 d=40). [MEASURED]
- text50k t0: fresh-3 @d=31 TAKEN (content-corroborated: 'he '@1 vs @32). So hash works in dense text. [MEASURED]

## H-COLD (model; INFERRED, testing): desert(5000 literals, no match) => hash cold; fresh found ONLY at fixed-offset candidates {20,40,60,80,100,120,196,272,...?} + rep slots. Dense/hot => hash works (text50k d=31,45).

### Tests queued: DONE below.

## E0b. Cold offset LIST (P=5000, Lc=12, seed7, step4 + sharp checks) [MEASURED]

TAKES (Dc) to 2000 (41): 20,40,60,80,100,120 | 196,272,348 | 404,440,476,512,548,584,620 | 672,740,808,876 | 1164,1224,1284,1344,1404 | 1432,1460,1488,1516,1544,1572,1600,1628,1656 | 1696,1748,1800,1852,1904.
Regimes (start,step,count): (20,20,6),(120,76,4),(404,36,7),(672,68,4),(1164,60,5),(1404,28,10),(1696,52,5). steps/4={5,19,9,17,15,7,13}=odd 5..19 EXCEPT 11. Sharp width-1 (neighbors SKIP 3/3). Dc=500 SKIP (5/5).
OPEN-COLD-1: closed form? s44 (11*4) segment missing/below? list beyond 2000?

## E0c. PGRID (E0 Dc=40, P swept) [MEASURED]

- P=1990..2010: TAKE 20/21 (2000:SK seed7 only -> luck hole; RETEST).
- P=4800..4913: SKIP 114/114 (HOLE; includes P=4900 6/6 seeds).
- P>=4914: BANDS period 20: SHADOW at P%20==13 (6/6 seeds @4913,4993); TAKE 8-wide P%20 in {14..19,0,1} (6/6); SKIP P%20 in {2..12}. 4934/5019 seed7-SK = luck (TA 5/6 others).
- P=4000 (Dc in LIST): SKIP 6/6 (off-grid).
- Primer (len30,d40) @q: TAKE@4940,2000 (on-grid); MISS@4800,4000,3000 (hole); LATE-take-16@4914 for q=4900 (q off-grid, q+14 on-grid + shadow d40 => SHADOW-16 [INFERRED+chain]).
- TAKE rule (cold): (P in PGRID-bands) AND (Dc in LIST). E1-legacy explained: current (5000,500offlist) miss; +1 (5001,40onlist) hit.

## E0d. HOT (primer len30 d40 @q=P-G, probe Lc12 Dc500 @P=5000) [MEASURED]

- G=60: PRIMER-TAKE@4940 + PROBE-TAKE@5000 (hash works hot!). G~86 (late@4914): PROBE-TAKE.
- G=1000,2000,3000gap: PROBE-SKIP (cold again). G=100/200: primer missed (off-grid/hole) => cold => SKIP.
- Model v2 [INFERRED]: dense/hot near start (~2000?) or ~100B after a match (hash+offsets+reps every pos); give-up => blind (~2900B hole?); then periodic bands (8-on/12-off, period 20; offsets+reps only, NO hash). A hit re-hots. OPEN-COLD-2: G1 edge, hole edges, hot-window size, re-entry phase rule.

## E1-HOT design (TRUE lazy; primer@P-60 on-grid + E1-probe; ANY Dc via hash)

- Primer W len30 d40 @q=4940 (P-60, on-grid, verified take) => HOT at P=5000. Probe: E1 (Lc,Dc,K,D1). Assert rep-safety (recent={40..} vs probe grams differ) + 8-gram uniqueness + primer-taken in replay.
- Q1: Lc=12,D1=40?,Dc in {100,500,2500},K=11..26. NOTE D1 free now (hot!). Pick D1=200 (non-list, hash-only!) to ALSO prove hash (if +1@200 takes, hash confirmed hot).
- Q2: +2 fresh (L2=J sweep, +1 fixed weak). Q3: rep-vs-fresh at +1 (primer sets recent[0]=40=rep; +1 rep40 vs fresh).

## E1-HOT results (primer@4940 + probe@5000; RAW tokens; replay-verified) [MEASURED]

- Chain order = MOST-RECENT: O1-old(D1=150,older than O0+1) => TAKE-all-K(to +22!); O1-new(D1=140,newer) => DEFER-all-K(incl K=11<Lc). d=140 forced via (sb4,low3=3)+8gram-count (s=2 unique). [MEASURED+INFERRED-chain]
- K=11 = shadow-tie-confounded (O1-11 vs shadow-11): non-monotonic D1-hunts THERE (250-T,350-D both seed-stable 5/5!) are TIE-BREAKS, not thresholds. K>=12 clean.
- (Dc=500,D1=200): STABLE-FOUND (DEFER 8/8 seeds, K=11,12,13). (sb4,low3=7)=>d=200 forced (s=9). K=11<Lc=12 WINS (shorter-by-1!).
- Lc-sweep K=20 (500,200): DEFER Lc=10..20 (ties win!). Margin-scaling (+2): (22,24),(26,28),(30,32) ALL DEFER (both seeds).
- Gated D1 (150/250/450 @Dc=500): TAKE to K=60 (+48 margin!) => +1-missed, not value.
- Dc=2000 (D1<=800): TAKE-all (K=12,13). Dc=300/800 (D1=150/250/450): probe SKIPPED (current-missed; fixed-tailS confirms t1=run).
- Dc=502 (content-controlled 2/2 + orig): p/p+1 MISSED, p+2 FOUND (10@502, s=31 forced) => per-gram finder luck/geometry, not pure position.
- mod-150 (D1%150): DEAD at Dc=2000. mod-7 ((O1-O0)%7): DEAD (350/480 seed-flip M2). D1-gate closed form OPEN.
- tailS-bug (cc-builders reseeded RNG => 64x0x60 run): explained rep63@5015 decoy; p/p+1 decisions UNAFFECTED (T-caps first). FIXED (cc5+).

## Q1 ANSWER (INFERRED+chain; strength: strong-in-geometry, gated-exec): NO positive +1 length threshold exists where both-found: flip K* <= Lc-1 (K=11<Lc=12 DEFERS; ties DEFER; +2-margin DEFERS to Lc=30). "Cost in length units" <= 0. Distance dependence is FINDER-GATING (+1 found-or-not per (Dc,D1): D1=200-found@Dc=500/300/800-stable; 150/250/450-gated@Dc=500; all-gated@Dc=2000), NOT a length-cost gradient. S5.8's "+4/+8 penalties, 4x weighting, +5 cost" as LENGTH margins: REFUTED in this geometry (no positive margin observed; shorter-wins). S5.8 steps 5-6 ORDER (rep-then-hash at +1): UNTESTED (fresh-only here). OPEN-Q1: gate closed form; Dc in {300,800} found-D1 map (D1=200 works; others?).

## E2-HOT (+2 fresh J@D2=200; +1 weak; current 12@500) [MEASURED]

- J=11..34: DEFER2 69/72 (3 PRIMER-FAIL luck). J=11<Lc WINS. d=200 forced ((sb4,low3=7),s=9; shadow sb5 excluded).
- D2=250/450 (gated): TAKE 4/4. +2 finder-gated same-as-+1.

## Q2 ANSWER: NO extra +2 margin: J*<=11==K* (both at/below Lc-1 when found). S5.8 step-7 "+8 larger penalty" as length: REFUTED.

## E3-HOT (rep-vs-fresh at +1; primer-LW40 sets recent[0]=40; +1=REP-J@40+shadow-11; current 12@500) [MEASURED]

- Primer-LW60-overlap bug (ml=40 not 60; readings still valid); rebuilt LW=40 clean.
- J=2..18: DEFER-REP ALL (J=2: rep0 len-2 minimum confirmed in replay). J=1 (rep-absent): TAKE fresh-12 BOTH seeds.
- REP threshold J*=2 (minimum legal length; any-rep-wins).

## Q3 ANSWER: YES different: REP-J*<=2 (shorter-by-10 wins) vs FRESH-K*<=11 (shorter-by-1 wins). REP strictly stronger. S5.8 step-5-before-6 (rep-first) CONSISTENT (rep wins ties/shorter).

## FINAL Q1/Q2/Q3 (INFERRED+chain; strength: strong in hot-primer geometry, 2-8 seeds/pt, RAW-token replay)

1. +1 threshold: NO positive flip; K*<=Lc-1 (K=11<Lc=12 DEFERS; ties DEFER; +2-margin DEFERS to Lc=30). Cost in length units <=0. Distance dependence: FINDER-GATING (found-or-not per (Dc,D1)), NOT length-cost gradient. 3+ distances: Dc=500/D1=200 found-stable; D1=150/250/450 gated@Dc=500; Dc=2000 all-gated(D1<=800); Dc=300/800 current-missed(D1=150/250/450), D1=200 found.
2. +2 threshold: J*<=11, margin-vs-+1 = 0 (no larger penalty).
3. Rep-vs-fresh at +1: J*-rep=2 vs K*-fresh<=11 (rep wins shorter-by-10; fresh wins shorter-by-1).

## S5.8 UNPROVEN-clause verdicts

- "7 bwd-ext, 39 take-immediately": UNTESTED (guards killed bwd-ext by design; Lc<=30<39). OPEN.
- "cost from distance bit-length, +5, 4x weighting": REFUTED-AS-LENGTH-MARGIN (no positive margin; shorter-wins both +1/+2). Distance acts via FINDER (found/missed), form OPEN.
- "+4/+8 penalties (+1/+2)": REFUTED-AS-LENGTH (J*=K*<=Lc-1; no +1/+2 asymmetry).
- "rep-slot-0 at +1 (step5), hashed +1 (step6), rep +2 (step7)": step5-vs-6 ORDER untested (fresh-only Q1/Q2; rep-only Q3). Step7-as-REP-ONLY: REFUTED (FRESH +2 defers! Q2 used fresh-J@200, won).
- "L9 full-search vs fast-probe at +1": UNTESTED (0xE05 only). OPEN.

## OPEN / UNRESOLVED

- OPEN-1: fresh-3 emissions (text50k-t0 d=31; ctl-filler @582): mechanism? (finder short-path vs bwd-ext residue?)
- OPEN-COLD-1: cold offset LIST closed form (41 offsets; steps/4=odd 5..19 ex 11); beyond 2000?
- OPEN-COLD-2: dense/hot extent (~2010?), hole edges, hot-window size (60-86 hot; 1000+ cold), re-entry phase.
- OPEN-Q1a: hot-hash finder gate form (D1=200-found vs 150/250/450-gated@Dc=500; per-gram luck (Dc=502-split); O0-insert-grid?).
- OPEN-Q1b: +1 flip ABOVE floor unreachable (shadow-floor Lc-1; K<Lc-1 confounded). True K* (<=Lc-1) exact value unknown (≤11 for Lc=12; ≤19 untested@Lc=20-K=19? (Lc-sweep-K=20-fixed only)).
- OPEN-Q2: +2-rep (S5.8-step-7-literal) untested (only fresh-+2 done).
- Seed-7 luck holes (4934/5019/2000-skips; K=31-filler-match; K=13-primer-fail): filler-accident rate ~1-2%.
- K=11-tie-break (O1-vs-shadow): seed-STABLE per-D1 (250-Tx5, 350-Dx5) but form unknown (tie-break rule OPEN).
