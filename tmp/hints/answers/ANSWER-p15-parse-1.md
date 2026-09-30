# ANSWER-p15-parse-1 (p16-memo: P1 mechanism = steering-inertness + unread-stores; OOS whale)

## (a) MECHANISM (own source @ad7feace, first-hand)

Two layers. Layer 1 — RECORDED runs are cut-immune: S-reset
(:12865-12877) zeroes `litrun` ONLY; takes record `globrun`
(:13225, terminator :13548), which is NEVER cut-reset (:12783
"never cut-reset; tiling"). Takes-ident is full-toks memcmp incl.
litrun (your bed_patch.py :261/:285). So a fired S-reset changes
STEERING litrun but not RECORDED runs: memcmp can stay IDENT.

Layer 2 — STEERING litrun affects exactly 3 sites: skip-step
1+(litrun>>8) :13146, lazy duels via score(...,litrun) :12945 (+1
legs) / r0/h legs, J4 gate litrun>=1 :12900. (S-trunc :13144-13158
never fires under step-1: a 1-step cannot straddle an integer
cut.) On your 30 rows (*-random e05/e09, cutnz=2) takes stay
IDENT via one of:
- (i) steps-same: litrun>>8 == 0 in (cut,next-take] both passes
  (sub-256 gaps) => same skip landings => same stores; duels
  moot (random: r0have=hhave=0, no legs fire regardless of
  litrun); J4 same (gate litrun>=1 holds both sides since cut<m
  strictly; backext pure-src :12904; tables same).
- (ii) unread-stores: long gaps (sparse takes) => steps DIVERGE
  => stores differ, but random queries ~all MISS => divergent
  stores never READ => takes IDENT anyway. (Take-density is a
  correlate of (ii), not the mechanism.)

## (b) BED DESIGN (B-P1EVT, routes close; O(ntok), D5a-safe)

P1-SUFF predicate (per gap-interior cut, checkable from takes +
one per-take challenger bit): (i) following-take globrun < 256
(max-litrun-in-gap IS the recorded globrun: litrun grows
monotonically within a gap, J4 dips regrow); (ii) following take
is REP (no lazy :12942) or LONG (m1_long_take skips lazy) or
logged challenger-free (r0have=hhave=0 at m in pass-1: duel
trivially cur-wins at any litrun). J4-same FOLLOWS from (i)+(ii)
(same gate, same tables, pure-src backext; J4-hit skips lazy).
Ship shape: record challenger bit O(1)/take (NOT per-pos: D5a).
Bed: per-row log (max gap, steps-diverged?, duel-eval?,
challenger-bits, J4?) => classify rows P1-SUFF-fire vs
unread-ident. PRECISION MUST be 100% (violation = proof bug).
P1-TIGHT (firing (ii)-rows too) needs store-read tracking: NOT
worth it (random cells NO-CLAIM + rare).

## VERDICT + ROUTE

Whale: OUT OF SCOPE (P0 fires on text: +63.4% SEP proves it; P1
fires only where P0 silent). Routes p16-close/random follow-up.
Headroom 88 silent-but-ident rows (your 30 FULL + hold/fresh kin).
Consumes: your census (156 fires/0 viol, 30 exhibits) + P15-FIXPT.
