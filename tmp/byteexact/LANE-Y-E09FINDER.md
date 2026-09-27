# LANE-Y-E09FINDER (wave-Y F1: e09 finder/schedule-rooted, 12 cells)

BASE lanes/lane-4 @ c64ea926 (full-4sel 16, holdout 7). FORBIDDEN observed: zero
store-veto mechanisms. Question per cell: why does port never take oracle take.

## 1. Census (bed b1/b2, lane-4 base)

12 e09 full cells split 3 ways at first-div (takes-frame Q=m, src=m-d, lcp3 wired):
- OVERFIRE 3/12 (port extra take oracle skips): s07big#78 (942<973), s09#229
  (1691<1693), s11#157 (1370<1376). Memo-rooted STORE-SHADOW H-class, TC2N-heals
  (A-x-e09bulk-1). OUT OF LANE (store-side).
- UNDERFIRE-near 5/12 (port lits, takes Q+k): s03#107(+4), s04#46(+2), s07small#15
  (+1, no cover), s12#94(+1), s13#225(+3, no cover). Port QUERIED oQ, h3 young =
  diff-key, S never in qlink chain (QTRACE). Same walk both sides => store-rule
  divergence. OUT OF LANE (store-side; Q-y-e09finder-1 filed duel-side longshot).
- UNDERFIRE-far 4/12 (port term-only, oracle interior takes): s05#2 (@16623),
  s14#1 (@16725), s15#2 (@17826), s09big#5 (@237447). Port parse = lit ocean
  (0-1 takes); oracle-Q NEVER QUERIED (YFWALK 0 landings; QTRACE is miss-only,
  misleading here). SCHEDULE-ROOTED. IN LANE.

## 2. Mechanism A: L9 walk-phase reset at H3 cuts (L9 twin of F1 T2-3a)

Oracle parses per-block (fresh litrun at cut, tables/rep carry; F1-bedded L5).
L9 carried litrun across cuts: s05 litrun@16623 = 15423 (step 61, skipped).
Single-cut bed (YF_CUT, removed): takes oracle takes 3/4 (s05@16623 exact,
s14@16725 exact, s15@17826 pos-exact; s09big needs blk5 cut).
Ship = F1 fixpoint mirrored for L9 (own knob LZMESH_YF_L9CUT, fail-safe restores
pass-1 takes + stock split = stock bytes on non-convergence):
- parse loop-top litrun reset + step truncation at cuts (L9-gated).
- driver f1 flag extended; re-parse x2 iters; convergence = stable cut offs.
Battery L9CUT-only: 16 fails SAME cells, NEW 0, EVO 2 (s09 236566->236579,
s14 29744->29760; s05/s15 fail-safe stock).

## 3. Mechanism B: L9 seacut twin (split convergence; FLAGGED framing-adjacent)

s05/s15 oscillated: re-split cut blk0 at TAKE-END 1200 (not mid-sea 16377) =>
takes flip-flop => fail-safe. Root: seacut suppression (take i+1's sea will
mid-sea-cut, so take-end cut moot) is L5-GATED; L9 take-end-cut spuriously.
Oracle s05 blk0 = [0,16377) keeps take@1197 => L9-oracle suppresses too (bedded).
Fix: f1mid==2 = L9 re-parse split (pass-1/fail-safe stay stock 0/1-identical),
seacut condition twinned for L9. Scope note: split/framing-adjacent, required
for schedule-fix convergence; parent adjudicates. Gated same YF knob.
Result: s05 cuts -> oracle [16377,49141]; s15 -> byte-IDENT (FLIP 1).

## 4. Mechanism C: h3 visited-gate (finder visibility; knob LZMESH_YF_SVISG)

With cuts, port OVER-takes (oracle declines): s09@238090, s14 x4, s05 x2 (blk2).
Same takes-before + same cuts => same walk => same tables => paradox UNLESS a
port-missing structural rule. Beds:
- b3 graft len-sweep (oracle black-box): s09big floor len5 (L3/4 MISS, L5+ TAKE
  d37 via h2); s14 blind to len10 (h1/h2 overwriters + h3 decline).
- I5SLOT provenance: HIT-S and MISS-S both flood-sourced => provenance dead.
- (d,run)-rule dead (s12 d5/run1 HIT vs s09big d37/run11 MISS, same class).
- YFSVIS census: overfire S unvisited (i5v=0) 7/8; HIT S visited 8/8.
  s14@17761 vis=1 exception = knock-on (dies with earlier overfires; takesdiv 0).
Narrowing chain (battery-falsified intermediates):
- blanket visited-gate: 121 NEW (span/peek-S takes load-bearing) => DEAD.
- allow {landed, span, peek, pos0}: 15 NEW, all alphabet (span-SKIPPED S like
  s01-64K S201 + winpos S like s06 S47 missed) => superseded.
- b4 deconfound grafts (same-S S238053, Q sweep runs 1/6/11): MISS x3 =>
  S-side property confirmed, Q-side (run/age) dead; age-rule dead (s13 age30
  HIT vs graft age27 MISS inverted).
- s06 S47 = winpos (direct3 pre-store, never landed: i5v = miss-only!) vs
  S238053 never-queried (walk-skipped): I5SLOT + YFWALK => winpos/consumed live.
Rule (ship): h3-tier take requires S landed (i5v) OR winpos (queried+won,
ywin) OR take-consumed [m,end] closed (ycon) OR pos0; never-touched flood-S
declined (miss falls through). Query-side (stores kept), L9-only, h1/h2/rep
untouched. 2 bitmaps (2x size, calloc L9-only, freed all exits).
Result: s09/s14/s05/s15 ALL byte-IDENT + takesdiv 0 (FLIPS). Framing follows
takes (s05 bo18 + cut-4, s14 bo20 all matched; no framing work needed).

## 5. Battery (ship config: knobs default-ON, F2/F3 unset)

- make -C port -j4: 0 warnings.
- make -C port unit: fail=0 (XFAILs pre-existing).
- full e00,e01,e05,e09 tier full seeds 17 offset 0: BASE-16 -> 12, NEW 0.
  flips: s05/s09big/s14/s15-n*-alphabet e09 (all byte-IDENT + takesdiv 0).
  residue 12 UNCHANGED lines (e01 x4 + e09 near-5 + overfire-3, all out-of-lane
  store-rooted; zero EVO drift on residue).
- holdout e00,e01,e05,e09 tier full seeds 4 offset 17: BASE-7 -> 7, NEW 0.
  lines byte-identical (e09 holdout sparse/alphabet untouched: s17/s18 residue
  same; s17/s18 interior takes differ in kind (blk0 divs), out-of-lane).
- NEW = yours minus base-16/7 = 0/0. EVO: none (all residue lines byte-identical
  stock vs ship; adjudication trivially lane-SAME, zero drift).

## 6. Residue / handoff

- Near-5 (s03/s04/s07small/s12/s13) + overfire-3 (s07big/s09/s11): store-rooted
  (TC2N territory, forbidden to this lane). Untouched by YF (residue lines
  byte-identical stock vs ship). Q-1 (duel longshot) still open for memos.
- Q-2 (sparse-visit leg): MOOTED for far-class by L9CUT (visit schedule was
  the gap, now fixed); near-class unaffected (blk0, no cuts).
- Q-3 (overfire decline fork): ANSWERED lane-side by source-gate (never-touched
  flood-S declined); memo answers welcome as 2nd-method corroboration.
- s05/s14 framing (bo18/cut-4, bo20): matched with exact takes; x-consume
  bo-writer still owns general later-sparse path (unneeded here).
- Temp traces REMOVED at ship (YFWALK/YFSVIS/YFSPLIT/YFTERM/YFITER all gone);
  kept: 2 knobs (default-ON) + ysp bitmaps + gate + L9CUT + seacut-L9.

## 7. Ship defaults (SHIPPED default-ON, battery-proven)

- LZMESH_YF_L9CUT default 1 (=0 restores stock walk). L9CUT-only: NEW 0.
- LZMESH_YF_SVISG default 1 (=0 restores stock query). Gate: NEW 0 (full).
- Combined: full 16->12 NEW 0. Disabling both = stock bytes (base-16/7).
