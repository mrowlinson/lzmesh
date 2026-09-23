# COMPRAW6 — 3-mer flip rule PREDICT-THEN-VERIFY on 4 fresh seas: REFUTED (25/32)

Style: terse fragments. Predictions-first: PREDICT.md committed disk-first, harness built after, then 32 e05 + 32 e01 cells. 0 encode-zero, 0 match fail, 0 walk fail, all single-block. Repro 2/2 sha-identical.
Harness: compraw6_enc.c (dlopen /usr/lib/libcompression.dylib + dlsym 4 fns, NULL scratch, own clean build).
Input: TOTAL 8192, P 2000, island A-run size S. Seas random.Random(seed).getrandbits(8), seeds {100,101,102,103} blind fresh.
Rule under test (from COMPRAW5.md): R1 take iff (downstream exact 3-mer pair cnt2 ml3) AND (island_end%6==1); R2 +9B, gate enc<=8193 else RAW 8198; R3 small-S discards (S41->RAW), large-S keeps (S47->COMP-T3).

## (a) predictions vs measured (32 rows; E=e01size; same/diff=e05-vs-e01 sha)

Scan: s100 3 DOWN (6c73e5 5292->5432 d140; 47d57b 637->5448 d4811; aceae3 409->6514 d6105); s101 0; s102 1 (cfe942 5297->6558 d1261, globally unique pair); s103 6 (bf718a 1537->2800 d1263; f690ea 1508->3648 d2140; e55460 4227->4481 d254; 1ff2b2 3901->5214 d1313; a12092 6150->6392 d242; 3a0b1e 2141->7938 d5797). All ml3 backext0 cnt2 (posthoc.log). up0 wide0 all.

| # | seed | S | end | trig | pred V/cls/size/vsE | meas e05 (enc tag sha16) | meas e01 | V? | T? |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 100 | 38 | 2038 | 0 | COMP T2 ==E same | 8198 R 089f78defaafb593 | 8198 R same | MISS | ok |
| 2 | 100 | 39 | 2039 | 0 | COMP T2 ==E same | 8193 C ba04c94d8e77cb5e | 8193 same | HIT | ok |
| 3 | 100 | 40 | 2040 | 0 | COMP T2 ==E same | 8192 C 88f2d2108566aa5a | 8192 same | HIT | ok |
| 4 | 100 | 41 | 2041 | 1 | RAW R8198 diff | 8191 C ad4a51e08eab48f9 | 8191 same | MISS | MISS |
| 5 | 100 | 42 | 2042 | 0 | COMP T2 ==E same | 8190 C 3ba14c4a19a32aa6 | 8190 same | HIT | ok |
| 6 | 100 | 46 | 2046 | 0 | COMP T2 ==E same | 8186 C e7442d4feacccd95 | 8186 same | HIT | ok |
| 7 | 100 | 47 | 2047 | 1 | COMP T3 E+9 diff | 8185 C 72e6befaa0818621 | 8185 same | HIT | MISS |
| 8 | 100 | 48 | 2048 | 0 | COMP T2 ==E same | 8184 C 7ad326c9ba420612 | 8184 same | HIT | ok |
| 9 | 101 | 38 | 2038 | 0 | COMP T2 ==E same | 8198 R 19c183402c6ceb8b | 8198 R same | MISS | ok |
| 10 | 101 | 39 | 2039 | 0 | COMP T2 ==E same | 8193 C 8506350f0edd5168 | 8193 same | HIT | ok |
| 11 | 101 | 40 | 2040 | 0 | COMP T2 ==E same | 8192 C e1e97dca9ae29153 | 8192 same | HIT | ok |
| 12 | 101 | 41 | 2041 | 1 | COMP T2 ==E same | 8191 C cbd3edf70a41d5c8 | 8191 same | HIT | ok |
| 13 | 101 | 42 | 2042 | 0 | COMP T2 ==E same | 8190 C d2541b845751fff5 | 8190 same | HIT | ok |
| 14 | 101 | 46 | 2046 | 0 | COMP T2 ==E same | 8186 C e7898b277f97714a | 8186 same | HIT | ok |
| 15 | 101 | 47 | 2047 | 1 | COMP T2 ==E same | 8185 C 29db3c32dca37625 | 8185 same | HIT | ok |
| 16 | 101 | 48 | 2048 | 0 | COMP T2 ==E same | 8184 C ba36d9a107a95e0b | 8184 same | HIT | ok |
| 17 | 102 | 38 | 2038 | 0 | COMP T2 ==E same | 8198 R 878cf8f9f23975d6 | 8198 R same | MISS | ok |
| 18 | 102 | 39 | 2039 | 0 | COMP T2 ==E same | 8193 C 6b851d2e5725e8dd | 8193 same | HIT | ok |
| 19 | 102 | 40 | 2040 | 0 | COMP T2 ==E same | 8192 C cf65610450c84287 | 8192 same | HIT | ok |
| 20 | 102 | 41 | 2041 | 1 | RAW R8198 diff | 8191 C 82dde5ab3331bb2c | 8191 same | MISS | MISS |
| 21 | 102 | 42 | 2042 | 0 | COMP T2 ==E same | 8190 C e5321adba076609c | 8190 same | HIT | ok |
| 22 | 102 | 46 | 2046 | 0 | COMP T2 ==E same | 8186 C 9fcc7ec0de4a584a | 8186 same | HIT | ok |
| 23 | 102 | 47 | 2047 | 1 | COMP T3 E+9 diff | 8185 C d8a65ae09288f8b8 | 8185 same | HIT | MISS |
| 24 | 102 | 48 | 2048 | 0 | COMP T2 ==E same | 8184 C 8f6374e6dfa23a3b | 8184 same | HIT | ok |
| 25 | 103 | 38 | 2038 | 0 | COMP T2 ==E same | 8198 R bba11651ee23f559 | 8198 R same | MISS | ok |
| 26 | 103 | 39 | 2039 | 0 | COMP T2 ==E same | 8193 C 559bc9e3f87dd8ea | 8193 same | HIT | ok |
| 27 | 103 | 40 | 2040 | 0 | COMP T2 ==E same | 8192 C f716c9267489e3a0 | 8192 same | HIT | ok |
| 28 | 103 | 41 | 2041 | 1 | RAW R8198 diff | 8191 C 8792840c7a0c45af | 8191 same | MISS | MISS |
| 29 | 103 | 42 | 2042 | 0 | COMP T2 ==E same | 8190 C 4fc643793decec84 | 8190 same | HIT | ok |
| 30 | 103 | 46 | 2046 | 0 | COMP T2 ==E same | 8186 C c5538b8979e60fa1 | 8186 same | HIT | ok |
| 31 | 103 | 47 | 2047 | 1 | COMP T3 E+9 diff | 8185 C a08c3a847346b030 | 8185 same | HIT | MISS |
| 32 | 103 | 48 | 2048 | 0 | COMP T2 ==E same | 8184 C 8648e9575d38f3c5 | 8184 same | HIT | ok |

V? = verdict COMP/RAW. T? = trigger-class e05-vs-e01. R=RAW tag0x00, C=COMP tag0x01. All: match1 blocks1 walk1 raw_sum8192 ds65536. es e05 1388428, e01 1372044 (new: e01 enc scratch differs).

## (b) score + verdict

- Verdict: 25/32 (misses: #1,#9,#17,#25 S38-gate; #4,#20,#28 S41-trigger). Bar >=30 NOT met.
- Trigger-class: 26/32 (misses: #4,#7,#20,#23,#28,#31 — ALL 6 predicted takes; measured diff 0/32).
- Verdict: R1 REFUTED as general rule (0/6 takes despite candidate-shape + phase match, incl globally-unique single pair s102). R2 gate CORROBORATED (see c). R3 margin MOOT (no takes to keep/discard).
- Necessity (s101 8/8, COMPRAW5 poison kills) stands; sufficiency dead.

## (c) corroborated side-findings (all e05==e01 sha, both algos)

- Gate 8193 exact both algos: S39 8193 kept, S38 -> RAW (T2 attempt ~8194 discarded). T2-level gate, not lazy-specific.
- T2 size sea-independent, slope -1B/S: 8193,8192,8191,8190,8186,8185,8184 identical all 4 seeds (shas differ only).
- e01 enc scratch 1372044 vs e05 1388428; dec 65536 both. No takes -> byte-identical streams across algos.

## (d) why takes didn't fire — rescue hypotheses killed post-hoc (bytes only)

- Backward extension: 0/10 cands (all clean len3-only, same as COMPRAW5 pair).
- Global uniqueness: s102 pair globally unique in 8192 (like COMPRAW5), still no take.
- lit1 bracket: 759..5897 brackets COMPRAW5 1401 (s103 759 + 1607); lit1%6==3 case exists (s103 dst2800 S41 lit1 759) with no take -> phase-restatement dead.
- src side: 6 down-down pairs incl d140/d242/d254 short dists; no takes.
- Remaining difference vs firing pair (45c366 @2664/3442 d778): dist value 778, dst/src absolute positions, mer value (hash-bucket state). Single-firing-case pattern-mining (e.g. src%6==0,dst%6==4) noted as overfit-risk, NOT claimed.

## Artifacts

compraw6_enc.c, compraw6_enc, c6lib.py, scan.py, SCAN.txt, scan_run.log, PREDICT.md (pre-run), run.py, RUNLOG.txt, run_console.log, posthoc.py, posthoc.log, COMPRAW6.md, work/ (32 .bin + 64 .lz + 2 repro .lz).

## Unresolved

1. Take trigger beyond shape+phase: dist-778-specific? mer-value/hash-bucket? dst-position? Needs TRANSPLANT (exact COMPRAW5 pair contexts into fresh sea @2664/3442) + SHIFT (same pair moved) tests.
2. e05 short-hash widths still open (COMPRAW5 U2 carried).
3. T2 size formula vs S (slope -1, intercept per S) — token dumps would pin l0/m0 per cell (not parsed here; e05==e01 used as T2 proxy).
4. Multi-candidate takes (s100/s103): untestable until single-take trigger reproduced.
