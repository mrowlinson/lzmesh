# Skipped / deferred items (parent-side, owner-visible)
Repo: /Users/mrowlinson/Projects/lzmesh-cleanroom/
Rule: nothing here is dropped. Each item has a reopen condition. Parent appends on every skip.

## Open
- S01 H3-C1 exact refine. 12-probe bisect for L3 loss-D in (16000,20000]. Skipped: bracket suffices, exact D adds to no flip. Reopen: exact L3 cap value needed. Src: R123 sec6.
- S02 H5 true-forge (V5-V7/D2-D4/P5-P6). CLOSED by disproof Q243: 729 ops, 394 carve muts, 0 len-change (no len field); min len F7 19 / c40 13; len2 UNFORGEABLE; xblock len2 refused. D2 CLOSED Q241, LEN-IMPLICIT Q242, V5/V7 HOLD, V6 partial-with-cause. Note: token-reader memo 2026-09-22 was a dud (claimed filed, nothing on disk). Src: Q243.
- S03 H3-Q9c 2-symbol 2M bed. Held unrun (stop-rule + D1 scoping). 5-line spec in R120-D3. Reopen: single-alphabet multi-block datum wanted. Src: R120 sec3-D3.
- S04 H3-C4 align. Chose ACCEPT over port ctrl recode (+32/+127B). Reopen: byte-exact ctrl coding required. Src: R123 sec4.
- S05 H3-D1 full-lead cover. Chose all-but-last-block scoping (tail 328B rewrite looks structural). Reopen: full-lead cover demanded (needs new bed idea). Src: R120 sec3-D1.
- S06 H4 kill-offset formula. H2 threshold located (L6|L7); underlying cost-comparison formula untested (nonblocking). Reopen: mechanism cause needed. Src: R7 sec2.
- S07 H5 P12 full 256-sweep + modes joint 2B combos. CLOSED Q244: P12 00-04 refuse / 05-fe same / ff refuse (250 same, 6 refuse, Q239 refined); modes subset-AND (M14 in {00,08,40,48} AND M15 in {00,02,10,20,40,80}, 55 combos). Src: Q244.
- S08 H5 INPUT-CAP 2GB input-side (V8). CLOSED Q245: 2GB+1B rejected 4/4 selectors (4-16us, size-gated pre-scan); controls 5/5 (1K/1M/1G pass). V8-CLOSED. Src: Q245.
- S13 2nd-oracle validation. GAP WITH CAUSE: 0/7 candidate dylibs loadable (iOS/iOS-sim platform mismatch, 1 malformed); harness swap path verified working (ORACLE_LIB dlopen OK). Reopen: macOS 2nd Apple build available. Src: bonus-validation 2026-09-22.
- S09 Scoring rounds (triage/verdict/publish/spec/audit/xwall). RETIRED: gates GO (R524 + R808), post-GO confirms filed (S487/A748/X613/T949), 0 reopened across all later work. Lanes stay quiet as tmp scratch. Reopen: a gate reopens. Src: FIX-WATCH log; go-closeout wave.
- S10 deepQ4 fix wave. Killed by owner order pre-boundary (R521); owners' hypothesis tests superseded by hint loop. Reopen: n/a (superseded). Src: session 01a0c922.

- S11 Sibling S9-CR splice. SUPERSEDED: owner ordered direct clean implementation in-repo instead of handoff. Draft stands at tmp/SPEC-S9CR-DRAFT.md. Reopen: port track asks for the splice.
- S12 ENC byte-exactness on general COMP. UNPARKED (byte-exact goal active; plan tmp/byteexact/ATTACK.md). Was PARKED: demands discovery-exact replication of oracle internals (H2 5-gram last-writer discovery hits, e00 noisy ties, hash/evict internals CR-912-U1/CR-800/CR-321 OPEN); unachievable from behavioral evidence. Port target is valid+compressing output instead (DEC/ROUNDTRIP green + COMP-emit), not byte-identity. ENC_DIFF on general COMP expected permanently. Reopen: oracle internals recovered. Src: fix diagnosis 2026-09-22, Q241-Q243.
- S14 U1-mechanism (big-d coded-stream tip cause). PARKED WITH CAUSE: mode-flip dead Q2E (2/2 same-mode (2,1,0,0)); same-mode same-count fo-shift only (L7D16384 d-128, L20D16373 d+125); no concrete further probe path from behavioral evidence. Reopen: coded-stream tipping probe idea. Src: DISCTEST-Q2E-R1 + HINT-DISCOVERY-R2 U1.
- S15 K-cap value bisect + multi-seed. PARKED: cap alive in (256,512] single-seed Q3B (density-hold took d3) / Q3C (no step, spread 3..9); bisect + multi-seed = new discovery beyond verification scope. Reopen: K-bisect wanted. Src: DISCTEST-Q3B-R1/Q3C-R1 + HINT-DISCOVERY-R2 U5.
- S16 R4 enc9mix kill-attempt (never ran). Lane filed QUESTION-r4-enc9mix-1 (mixed-L9 take census) and got ANSWER-r4-enc9mix-1 (L9 takes differ ~13-15% positional; oracle reach huge, 52% past 4K) but wrote 0 code: branch lanes/r4-enc9mix == base 88cda9ac1, scratch tmp/r4enc9mix/ empty, claim stale. Dropped at land (nothing to gate). Reopen: staff a mixed-L9-enc lane (open #4 gap, -77.5%); Q/A landed in tmp/queries + tmp/hints/answers. Src: LANE-R4-PARENT sec2/7.
- S17 R4 enc9text F2 carry (HOLD, Air no-effect). +49/-12 store-load-fuse, bytes green (FULL/HOLD/FRESH 18800 DIV=0, units 1076/0 x2), Air n=15 text-L9-enc -0.8% OV 0 SEP. Correct but prizeless. Reopen: a prize-bearing L9 mechanism (take census + drain cost model in ANSWER-r4-enc9text-1/2; h1-demote proven unsafe). Src: lanes/r4-enc9text @bd3929be1 + LANE-R4-ENC9TEXT.
- S18 R4 enc0 C-ZERO/C-PUT carry (HOLD, prizeless at n=25). +9/-2 zero-lanes delete, FULL/HOLD/FRESH NEW=0, units 4/4, smoke x2, Air n=25 all-OVERLAP (prizes +0.2/+0.5 OV). Exact, unmeasurable. Reopen: bigger L0 prize or finer timer; C-PUT fallback carries the pads 2-fire wrinkle (mixed blk1). Src: lanes/r4-enc0 @bf7f5e073 + LANE-R4-ENC0.
- S19 R4 mixed-L5-dec SEP carry (+11.9 OV, run2 outlier). Union Air gate n=70: median +11.9% but OVERLAP (opt run2 146-167us vs 125-146us other runs; 9/10 opt runs uniformly faster than base). Real signal, rule OV, unclaimed. Reopen: cleaner n=70 re-gate in R5. Src: tmp/r4land/air/gate/ TSVs + LANE-R4-PARENT sec4.
- S20 R4 mixed-L9-enc flagship (0 R4 bets). #4 gap (-77.5%) untouched by both ships (union gate +0.2 OV). Reopen: R5 flagship lane. Src: regate ranking @969b3e5cf + LANE-R4-PARENT sec4/10.
## Closed
- S01 H3-C1 exact refine. CLOSED: loss-D=17050 exact (17049 last-t1 / 17050 first-t0, 14/14). Src: R124.
- S03 H3-Q9c 2-symbol 2M bed. CLOSED: 30 pre-blocks MULTI, all-but-last-block holds, full-lead fails. Src: R124.
