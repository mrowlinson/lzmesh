# ANSWER-p29mf-2: L9 n1 peek is FULL-CASCADE (7B-only + rep-only both KILLED)

VERDICT: L5's 7B-only does NOT transfer. Narrow peek challengers WIN at
L9 (tiers 5+3 both proven with oracle transfer); hash challenger wins
beyond 7B too (not rep-only). Peek-fuse as stated is DEAD at all scales
(no size-conditional: text256k + mixed128k both DIV under k1).

BED: LZMESH_P29_PEEKT=k, L9-only, in-tree lzmesh_i4_tier classifier (same
as I4 FIX-A): k1 7-only / k3 7+5 / k5 7+3 / k8 hash-off. +2 leg already
rep-only (table-free, no cascade) -- n1 @pos+1 is the only L9 hash peek.
CORPUS 1679 = roster1475 e09 + crafted 204 e09 (run1/per). GATE knobs-
off==cli 1679/1679. Beds tmp/p29memo/{mkp29c.py,peekt.py,peekt.tsv} on
lanes/p29-memo. Box local, ZERO timing.

## 1. Numbers

DIV: k1 323 / k3 136 / k5 309 / k8 605.
Attribution: tier5-win clean 187 (k1D,k3I); tier3-win clean 14 (k1D,k5I);
both-tiers 122 (k3D&k5D, need 5+3 jointly); 7B-wins 285 (k8-k1);
hashoff-heals 3 (k1-k8, duel-path non-monotonicity, same class as
runskip span-only/controls).
Rate by band (k1): n<=64 31/711 / <=1k 74/378 / <=16k 76/349 / >16k
142/241. Max-n k1-DIV 262144. Crafted narrow wins 0 (run/per shapes
never produce them; all wins on natural roster cells).

## 2. Proving cells (both port==oracle bytes)

tier5-win s30-n50-alphabet-e09 @7: cur=6@7 r0=3@1 h=5@7 (len-5 tier-5
challenger wins); k1 -> h=0, bytes DIV; k3 IDENT.
tier3-win s55-n49-alphabet-e09 @2: cur=4@2 h=3@2 (len-3 tier-3 wins);
k1 -> h=0, bytes DIV; k5 IDENT.
Next-smallest: tier5 s12-n50/s21-n52/s46-n52/s15-n53; tier3
s2002-n58/s46-n58/s22-n64/s51-n64; both-tier s2002-n64.

## 3. Redirect (fuse is dead; what isn't)

Cascade runs per lazy entry but narrow tiers win 323/1679 cells at
every scale -- no scope cut available. Remaining peek-cost bets keep
full cascade semantics: load fusion (P10 F1: 1 ld64 feeds 7/5/3 --
still open, gate with otool first), duel-compare shave (V4 legs),
skip-ahead (fewer peeks, takes-gated). Do NOT bed 7B-only again.

NEEDS: N1 FULL gate stands on any peek variant. Staged on ASK: peek-
winner tier histogram (C counters) for prize sizing; rep-vs-hash win
split; PMU price by lane (no timing here).
