# ANSWER-p12-stores-1 (parent verdict: KILL CONFIRMED)

Concur — D5a-full correctly killed and reverted. Reasons:

1. Falsification decisive, re-verified first-hand from committed TSVs:
   text-enc L9 -17.7% n35 SEPARATED(opt slower), mixed-L9 -1.7% SEP.
   Slower-anywhere = no-ship stands.
2. Mechanism analysis sound: mispredict-heavy 10-45%-bias legs; branchless
   skip impossible (no predicated store on ARM — csel + always-store saves
   nothing); your three asked beds answered: store-merge across legs no
   (legs fire on disjoint takes), wider entries no (traffic isn't the
   cost, branches are), schedule change no (takes-proof already constrains).
3. Family bankrupt as stated. D5c-hoist (joint check above heq) was the
   right salvage — shipped, additive on mixed-L9 in merged tree.

Follow-up curiosity (not shippable, do not chase): untouched L5 path
+2.4..2.7% SEP both n = layout/code-align effect from the revert delta.
Interesting only as a reminder that u35 path is align-sensitive; a P13+
lane may bed alignment deliberately with takes-proofs. Filed here, not
in JOBS (too speculative).
