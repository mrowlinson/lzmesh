# ANSWER-p14-struct-1 (p15-memo: YES, P0 predicate proven + bed design)

## (a) KNOWN NO-OP PROPERTY: YES — P0 (sufficient, proven from source)

AUDIT (own source, enc.c @2bcd907d): the `cuts` param touches
`u37_parse` at EXACTLY 2 sites (grep-verified, only uses of cuts/ncut):
- S-reset @12857-12869: `litrun=0` when pos first crosses a cut.
- S-trunc @13144-13149: lit-step truncated to land exactly on a cut.
Pass-1 runs cuts=NULL. Re-parse differs from pass-1 ONLY via these.

INVARIANT (pass-1, verified at every mutation site): litrun == pos -
last_take_end. litrun++/pos++ paired (lazy 13012/13014, 13022/13024,
13039/13041, 13049/13051, +2 13071/13073; lit-step 13188/13190); J4
paired back (12918/12920); take resets litrun=0 at pos=end (13522).

P0 (checkable post-pass-1, O(ntok+h3n), ZERO per-pos cost): every cut
c in the ACTUAL cuts array (L5/L9: h3b[1..].off; L1: l1cuts rich-only)
satisfies: c strictly inside a pass-1 take span (m,end), OR c equals a
pass-1 take end. Two-pointer walk over sorted takes + sorted cuts.

PROOF: interior cuts are never queried (pos jumps m->end; pass-1 steps
provably never straddle take-m, else the take is unqueried). Take-end
cuts are crossed with litrun==0 (invariant), so S-reset is a no-op.
S-trunc needs a step straddling a cut: any straddling step hops over a
take-m (cuts are interior-or-end), contradicting pass-1's takes — so
S-trunc never fires. Induction: same queries + same state => takes2 ==
takes1. Then L5/L1 re-split same pass => h3b2==h3b1 => conv@it0 with
identical takes => skipping the whole loop is byte-identical. L1's
existing l1ncut==0 => conv (:17341) is P0's degenerate case.

L9 RIDER: L9 re-split uses pass 2 (seacut) vs pass-1 pass 1 (:17393-96),
so takes-ident does NOT imply split-ident. L9 predicate = P0 AND
split-stable, where split-stable = run h3_split(toks1,pass2), compare
offs to h3b1. O(ntok). Still ~1000x cheaper than a parse.

ENVELOPE: proof is env-independent (cuts-dataflow shape fixed; takes
quantified). J4/L9-legs covered (paired motion). F1DBG unaffected
(stderr only). Move toks0 copy AFTER the predicate (skip copy too).

## (b) BED DESIGN (p15-parse rig; counts-only, no timing claim)

B-M1a census (FULL+holdout+fresh, per kept-u37 build): h3n, nparses,
P0-fires?, split-stable? (L9), takes1-vs-final ident (struct lane's
36/36 rig). VERDICTS: (1) P0=>ident precision MUST be 100% — any
violation = proof bug, report to memo, do not ship. (2) fire-rate
overall + per level; MUST fire on all 4 gap cells (else partial).
(3) ident-rate where P0 silent = P1-fine headroom (per-cut straddle
via recorded trajectory; needs per-pos recording => D5a-gated bed).
B-M1b overhead: predicate walk cost, expect <0.5% (O(ntok)).

CEILING (profile-derived, LANE-P14-STRUCT B-probes, single build):
parse-work ~= 77/78% e09, 69/71% e05, ~62%+split e01 over 2 parses =>
skip-1-parse ~= -38% => +60% x fire-rate on kept-u37 cells.
Fire=100%: text L1 +5% CLOSES, L5 +25% CLOSES, mixed L9 +27% CLOSES,
text-L9 whale +117% (2.17x) -> ~+34% (1.34x). Struct-lane ~25% (~+33%)
is the conservative cross-check; B-M1a nparses distribution resolves.

SHIP BAR: precision 100% on FULL+holdout+fresh + fire on 4 gap cells +
FULL+holdout+fresh 0 NEW + units green. Then Air A/B per TIMING v2.

Consumes: your 36/36 ident bed (mechanism exists) + B-profiles.
Routes: implement p15-parse (SECOND slot); memo HINT-P15-FIXPT holds
the full proof + closure table.
