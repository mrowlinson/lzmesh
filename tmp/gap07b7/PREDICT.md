# GAP-07-B7 PREDICTIONS DECK — fallback-exactness battery
Style: terse fragments. Depth max. Checkpoint often.
Committed BEFORE any probe runs. Timestamp gates validity.
Commit-UTC: 2026-09-17T04:04:38Z (file mtime governs; run.log must be later)
Spec basis: ONLY LZMESH docs/02 Part A lines 1-1001 (S1-S5), docs/03, KICKOFF, docs/10 §10.2, GAPTABLE B7 scope.
Wall: no other reads. Tools: own dlopen harness + own block parser.

## Basis clauses (from allowed read)
- S2.1: stream=block* FF. Tags 00/01/FF only.
- S2.2: raw len=5+ds. Single raw+FF = n+6 worst-case.
- S2.3: comp hdr 9B: tag01 + u32ds + u16boff + u16foff. Block len=foff+10.
- S2.4 C6: foff<ds (comp strictly smaller than output). C7: foff+10<remaining (strict).
- S2.5: footer 10B: flags + tok/len/lit/dist counts. Modes 0RAW 1REPEAT 2HUFFMAN.
- S3.2: RAW/REPEAT from byte region cursor order 0,1,2,3. HUFFMAN from lanes.
- S3.9: token bits lit_short/new_dist/rep/len_short. Format min match 2 (S3.9.b).
- S3.9.c: encoder min useful 9 (parser prop, hash8+lookahead). Step at L=9 (-3B).
- S3.10: length escape: short!=esc→short; else extra=*c++; FF→u32le; return esc+extra.
- S3.10.b: value>=255 writes 5B (FF + u32le). Value==255 → FF FF000000.
- S3.12: recents init {1,1,1,1} stream-start. Move-to-front. Persist across blocks.
- S3.12.c: encoder saves recents pre-block, restores on raw-fallback.
- S3.13: worked 16M 'A' → 27B: 01 ds=16777216 boff=foff=16 br=41 07 ff f6ffff00 flags=0009 tok1 len5 lit1 dist0 FF.
- S4.1: first-byte rule: global off0 → emit lit[0] before tokens. Once per stream.
- S4.3: C13 dist0/>written reject. C17-C20 end-of-block exactness (written==ds, lit/dist/len consumed).
- S5.3 step3: per-block fallback: comp not strictly smaller than raw bytes covered, or dst-fit fail → restore recents + emit raw same region.
- S5.3 step4: whole-input fallback: total output exceeds input size → discard all, emit single whole-input raw + FF.
- S5.3.b: step3 vs step4 distinct, both observed.
- S5.4: budget 0x4000 start, double per block, cap 0xf3f0. Spend lit+(lenbytes)+1 per tok +5 if newdist. Stop at litpos+budget. Caps tok<0x4000 len<0x4000.
- S5.4.e: raw sizes 9503/22028/48503/≈53000 steady. Cumul 3-block ≈80034.
- S5.5: mode select: cnt0→RAW; 1 distinct→REPEAT; cnt≤10→RAW; huffbits≥8cnt→RAW; else HUFFMAN.

## Derived arithmetic (own, from above — predictions hinge on these)
- D1: raw-equiv len for ds = ds+5. Comp len = foff+10. Diff D = comp-raw = foff-ds+5.
- D2: C6 allows foff=ds-1 max → Dmax=+4 while C6-legal. Window D=+1..+4 = S-neg-1..-4 (comp larger than raw yet C6-ok).
- D3: D=0 ⟺ foff=ds-5. D=+5 ⟺ foff=ds ⟺ C6-viol (foff<ds false).
- D4: single-raw total = n+6. k-raw multi total = n+5k+1. k=2 → n+11 (+5 over single).
- D5: step4 trigger ambiguous: spec says "exceeds input size" but single-raw itself = n+6 > n. Predict intended trigger total>n+6 (worse than single-raw). Battery tests this.
- D6: 4th-block onset ≈80034 raw bytes (9503+22028+48503) on compressible data. Incompressible collapses via step4 → single raw regardless.

## Cell format
ID | input | selector | pred walk | pred lens | pred MOK | notes
pred walk: R(ds)/C(ds,foff,S)/FF. S = ds-foff-5 (saving vs raw-equiv). MOK = decode returns n + memcmp ok.

## Group A — per-block fallback boundary (20 cells)
Corpora: RAND=deterministic xorshift(seed) bytes. PER8='ABCDEFGH' repeat. TEXT=repeat English sentence bytes.
- A01 | RAND n=100 s=1 | E05 | [R100]+FF | enc=106 | MOK | single raw
- A02 | RAND n=500 s=1 | E05 | [R500]+FF | enc=506 | MOK | single raw
- A03 | RAND n=1000 s=1 | E05 | [R1000]+FF | enc=1006 | MOK | single raw
- A04 | RAND n=5000 s=1 | E05 | [R5000]+FF | enc=5006 | MOK | single raw
- A05 | RAND n=9500 s=1 | E05 | [R9500]+FF | enc=9506 | MOK | single raw, step4 collapse if split tried
- A06 | RAND n=9503 s=1 | E05 | [R9503]+FF | enc=9509 | MOK | at first-block size, still single raw
- A07 | RAND n=10000 s=1 | E05 | [R10000]+FF | enc=10006 | MOK | single raw
- A08 | RAND n=22028 s=1 | E05 | [R22028]+FF | enc=22034 | MOK | single raw, would-be 2-block collapsed
- A09 | RAND n=1000 s=1 | E00 | [R1000]+FF | enc=1006 | MOK | L0 literal-only same
- A10 | RAND n=10000 s=1 | E00 | [R10000]+FF | enc=10006 | MOK | L0 same
- A11 | RAND n=1000 s=2 | E01 | [R1000]+FF | enc=1006 | MOK | L1 same
- A12 | RAND n=10000 s=2 | E09 | [R10000]+FF | enc=10006 | MOK | L9 same
- A13 | PER8 n=1000 | E05 | [C1000]+FF | enc<1000 | MOK | compressible → comp, S≥1
- A14 | PER8 n=10000 | E05 | [C…]+FF 1-2 blocks | enc<10000 | MOK | comp
- A15 | TEXT n=5000 | E05 | [C…]+FF | enc<5000 | MOK | comp
- A16 | TEXT n=50000 | E05 | [C,C,…]+FF 2+ blocks | enc<50000 | MOK | multi-comp
- A17 | RAND1000 s=3 + embedded copy L=8 at d=100 | E05 | [R1000]+FF | enc=1006 | MOK | L8≤8 no gain → raw (S3.9.c)
- A18 | same L=9 | E05 | [C1000]+FF | enc<1006 | MOK | L9 step → comp, saving≈3B
- A19 | same L=12 | E05 | [C1000]+FF | enc<1006 | MOK | comp
- A20 | same L=40 | E05 | [C1000]+FF | enc<1006 | MOK | comp, larger saving

## Group B — S-neg-4 marginal + encoder saving floor (10 cells)
Forge builder (own, from S3.13 shape): tag01 + ds + boff=foff=16 + br7B + empty lanes + footer(flags0009,tok1,len5,lit1,dist0) + FF.
br = 41 07 FF <u32le(ds-10)> . Token 0x07 rep0 len-esc. match_code=ds-3, extra=ds-10.
Block len=26, total=27. C7: 26<27 ok. First-byte rule: 1+match(ds-1)=ds.
- B01 | forge ds=21 extra=11 | dec-E05 | [C21 foff16 D0 S0]+FF | dec=21 | MOK | D=0 boundary, C6 ok (16<21) → ACCEPT
- B02 | forge ds=20 extra=10 | dec-E05 | [C20 foff16 D+1 S-1]+FF | dec=20 | MOK | C6 ok → ACCEPT (comp 1B larger than raw yet legal)
- B03 | forge ds=19 extra=9 | dec-E05 | [C19 foff16 D+2 S-2]+FF | dec=19 | MOK | ACCEPT
- B04 | forge ds=18 extra=8 | dec-E05 | [C18 foff16 D+3 S-3]+FF | dec=18 | MOK | ACCEPT
- B05 | forge ds=17 extra=7 | dec-E05 | [C17 foff16 D+4 S-4]+FF | dec=17 | MOK | ACCEPT (C6 max overhang)
- B06 | forge ds=16 extra=6 | dec-E05 | REJECT | dec=0 | no-MOK | C6 viol (16<16 false) → return 0
- B07 | enc sweep: RAND1K s=10..29 + L=9..60 matches | E05 | all C blocks S≥1 | — | MOK all | encoder never emits S≤0
- B08 | enc sweep: TEXT 1K..20K ×5 seeds | E05 | all C S≥1 | — | MOK | same
- B09 | enc sweep: PER8/PER64 1K..20K | E05 | all C S≥1 | — | MOK | same
- B10 | enc sweep: RAND 1K..64K pure (expect raw, no C) | E05 | [R]+FF only | enc=n+6 | MOK | no C to audit; confirms fallback took all

## Group C — R+C+R-+1 search (10 cells)
R1=RAND5120 s=21, R2=RAND5120 s=22, MID='A'*m. Total n=10240+m.
- C01 | m=20000 | E05 | [R,C,R]+FF (3 blocks) | mid C, sides R | MOK | canonical R+C+R
- C02 | m=20001 | E05 | [R,C,R]+FF | same +1 | MOK | +1 stable
- C03 | m=19999 | E05 | [R,C,R]+FF | same -1 | MOK | -1 stable
- C04 | m=10000 | E05 | [R,C,R]+FF | — | MOK | smaller mid still splits
- C05 | m=10001 | E05 | [R,C,R]+FF | — | MOK | +1 stable
- C06 | m=5000 | E05 | [R,C,R]+FF | — | MOK | mid=side size
- C07 | m=5001 | E05 | [R,C,R]+FF | — | MOK | +1
- C08 | m=1000 | E05 | [R,C,R] or [C] merge | — | MOK | small mid may merge; either ok if MOK + walk exact (record actual)
- C09 | m=1001 | E05 | same as C08 ±1 | — | MOK | +1 pair
- C10 | R1+TEXT8000+R2 | E05 | [R,C,R]+FF | — | MOK | text mid

## Group D — 4-block threshold (8 cells)
TEXT corpus (sentence repeat). Sizes around cumul 80034.
- D01 | TEXT n=70000 | E05 | 3 blocks | enc<n | MOK | pre-onset
- D02 | TEXT n=75000 | E05 | 3 blocks | enc<n | MOK | pre
- D03 | TEXT n=80000 | E05 | 3 blocks | enc<n | MOK | just under
- D04 | TEXT n=80033 | E05 | 3 blocks | enc<n | MOK | -1
- D05 | TEXT n=80034 | E05 | 3→4 flip (predict 4) | enc<n | MOK | onset guess
- D06 | TEXT n=80035 | E05 | 4 blocks | enc<n | MOK | +1
- D07 | TEXT n=85000 | E05 | 4 blocks | enc<n | MOK | post
- D08 | TEXT n=100000 | E05 | 4-5 blocks | enc<n | MOK | post

## Group E — step4-absolute +1..+4B (12 cells)
- E01 | RAND n=9500 s=31 | E05 | [R]+FF | enc=9506 | MOK | single raw
- E02 | RAND n=9501 s=31 | E05 | [R]+FF | enc=9507 | MOK | +1
- E03 | RAND n=9502 s=31 | E05 | [R]+FF | enc=9508 | MOK | +2
- E04 | RAND n=9503 s=31 | E05 | [R]+FF | enc=9509 | MOK | +3
- E05 | RAND n=9504 s=31 | E05 | [R]+FF | enc=9510 | MOK | +4
- E06 | RAND n=9505 s=31 | E05 | [R]+FF | enc=9511 | MOK | +5 control
- E07 | RAND9000+island500('A')+RAND9000 | E05 | [R]+FF single collapse | enc=n+6 | MOK | small island still total>n → collapse
- E08 | island1000 | E05 | [R]+FF | enc=n+6 | MOK | collapse
- E09 | island2000 | E05 | [R]+FF (boundary guess) | enc=n+6 | MOK | boundary
- E10 | island5000 | E05 | multi kept ([R,C,R] or [C..]) total<n | enc<n | MOK | keep
- E11 | island10000 | E05 | multi kept | enc<n | MOK | keep
- E12 | island20000 | E05 | multi kept | enc<n | MOK | keep
Step4 rule under test: collapse iff multi-total>n+6 (D5). E07-E09 predict collapse, E10-E12 predict keep.

## Group F — 49-vs-38 bookkeeping audit (6 checks)
- F01 | count cells | — | total 66 cells (A20+B10+C10+D8+E12+F6) ≥60 | — | — | pass if harness ran all
- F02 | single-raw overhead | — | every [R]+FF cell enc==n+6 exactly | — | — | audit
- F03 | walk exactness | — | every cell: sum ds==n, terminator at final byte, 0 trailing | — | — | S2.8
- F04 | saving floor | — | every encoder-emitted C: S≥1; forged S≤0 ACCEPT only via decoder forge | — | — | D2/D3
- F05 | 49-vs-38 | — | 49/38 = port-track counts outside wall; NOT imported. Our N: 60 encode/decode cells + 6 audits. Record (corpora×selector) pairs covered. Any pred-vs-meas block-count mismatch logged as own bookkeeping error, not reconciled to outside numbers. | — | — | audit-only
- F06 | timestamp order | — | PREDICT.md mtime < run.log mtime < GAP07B7.md mtime | — | — | wall discipline

## Predictions summary counts
Total cells: 66 (60 behavioral + 6 audit). All behavioral predict MOK except B06 (predict REJECT/0).
ACCEPT predicts: B01-B05. REJECT predict: B06 only.
Collapse predicts: A01-A12, A17, B10, E01-E09 single-raw. Keep-multi predicts: E10-E12, C01-C07, C10, D series multi.
S-floor predict: no encoder S≤0 in B07-B09 sweeps.
4-block onset predict: flip at 80034 (D05).

## Falsification notes (own)
- If any RAND cell yields multi-raw (not collapsed) → D5 wrong; step4 trigger narrower than guessed. Record exact totals.
- If any encoder C shows S≤0 → S5.3-step3 "strictly smaller" compares vs ds not vs raw-equiv; revise D2.
- If B01-B05 any REJECT → decoder enforces stricter than C6 (e.g. D≤0). Record boundary.
- If B06 ACCEPTS → C6 not enforced (!). Major finding.
- If D onset far from 80034 → budget-to-raw mapping content-dependent; fit actual.
- If C08/C09 merge → record merge threshold, not failure.
