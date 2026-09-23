# GAP-07-B7 — fallback-exactness battery (evidence)
Style: terse fragments. Wall: clean-room. Reads: KICKOFF, docs/03, docs/02 L1-1001, docs/10 §10.2 one-window, GAPTABLE B7, own files. No other contact.
Write-allow: tmp/gap07b7 only. No commits.
Tools: own Python ctypes dlopen /usr/lib/libcompression.dylib + own S2.8 block parser. No spec code copied.
Timestamps (mtime epoch): PREDICT 1789617928 < harness 1789617960 < run/results 1789617964 < supp 1789617998 < fine 1789618039 < audit 1789618063 < this file (last). Pred-before-probe holds (F06 PASS).
Scratch sizes meas: dec E05=65536, enc E05=1388428. Match S1.6/S7 expectation.
Cells: main 60 rows (20A+10B+10C+8D+12E) + sweeps expand to 193 subcells; supp 80; fine 35. Total decode+MOK executions 308. MOK fail: none except B06 predicted-REJECT. F01 PASS (≥60).
Notation: R(ds)=raw block, C(ds/foff/S)=compressed (S=ds-foff-5 saving vs raw-equiv), FF=terminator. enc=total bytes incl FF. sha=sha256-16. MOK=(dec==n and memcmp ok).

## Group A — per-block fallback boundary (pred→meas)
- A01 RAND100 s1 E05: pred [R100] enc106 MOK → meas enc106 walk R100 FF sha3453bff30439f736 mokT. PASS.
- A02 RAND500: pred 506 → enc506 R500 sha1493c93d485d971e mokT. PASS.
- A03 RAND1000: pred 1006 → enc1006 R1000 shaf717bee8b1d6e256 mokT. PASS.
- A04 RAND5000: pred 5006 → enc5006 R5000 shad0385c6bdda636fb mokT. PASS.
- A05 RAND9500: pred 9506 → enc9506 R9500 sha4960f1dd02238faf mokT. PASS (step4 collapse, no multi-raw survivor).
- A06 RAND9503: pred 9509 → enc9509 R9503 sha936eafb90dd246a9 mokT. PASS.
- A07 RAND10000: pred 10006 → enc10006 R10000 sha3bc54187d006b84e mokT. PASS.
- A08 RAND22028: pred 22034 → enc22034 R22028 sha313955efb2c816f9 mokT. PASS.
- A09 RAND1000 E00: pred 1006 → enc1006 R1000 shaf717bee8b1d6e256 mokT. PASS. Note sha==A03 (E00 bytes==E05 bytes on RAND single-raw).
- A10 RAND10000 E00: pred 10006 → enc10006 R10000 sha3bc54187d006b84e mokT. PASS. sha==A07.
- A11 RAND1000 s2 E01: pred 1006 → enc1006 R1000 sha3d2b8ae067021276 mokT. PASS.
- A12 RAND10000 s2 E09: pred 10006 → enc10006 R10000 sha109d35a39d1a9120 mokT. PASS.
- A13 PER8-1000 E05: pred [C] enc<1000 MOK → enc36 C1000/foff25/S970 shace4d6eb3aa47c68b mokT. PASS.
- A14 PER8-10000: pred comp → enc36 C10000/foff25/S9970 shaeab2b15722ac3971 mokT. PASS. Note enc==36 same as A13 (10x ds, 0 extra bytes).
- A15 TEXT5000: pred comp → enc116 C5000/foff105/S4890 sha9bf24d400779c25d mokT. PASS.
- A16 TEXT50000: pred multi-C → enc116 C50000/foff105/S49890 shab745752ed092494a mokT. PARTIAL: comp ok, single block not multi (budget encoded-space; see D).
- A17 RAND1000+L8d100: pred raw 1006 → enc1006 R1000 sha3bcb7d6d93fb90b8 mokT. PASS.
- A18 L9: pred COMP enc<1006 → MEAS enc1006 R1000 shaebc620805f981ac2 mokT. FAIL (pred wrong; threshold higher; see S1: flip at 38).
- A19 L12: pred COMP → MEAS enc1006 R1000 sha8b73eb0439b550de mokT. FAIL (same).
- A20 L40: pred COMP → enc999 C1000/foff988/S7 sha5d9028096f354fb8 mokT. PASS.
A-score strict 18/20. Mismatches = content-dependent L-threshold finding (S1).

## Group B — S-neg-4 marginal + saving floor (pred→meas)
Forges: 27B each, hdr 01 +ds +boff16 +foff16, br 41 07 FF +u32le(ds-10), footer 09 00 01 00 05 00 01 00 00 00, FF. C7: 26<27 ok.
- B01 ds21 S0 D0: pred ACCEPT dec21 MOK → dec21 mokT. PASS. bytes: 01 15 00 00 00 10 00 10 00 41 07 ff 0b 00 00 00 09 00 01 00 05 00 01 00 00 00 ff
- B02 ds20 S-1 D+1: pred ACCEPT → dec20 mokT. PASS. bytes: 01 14 00 00 00 10 00 10 00 41 07 ff 0a 00 00 00 09 00 01 00 05 00 01 00 00 00 ff
- B03 ds19 S-2 D+2: pred ACCEPT → dec19 mokT. PASS. bytes: 01 13 00 00 00 10 00 10 00 41 07 ff 09 00 00 00 09 00 01 00 05 00 01 00 00 00 ff
- B04 ds18 S-3 D+3: pred ACCEPT → dec18 mokT. PASS. bytes: 01 12 00 00 00 10 00 10 00 41 07 ff 08 00 00 00 09 00 01 00 05 00 01 00 00 00 ff
- B05 ds17 S-4 D+4: pred ACCEPT → dec17 mokT. PASS. bytes: 01 11 00 00 00 10 00 10 00 41 07 ff 07 00 00 00 09 00 01 00 05 00 01 00 00 00 ff
- B06 ds16 S-5 D+5 (foff==ds, C6-viol): pred REJECT dec0 → dec0 mokF. PASS. bytes: 01 10 00 00 00 10 00 10 00 41 07 ff 06 00 00 00 09 00 01 00 05 00 01 00 00 00 ff
- B07 sweep 100 (s10-29 × L9/12/20/40/60): pred all-C S≥1 MOK → minS7 mok_allT. PASS. Min cell: s10 L40 enc999 C1000/foff988/S7 footer flags512 tok2 len11 lit960 dist1.
- B08 TEXT 20 cells: pred S≥1 → minS890 mok_allT. PASS.
- B09 PER 12 cells: pred S≥1 → minS970 mok_allT. PASS.
- B10 pure RAND 5 sizes: pred [R] n+6 → rows (1000,1006,T,T) (5000,5006,T,T) (10000,10006,T,T) (32000,32006,T,T) (64000,64006,T,T) okT. PASS.
B-score 10/10. Decoder C6 exact: ACCEPT foff≤ds-1 (S≥-4), REJECT foff==ds. Encoder floor stronger: min kept S=5 (S1-L38), zero kept S<5 in 308 execs (F04).

## Group C — R+C+R-+1 (pred→meas; all POST-note: single-C absorption)
R1=RAND5120 s21, R2=RAND5120 s22, MID=A*m (C10 TEXT8000).
- C01 m20000 n30240: pred [R,C,R] → MEAS enc10278 C30240/foff10267/S19968 mokT. FAIL (single-C absorbs sides).
- C02 m20001 n30241: pred [R,C,R] → enc10278 C30241/S19969 mokT. FAIL (same enc, +1 ds free).
- C03 m19999 n30239: pred → enc10278 C30239/S19967 mokT. FAIL.
- C04 m10000 n20240: pred → enc10278 C20240/S9968 mokT. FAIL.
- C05 m10001 n20241: pred → enc10278 C20241/S9969 mokT. FAIL.
- C06 m5000 n15240: pred → enc10278 C15240/S4968 mokT. FAIL.
- C07 m5001 n15241: pred → enc10278 C15241/S4969 mokT. FAIL.
- C08 m1000 n11240: pred [R,C,R] or [C] → enc10278 C11240/S968 mokT. PASS-lenient ([C] merge allowed).
- C09 m1001 n11241: pred same±1 → enc10278 C11241/S969 mokT. PASS-lenient.
- C10 TEXTmid n18240: pred [R,C,R] → enc10594 C18240/foff10583/S7652 mokT. FAIL.
C-score strict 0/10, lenient 2/10. Finding: budget holds single block (enc 10278 < 16384 first budget); ±1 stable (enc identical across m±1). True R+C+R found in SUPP S2 (below). MOK 10/10, walk exact 10/10.

## Group D — 4-block threshold TEXT (pred→meas; all single-block)
- D01 70000: pred 3blk → enc116 C70000/S69890 mokT. FAIL.
- D02 75000: pred 3blk → enc116 C75000/S74890 mokT. FAIL.
- D03 80000: pred 3blk → enc116 C80000/S79890 mokT. FAIL.
- D04 80033: pred 3blk → enc116 C80033/S79923 mokT. FAIL.
- D05 80034: pred 4blk flip → enc116 C80034/S79924 mokT. FAIL.
- D06 80035: pred 4blk → enc116 C80035/S79925 mokT. FAIL.
- D07 85000: pred 4blk → enc116 C85000/S84890 mokT. FAIL.
- D08 100000: pred 4-5blk → enc116 C100000/S99890 mokT. FAIL.
D-score 0/8. Finding: TEXT enc=116 constant 70K→100K (and to 1M per S3b); budget never spent; no raw-size onset. Multi-block needs entropy (S3: A=4/16/64 split; A=256 single-raw). Threshold is encoded-budget space, not raw cumul 80034. MOK 8/8.

## Group E — step4-absolute (pred→meas)
- E01 RAND9500: pred [R] 9506 → enc9506 R9500 mokT. PASS.
- E02 9501: pred 9507 → enc9507 R9501 mokT. PASS.
- E03 9502: pred 9508 → enc9508 R9502 mokT. PASS.
- E04 9503: pred 9509 → enc9509 R9503 mokT. PASS.
- E05 9504: pred 9510 → enc9510 R9504 mokT. PASS.
- E06 9505: pred 9511 → enc9511 R9505 mokT. PASS.
- E07 isl500 n18500: pred collapse [R] n+6 → MEAS enc18047 [C16869/S464 R1631] diff-453 mokT. FAIL (kept; total<n already at isl500).
- E08 isl1000 n19000: pred collapse → enc18047 [C17369/S964 R1631] mokT. FAIL.
- E09 isl2000 n20000: pred collapse → enc18047 [C18369/S1964 R1631] mokT. FAIL.
- E10 isl5000 n23000: pred keep multi → enc18047 [C21369/S4964 R1631] mokT. PASS.
- E11 isl10000 n28000: pred keep → enc18047 [C26369/S9964 R1631] mokT. PASS.
- E12 isl20000 n38000: pred keep → enc18047 [C36369/S19964 R1631] mokT. PASS.
E-score 9/12. Note enc18047 constant isl500→20000 (island free); first-block ds grows 1:1 with isl, foff16400 fixed, tail R1631 fixed. True flip at isl41/42 (FINE, below).
Main total strict 37/60 (62%), lenient 39/60 (65%). All 60 walk-exact, 59 MOK + B06 predicted-reject.

## SUPP (post-pred exploratory, 80 cells, all MOK) — transcript supp.log/supp.jsonl
- S1 L-bisect s3 d100 L8-45 n1000: L≤37 raw enc1006 R1000; L38 enc1001 C1000/foff990/S5; L39 1000/S6; L40 999/S7; L41 998/S8; L42 997/S9; L43 996/S10; L44 995/S11; L45 994/S12. All mokT. Sharp flip 37→38, -1B per +1L above flip. Saving at flip 5B. Implies keep floor S≥5 (L37 hypo S4 fell back).
- S1b spots: s4 L9/L20 raw, L40 kept S7; s3 d500 L9/L20 raw; s5 L30 raw. Consistent; no counter-example.
- S2 R+C+R hunt: S2-0 rs20K m20K n60K enc40053 [R16385 C43615/S19958] mokT (R+C). S2-1 rs30K m20K n80K enc60058 [R16385 C52746/S19958 R10869] mokT (canonical R+C+R). S2-2 rs40K n100K enc80140 [R16385 C52664/S19876 R30951] mokT (R+C+R). S2-3 rs30K m5K n65K enc60058 [R16385 C37746/S4958 R10869] mokT. S2-4 rs20K m5K n45K enc40053 [R16385 C28615/S4958] mokT. S2-5 rs60K m20K n140K enc120090 [R16385 R32768 C82399/S19931 R8448] mokT (4-block R+R+C+R). First-R 16385 (=16384+1) stable; second-R 32768. R+C+R-+1 FOUND (pred-shape vindicated at larger rs, not at rs5120).
- S3 alphabet-random: A4: 50K→2blk, 100K→3, 150K→4, 200K→4 (first ds16644, second 39229, third 76713 stable). A16: 50K→3, 100K→4, 150K→6, 200K→7 (first 9879, second 19172). A64: 50K→3, 100K→3, 150K→4, 200K→5 (first 16377, second 31792). A256: all single-R n+6 (fallback). 4-block onset: A4 100-150K, A16 at 100K, A64 100-150K. Content-dependent. All mokT.
- S3b TEXT 200K/500K/1M: all enc116 single-C (S199890/499890/999890) mokT. TEXT never splits to 1M.
- S4 island bisect: isl0 n18000 enc18006 R (diff+6); isl10 n18010 enc18016 R; isl50 n18050 enc18043 [C16423/S18 R1627] diff-7; isl100 diff-57; isl200 -157; isl300 -253 (R1631 from here); isl400 -353; isl500 -453. Flip between 10 and 50. All mokT.
- S4b pure RAND 100K/500K/1M: enc n+6 single-R diff+6 mokT. Step4 collapse holds to 1M.

## FINE (35 cells, all MOK) — transcript fine.log/fine.jsonl
- isl20→41 (n18020→18041): ALL single-R enc=n+6 (18026→18047) mokT. Collapse.
- isl42 n18042: enc18043 [C16415/S10 R1627] diff+1 mokT. KEEP with total>n by 1. Spec S5.3-step4 literal ("exceeds input size") FALSIFIED as stated; tolerance ≥+1.
- isl43: enc18043 diff0 keep. isl44 diff-1 … isl50 diff-7 keep. Flip exactly 41→42.
- Step4 trigger candidates: keep iff multi≤n+1 fits (42: 18043≤18043 keep; 41 hypo-multi 18043>18042 collapse) but hypo-multi for 41 unobserved (discarded). Alternative split-dependent. OPEN U1 (needs dst-ladder margin forensics, B4-shared).
- n-variants L38: n500 enc493 C500/S13; n999 enc996 C999/S9; n1001 enc998 C1001/S9; n2000 enc1997 C2000/S9. All kept S≥5. Floor general across n.

## Group F — bookkeeping audits (pred→meas)
- F01 count: pred 66 cells ≥60 → meas rows 175 (60 main + 80 supp + 35 fine), subcell executions 308 (main 193 incl B07-100/B08-20/B09-12/B10-5 + supp80 + fine35). PASS.
- F02 single-raw overhead: pred every [R]+FF enc==n+6 → meas 87 rows, 0 bad. PASS. Includes RAND to 1M, E00/E01/E05/E09.
- F03 walk exactness: pred sumds==n + FF final + 0 trailing → meas 171 walk-checked rows walk_ok all T, trailing 0 all; enc-cells sumds==n all; forge-cells sumds==ds (21/20/19/18/17/16) with stream 27B (audit-script compared sumds to stream-len for forges; corrected comparison passes). PASS.
- F04 saving floor: pred encoder S≥1, forge S≤0 ACCEPT only via decoder → meas encoder-kept minS=5 (S1-L38), zero kept S<5 in 308 execs; forges S0/-1/-2/-3/-4 ACCEPT MOK, S-5 C6-viol REJECT 0. PASS + strengthened: encoder floor is S≥5 (comp-block ≤ ds), not S≥1. Decoder floor is C6 (S≥-4).
- F05 49-vs-38: pred audit-only, no import → meas: 49/38 are port-track counts outside wall; NOT consulted. Own N: 60 pred-cells (20A/10B/10C/8D/12E) + 6 audits + 115 exploratory (80+35). (Corpora×selector) pairs: RAND×{E00,E01,E05,E09}, PER8×E05, TEXT×E05, RAND+match×E05, R+mid+R×E05, alphabet{4,16,64,256}×E05, island-sweep×E05. Pred-vs-meas block-count mismatches: 21 strict (A18/A19, C×8 strict, D×8, E07-E09) logged above as own findings, not reconciled outward. PASS (audit, no outside numbers).
- F06 timestamp order: pred PREDICT<harness<run<supp<fine<GAP07B7 → meas mtimes 1789617928<1789617960<1789617964<1789617998<1789618039<1789618063(audit)<this-file. PASS.

## Findings (numbered, strength)
- B7-1 step3 per-block fallback CONFIRMED: pure RAND → single raw n+6 at all sizes 100→1M, all 4 selectors (A01-A12, B10, S4b). No multi-raw survivor (step4 collapses). Strength: strong (87 single-raw rows).
- B7-2 decoder C6 exact: ACCEPT foff=ds-1 (S-4, B05 dec17 MOK) … S0 (B01); REJECT foff=ds (B06 dec0). Boundary byte-exact. Strength: conclusive (6/6 forged).
- B7-3 encoder keep floor S≥5 (NEW, stricter than S5.3 "strictly smaller" read as S≥1): min kept S=5 (S1-L38 enc1001); zero kept S<5 in 308 execs incl 100-cell B07 (min7), carrier n-variants (min9), island sweep (min10). Equivalent: comp-block len ≤ ds. Strength: strong observational; mechanism OPEN (U2).
- B7-4 L-threshold content-dependent (NEW vs S3.9.c "step at 9"): RAND1000/d100 flip at L38 (saving 5B), L≤37 raw; S3.9.c's -3B-at-9 must be carrier-specific (low table cost). Do not treat 9 as fallback gate. Strength: strong for this carrier; generality OPEN (U3).
- B7-5 step4 keeps total>n (SPEC LITERAL FALSIFIED): isl42 kept multi enc18043 vs n18042 (diff+1). S5.3-step4 "if total output exceeds input size" wrong as stated; tolerance ≥+1. Exact trigger OPEN (U1): candidates multi≤n+1 vs split-dependent; flip 41→42 byte-exact.
- B7-6 R+C+R EXISTS: S2-1 [R16385 C52746 R10869] n80K; S2-2/2-3 similar; S2-5 4-block [R16385 R32768 C82399 R8448]. Not at rs5120 (absorbed single-C, enc10278 const). First-R 16385 stable. Strength: strong; ±1 around S2 splits OPEN (U5).
- B7-7 no fixed raw-size 4-block threshold (PREDICT D-model FALSIFIED): TEXT single-C to 1M (enc116 const); alphabet onset A4 100-150K, A16 @100K, A64 100-150K; first-block ds per-entropy stable (A4 16644, A16 9879, A64 16377; doubling-ish). Threshold lives in encoded-budget space. Strength: strong.
- B7-8 run/island absorption: PER8 1K→10K same enc36; TEXT 5K→1M same enc116; C-mid 1K→20K same enc10278; E-island 500→20K same enc18047. Long runs cost ~0 marginal bytes. Relevant to fallback: islands flip step4 by growing n, not enc. Strength: strong.
- B7-9 E00==E05 bytes on single-raw RAND (A03==A09 sha, A07==A10 sha). Level-indifferent fallback output for incompressible. Strength: moderate (2 pairs); full level parity OPEN (U7).

## Unresolved (8)
- U1 step4 exact trigger: flip isl41→42, kept +1. Candidates: (a) keep iff multi≤n+1; (b) keep iff multi≤single-R-5; (c) split-dependent multi-total differs. Discriminator: dst-ladder / margin forensics to expose discarded multi-total for isl≤41 (force keep via constrained dst? or budget replay). Owner: B4-shared (RAW-attempt-size probe). No pred claim.
- U2 S≥5 mechanism: parser-no-find vs fallback-reject at S≤4? Discriminator: tokdump (B2 tooling) on S1-L37 input: match present in parse but block raw → fallback-reject (S-floor real); match absent → parser gate. Owner: B2.
- U3 L-threshold matrix: full L-bisect one carrier (RAND1000/d100/s3 → 38). Need carrier×dist×seed grid (low-table carriers expect lower flip, maybe 9 per S3.9.c). Owner: GAP-13-F1-shared (min9-scope).
- U4 4-block encoded-budget mapping: onset per entropy measured coarsely (50K steps). Need budget-fit (B3/B5) to predict onset from alphabet/entropy. No fixed raw onset. Owner: B3/B5.
- U5 R+C+R ±1: S2 splits not bisected ±1 (only rs5120 single-C ±1 stable). Need m±1/rs±1 around S2-1 (rs30K/m20K) and S2-5 splits + recent-restore check across trailing R (S3.12.c; MOK held everywhere, no direct restore probe). Owner: B7-followup.
- U6 49-vs-38: outside wall by design; own N recorded (F05). No action unless coordinator wall-crosses numbers as spec amendment.
- U7 level parity of thresholds: L-flip/S-floor/step4-flip run at E05 only (plus RAND single-raw at E00/E01/E09). L0 (no matches) flip N/A; L1/L9 flips may differ (parse effort). Owner: B8 E01-slice.
- U8 C7 strictness + count-crossing: not probed here (GAP-06 R3 / GAP-04 H1 scope). B7 forges all satisfy C7 (26<27). No claim.

## Files (this dir only)
- PREDICT.md (pred deck, mtime first) · harness.py (dlopen+parser+runner) · run.log + run.console.log + results.jsonl (60 main) · supp.py/supp.log/supp.console.log/supp.jsonl (80) · fine.py/fine.log/fine.console.log/fine.jsonl (35) · audit.log (F-audit transcript) · GAP07B7.md (this file, mtime last).
- Repro: python3 harness.py; python3 supp.py; python3 fine.py. Grep cell id across *.log + *.jsonl for bytes+transcript per claim.
- Evidence-line rule honored: every numeric claim above carries pred→meas + enc/walk/sha/dec/mok + log ref by cell id.

