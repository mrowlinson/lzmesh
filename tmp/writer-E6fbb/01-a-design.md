CR-1213 gap10 design 109 cells pred-decks hb-step method. [MEASURED]
- 109 cells: 103 firm (60 HIT / 43 MISS) + 3 VOID (W1Z-1/2/3 no-carrier) + 3 artifact HITs (W3-08/09 lldb + W3-10 verdict). MOK 103/103 zero fails.
- pred-decks pre-committed: GAP10-pred.md 54 (W1 24 + W2 20 + W3 10) + -X.md 24 (W1X 9 + W1Y 6 + W1Z 3 + W2X 6) + -X2.md 26 (W2b 6 + W2Xb 6 + W1Yb 6 + W1Xb 4 + W3X 4) + -X3.md 5 (W1W density).
- formula under test S5.7.d: hash_bits = floor(log2(size+1)) + 5; clamp 18 (L1/L5), 21 (L9); L0 no matcher. steps at size = 2^k - 1: 2047/4095/8191/16383/32767/65535/131071/262143/524287/1048575...
- methods: PX(F/B/L) first-block-bytes AGREE via S2.8 walk (split-move + parse-diff); SB(N,a,b) full-output AGREE; SZ(N) sizes + nblk + delta; size-ladder d[i] over S-4..S+4 seeds 1..6, STEP iff argmax|d|==S-boundary majority >=4/6, L0 control baseline.
- gens: T match-rich text, P64 period-64, M60/M80 xorshift-head + T-tail forcers, R runs, R4/R8/R12/R16/R24/R32 match-dense, R8MIX density (60% xorshift + 40% R8 tail).
- harness g10_codec.c dlopen own code + g10_run.py gens + S2.8 walk + runner. transcripts g10_run.log 231 lines + g10_cells.jsonl 103 recs + w3_lldb.L5/L9.log. dir 162MB cell .in/.enc/.dec kept.
- leg host27 ONLY /usr/lib/libcompression.dylib single-build; breadth open XBLD3 (GAP-03).
- reads mine: sole-writer-verified (subagent_status not_found) + KICKOFF-1win + docs03-full-1win + docs02-1-1001-1win + docs10-one-window-133/166-once + ls-gap10 + GAP10*.md-5win (GAP10/pred/pred-X/pred-X2/pred-X3) + FINDINGS-tail. zero LZMESH-doc search. zero forbidden contact. no-commits.
- Part A verdict: OPEN method ground, no Part A counterpart.
