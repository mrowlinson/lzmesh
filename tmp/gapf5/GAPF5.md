# GAPF5 — rep-tie impossibility probe: verdict CONSTRUCTION (not impossibility)
Style: terse fragments. Depth max. Dir tmp/gapf5/ only. No commits.

## Verdict
- CONSTRUCTION. Equal-length distinct-distance rep-ties constructible in model AND Apple-observed (36 ties, MOK). Impossibility FALSE. Proof-or-construction => construction.
- Smallest model (proven exhaustive, new_min3 Apple-measured): n=10 `AABBAABAAA` V1 p8 R(4-1-1-1) L2 slots(0:4,1:1,2:1,3:1) take-sel0. Raw-regime (Apple R-block, decode-ok, no tokens) => MODEL-ONLY.
- Smallest Apple-observable (heuristic, not proven global): n=40 e.g. `A_p12_n40_0` p8 R(3-1-1-1) L2 took0 MOK. 35/508 inputs with ties.
- Exact pred=meas (pos+R+L+slots+choice all equal): `A_p4_n60_9` n60 p25 R(4-3-1-1) L4 slots(1:3,2:1,3:1) sel1 both V1/V2-nm3-A1/REP. MOK. E09 byte-identical. E00 lit-only (no tie, consistent). E01 undumpable (Huffman).
- Tie-break: lowest-slot-wins among equal-best reps when rep taken (34/34). New beats tied reps when longer (2/2: L11/L9 vs L2).
- new_min9 branch (BOUND per S3.9.c): exhaustive 1..14 zero all variants; minimals n16 V1 (2 hits), n17 V3, n18 V2/V4. But threshold REFUTED by Apple (431 news, min L3). Kept as sensitivity only.

## Bound results (exhaustive; committed pre-run BOUND.md + ADDENDUM)
- B-BIN {A,B} 1..14 =32766 inputs; B-TER {A,B,C} 1..8 =9840. All pos. V1-V4 x A1/REP-ALWAYS x L2/L9. Model sha 670609d0 (new_min param; BOUND runs used default 9, ADDENDUM runs 3).
- new_min9 (S3.9.c): BIN strict-L2 0 across all 8 configs (loose 0 too); TER 0. V0 ceiling L2 32286/32766 hits112370 (combinatorics abundant; reachability forbids). V0-L9 72/32766. P2 (predicted >=1) FAILED => threshold artifact, not structure. P3 (L9 zero) held. P1 held (98.5% have shapes). P4 vacuous (zero). P5 held (n<=16 raw 100%).
- new_min3 (Apple-measured, ADDENDUM): BIN strict-L2 V1-A1 280, V1-REP 272, V2-A1 176, V2-REP 190, V3-A1 136, V3-REP 132, V4-A1 170, V4-REP 166 (each 1 hit/input; loose==strict). L9 0 all. TER 0 all (sparser alphabet + n<=8; no contradiction). P2B-1 held (280 exact). P2B-3 held (L9 0).
- Extension new_min9 n15-18 (all variants, BIN): n15 0 all; n16 V1 2 (both takes), V2-V4 0; n17 V3 4 (first), V2/V4 0; n18 V2 22, V4 12. Minimals: V1 n16, V3 n17, V2/V4 n18.

## Minimals (proven per-variant by incremental exhaustive; new_min3 unless noted)
- V1-A1/REP n10 `AABBAABAAA` (41414242414142414141) p8 R(4-1-1-1) L2 all-slots take0. Traj: p1L,p2L,p3L?,p4 NEW4-L4? (see log) then p8 tie. 2nd minimal complement exists.
- V3 n11 `AAABBAABAAA` p9 R(4-1-1-1) L2. Hash seeding costs +1B vs V1.
- V2-A1 n12 `AABABAABAAAA` p10 R(3-2-1-1) L2 slots(1:2,2:1,3:1) (slot0 d3 not-best). V2-REP / V4 n12 `AABABAAABBBB` p10 R(1-2-1-1) L2 all-slots.
- new_min9 V1 n16 `AABBAABBAABBABBB` + complement `BBAABBAABBAABAAA` p14 R(4-1-1-1) L2. Traj: p1L,p2L,p3L,p4 NEW4-L9,p13L,p14 tie. V2 skip kills (never queries p4). V3 miss (no hash hit @4).
- Shape invariant: all minimals R(d-1-1-1) L2 d-vs-1 (1 new + recovery). Non-1-vs-non-1 ties need 2 news => n>=22 (observed n60 R(32-1-12-2) L7 etc. under nm9 heuristic).

## Why new_min9 exhaustive zero (lemmas; bound artifact, not impossibility)
- L1 maximal-consumes: match_len maximal; after taking L at (p,d) with mismatch-stop, L(p+L,d)=0 (same byte pair). So fresh R[0]=d gives 0 at next pos. Immediate tie impossible.
- L2 one-new recovery window: start [1]^4; diversity needs >=1 new (rep-only preserves all-1). New needs L>=9@ p>=2 (distinct d>=2) => pos>=11; tie needs remaining>=2 => n>=13; recovery past L1-zero needs >=1 lit => n>=14. Bound includes 13-14 but binary recovery in 1-2 steps impossible (98 diverse queries all R0-L0, R1-L0/1/2, never equal>=2). n15 zero, n16 first (needs 3-period + ABBB tail).
- L3 two-news floor: non-1 pair needs 2 news (9+9) + setup + tie => n>=22. Bound 14 excludes class entirely.
- Beyond bound: nm9 heuristic n60 finds ties (10/13400); minimals n16-18. So zero is length artifact. With true threshold 3, floor drops (3+3+...) => n10 minimal.

## Apple evidence (own dlopen harness + own S2/S3 RAW/REPEAT tokdump; Part A 1-1001 only)
- Harness: apple_xcheck.c (dlopen /usr/lib/libcompression, E/D/scratch). Scratch 65536/1388428 on every E05 run (matches 03 §7.3). Tag-walk + footer + head logged. Decode match=1 all rows (578 runs: 508 scan + minimals + selectors + lifts).
- Tokdump: block-walk S2.8, footer S2.5, RAW/REPEAT cursor S3.2.a, tokens S3.9, len-esc S3.10, dist-sb0 S3.11 (fail-closed sb>0), recents MTF S3.12.a, first-byte S4.1, overlap+clamp S4.4 (terminator overrun by design S5.3.a clamped to ds; without clamp lift0 replays 62 vs 60). MOK = walk-ok + counts-consumed + replay-byte-identical. HUFFMAN => UNDUMPABLE (no guess).
- Scan508 E05: 459C+49R; dumpable 317/459 (69%); 36 ties / 35 inputs (list lift.log). All MOK. Dominant R(3-1-1-1)-L2 took0 (33x).
- Census: 431 news min3 (52x3...), 539 reps min2. S3.9.c "never fresh <9 / hashes 8B" REFUTED at E05 on binary periodic. Brief 6B/4B/3B floor-3 CONSISTENT. Filed U6.
- Pred=meas input full bytes: `BBBAABAAABAAABAAABAAABAAAAAAABAAABAAABAAABAAABAAABBAABAA` (60B, hex 424242... see evidence; file cand/A_p4_n60_9.bin). Apple E05 enc40 `013c0000001d001d004241414242414142414100a12f0a76c0030203034000060001000a000300ff` footer 0x0040 t6-l1-lit10-d3 modes RAW/RAW/REPEAT/RAW. Tokens: t0 p1 REP0-L2-d1; t1 p5 NEW3-L3; t2 p8 NEW4-L17; t3 p25 REP1-L4-d3 (TIE); t4 p30 NEW4-L24; t5 p58 REP0-L2-term. Model V1/V2-nm3: p1 REP0, p3-4 LIT, p5 NEW3, p8 NEW4, p25 TIE-REP1 — exact to tie. Choice sel1 = lowest tied (1<2,3). E09 identical bytes. See apple.csv + tokdump logs.

## Cost-model gap (why 34/35 near-miss, lift0 diverged)
- Model A1 length-only (rep iff Lrep>=Lnew; A2 collapse lazy to take-current). Apple uses distance-bit cost + lazy +1/+2 + penalties (S5.8 steps4-8 constants beyond 1001, FORBIDDEN here). Effect: model over-takes long news (lift0 NEW12/NEW32 vs Apple REP), under-lits (A_p12_n40_0 p7 REP3 vs Apple LIT). Only 1/35 exact. Tie EXISTENCE robust (36 Apple ties); tie POS/R prediction needs cost model (F1/F4 territory, not F5).
- Rep-taken tie-break itself (lowest-wins) cost-independent once at tie with rep-take: 34/34 held. New-vs-rep outcome needs cost: 2 cases new-won (longer).

## Hashed gap (V3/V4 miss pred=meas; U7)
- Our hashed: single-entry dicts 6/4/3, query-before-insert, insert-at-visited-only (consumed positions skipped). On pred=meas input: p5 NEW3 missed (no prior 3B hit; p2 consumed by REP0@1, never inserted) => lit, diverge, p25 R(4-1-1-1) no tie.
- Apple found d3-L3@5. Implies Apple inserts at consumed bytes too, or multi-entry/chain, or smaller-k/collision-hit, or perfect-for-short. Brief "insert-at-visited" literal port TOO STRICT for short matches. V1/V2 (perfect) match Apple here. V3/V4 still construct ties elsewhere (136/170 BIN) but different inputs. Needs Q1-skip/index/chain detail (F3) to close.

## S3.9.c filing (U6)
- Clause S3.9.c (encoder min-useful 9, 8B words, 9 look-ahead) vs measurement (E05 L3 news x52 on binary periodic, tokdump MOK). One must scope: possibilities (a) 9 applies only isolated-single-match probe (gain threshold) not contextual lazy takes; (b) 9 is L9-only; (c) 8B-word claim stale vs 6B/4B/3B finder; (d) binary-periodic triggers short path. No verdict here (needs S6/CRs, forbidden). F5 uses Apple-measured 3 as primary per tiebreaker rule; keeps 9 branch logged.

## Files (sha256 in SHASUMS.txt; logs timestamped)
- BOUND.md 0147fd15 (pre-run 00:05Z) + BOUND-ADDENDUM.md e54e27e5 (pre-nm3-logs).
- model.py 670609d0 (V1-V4, A1/REP, new_min param, MTF, backext-7, SKIP1, 6/4/3 dicts).
- exhaustive-bin.log (nm9 zero) + exhaustive-ter.log (nm9 zero) + exhaustive-bin-nm3.log (280...) + exhaustive-ter-nm3.log (0) + n15-18 extension runs (in shell history; counts in GAPF5).
- apple_xcheck.c 783db454 + binary apple_xcheck; tokdump.py 8cb44794 (clamped); scanner.py ac1ea02a.
- cand/ 508 inputs + scan_*/enc.bin (Apple bytes, NOT redistributed beyond tmp; hashes in logs) + lift*.bin + lt*/enc.bin + in_*.bin + tm*.
- apple.csv, lift.log, SHASUMS.txt, this file.

## Unresolved (numbered; no hiding)
- U1 take-cost: S5.8 steps4-8 arithmetic (cost formula +5, 4x weighting, +4/+8, p+1/p+2 rules) beyond 1001 FORBIDDEN. Model uses A1 length-only + A2 take-current. Causes 34/35 pos drift. Needs F1/F4 (allowed lanes, not this probe).
- U2 skip-parity exact: assumed SKIP1 vs NOSKIP. Real Q1-skip rule (CR-491/605) unreadable here. V1/V2 both exact on pred=meas (skip immaterial there); minimals differ (10 vs 12). Needs F3.
- U3 hash-hit/insert granularity: single-dict + visited-only misses Apple short news (U7 above). Chain/bucket/multi-pos/insert-consumed unknown. Needs F3.
- U4 Huffman/suffix observability: 142/459 comp undumpable (HUFFMAN modes or sb>0). E01 pred=meas input undumpable. Needs B2 tokdump (GAP-07) out-of-scope P3.
- U5 minimal Apple-observable n: heuristic 40; true floor in 22..39 unsearched (needs sb0+Huffman-free + tie joint search; P3 budget).
- U6 S3.9.c scope (above): 9-vs-3 contradiction filed; no spec edit authority in this lane.
- U7 V3/V4 hash-hit gap (above): perfect beats literal visited-only port on short news; insert rule needs F3 detail.
- U8 L9-ties / level generality: pred=meas E09==E05 (1 input); E01 unknown (Huffman); E00 trivially no-tie. Level-conditioned tie rates unmeasured. Needs H4 matrix (GAP-04).
- U9 equal-L non-best ties (loose-only, best decided): counted (loose==strict here; every loose was best? 280/280 — no loose-non-best observed in BIN-nm3). Non-best rep-tie observability (does finder report non-best?) unknown; no evidence either way.
- U10 duplicate-value ties (same distance, e.g. [1,1,1,1]): excluded by definition (distinct-distance required). If counted, every all-1 pos with L>=2 ties (thousands). Definition choice recorded; impossibility claim would be trivially false under duplicate counting.

## Predictions scorecard
- P1 HELD (98.5% shapes). P2 FAILED-under-nm9 (0, threshold artifact) / HELD-under-nm3 (280). P3 HELD (L9 0 both). P4 HELD-under-nm3 (all variants nonzero; perfect>hashed, noskip>=skip except V4> V3? 170>136 — skip+hash interaction, noted). P5 HELD (small raw 100%; lifts comp). P6 HELD (decode+MOK+pred/meas rows; 1 exact, 34 diverged-before-tie recorded, 0 hidden). P2B-* all HELD (280 exact, minimals 10/11/12 in predicted ranges, L9 0, >=1 exact, lowest-wins).

## Attestation
- Reads: KICKOFF full; 03 full (2 windows); 02 lines 1-1001 only (2 windows; never beyond); 10 ONE window 133+166 only (never again); GAPTABLE 339 lines; own files. No search/grep/rg on LZMESH docs. No other-chapter opens. No git. Zero forbidden contacts.
- Writes: tmp/gapf5/ only. No commits. Scratch model + harness own-code only. Apple bytes stay in tmp (hashes logged, e.g. pred=meas enc sha? see scan dir; not redistributed).
- Methods: exhaustive where claimed (counts+seeds=N/A exhaustive+timings in logs); heuristic labeled heuristic (lifts/scan, seed1/seed0, 508/13400 counts). No HARKing: BOUND pre-run, ADDENDUM pre-nm3-logs (pilot sensitivity disclosed as post-hoc exploration motivating addendum, full logs re-run after).
