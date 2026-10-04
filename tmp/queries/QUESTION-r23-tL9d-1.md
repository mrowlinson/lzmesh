# QUESTION-r23-tL9d-1 (D1/P4 proof concurrence + fresh decode families before finalize)

lane: r23-tL9d | flagship tL9d-DECODE | tree 6d0de0689 (base 9a4c6fc0c + D1 + P4, dec-only).
context: census EXACT + profile x2 filed (DROP-r23-tL9d-prof1). D1+P4 local +11% decode (p10).
bytes gates running (units/smoke/tiers/-S). memo deccensus1 consumed (EXACT cross-check, OP-bound read concurred).

## Q1: D1 scatter check-drop, concur? (self-proven, gate-verified)

Change: lz_u6h_build scatter double loop (len x sym, 2560 iters + per-cell
collision branch + per-sym over-subscribe branch) => counting form (2x256
passes + first-code closed form) with BOTH checks dropped.
Proof: Kraft==1024 verified immediately above (unchanged gate; single-len-1
degenerate returns earlier). Complete prefix code => canonical assignment in
(sym) order with first[len]=(first[len-1]+count[len-1])<<1 never exceeds
1<<len (standard theorem; codes identical to the (len,sym)-order loop:
first[l]+prior-count[l]) and every table cell written exactly once (no
collision). Old code's own comments marked both "unreachable".
Ask: concur / kill-with-counterexample (an input with Kraft==1024 reaching
scatter where old code FAILd and new code accepts, or tables differ).

## Q2: P4 lit-0 skip invariant, concur? (self-proven, gate-verified)

Change: replay fast loop, lit_f==0 (82% text-L9) skips lit-len/copy block
(run=0, take=0; lit_used/wblk += 0).
Proof: lit_used<=lit_n invariant (base: first-block 1 gated by
first_lit_ok (lit_n>=1) + ss_byte(0) OK, else 0; step: non-skip iters check
take<=lit_n-lit_used) makes bound check (lit_used+0 > lit_bound, with
lit_n<=lit_bound via tok_n>=1 loop bound) and lit_n check (0 >
lit_n-lit_used) vacuous exactly when the skip fires. len stream untouched
by short leg (same as before). Same bytes, same FAILs.
Ask: concur / kill-with-counterexample (input where skip fires and old code
took a different path/verdict).

## Q3: fresh decode families before I finalize (mailbox rule)

Banked: D1 (build ~10% cell) + P4 (replay lit leg ~8%). Killed: P3
lanes_parse byte-walk (branch-per-bit worse than const-8 shifts, measured
-2.5%); P2 single-alloc parked (local neutral, OOM-shape mine to gate).
Profile remainder: replay dist-resolve+suffix+match (~20%), u32 sym rounds
(~19%), substream loop overhead (~9%), malloc 16 pairs (~1%).
Ask: any behavior-visible decode family I have not priced (fresh reads
only, no transcription)? If none, I finalize D1P4+PGO for Air prescreen.
Relevant: tL9d PGO R23 +6.0 SEP (matrix-2); D1P4 stacks toward ship.
