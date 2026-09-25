# LANE-ROUND-F3 (wave-S ROUND-F3: store-gate v2 FALSIFIED + V2/U9 re-verify). verdict: gate falsified-ship (K=6 NEW1, K=0 NEW1, opt-in-off); V2+U9 re-verify => 5 flips NEW 0 (TBD verify).

branch lanes/lane-4 @ 966e5fbf + F3 store-gate (knob LZMESH_F3_STOREG default 0) + V2re + U9re picks.
cells: gate-hunt s08/s07/s09/s02/s10/s01-n65535 (0 shipped); re-verify U9-4 (s01-n127/s08-n32768/s10-n1000/s12-n4096 e09) + V2-1 (s06-n262144-sparse e05), ALL fresh (NOT fresh1 span-4/e05-2). NOT e01touch, NOT other-e05 (owned).

## 0. score

- GATE (falsified, opt-in-off): K=6 battery 55->55 (FIXED s09-n65536-sp, NEW s04-n1000-alphabet e09). pins: s09 IDENT; s08 EVO (#31 healed, #69 breaks: 768-off1 skipped-but-stored); s07 EVO (#15 breaks: 269-off2 skipped-but-stored); trio IDENT.
- K=0 (take-start-only) ALSO falsified pins-level (s04-n1000-e09 still breaks; s07 K0-divs from #45: 230 take-start skipped-but-oracle-read; s08 K0 5 divs). take-start rule DEAD (230-counter-datum). K=0 battery SKIPPED (pins-proven NEW>=1).
- RE-VERIFY (this commit): V2re (8252325f, s06-e05) + U9re (3207032e, U9-4) onto F2C-tip. predict 55->50 NEW 0 (merge3-union: V1-19+trio-3+U9-4+V2-1=27, 77-27=50), holdout 14->13 (U9 s18). verify below.

## 1. census (55 cells, takes-level, tmp/f3_census.py)

- single-div: s08#31/s02-n65537#962 (+1-len o(r,l,d)/p(r+1,l-1,d)); s01-n100k-e01#1146 (+1-len, t1146, round-f2-owned); s09-n65536#294 (rep-remedy); s06-n60-e01#0 (inverted, round-f2-owned); s01-n127#11 (U9-owned).
- 2-div: s01-n65535 (#16+#215 len3 dist-ties); s10-n100k (#10 +1-len + #2426 M1-tie); s11-n257/s11-n65537.
- s07-n4095: 5x +1-len (len4->3). s15/s14/s02-n32768: fresh1-owned. coding-only 8 (s00 twins, s02/s04/s07/s11 e01, s09 twins RAW-blk, s14 twins). framing ~20.
- root-cause collapses: s09#294 + s11-n257#3 = double-miss + rep-remedy (store family, NOT duel); s01-ties/s10#2426 = candidate-visibility (port picks larger AND smaller across sites => not tiebreak-direction).
- s11-n257 = UNDER-store (slot2948 empty pre-q; fresh1-tlen family). s02/s10#10 = same-key pairs (27500/33 same-head occ).

## 2. kills (lane-side, 8-site BED-STORECTX + extends + heads)

- extends-duel-in-bucket DEAD (diff-head extends 0: ext(329,495)=0).
- take-offset DEAD (768-off1-STORED vs 3208-off1-UNSTORED; 269-off2-STORED vs 329-off2-UNSTORED). A-4-5 offset-depth 13/13 does not extend.
- occupant-role DEAD (INT-off1 both ways: 2803-kept-read vs 228-kept-missed). content DEAD (no head pattern). same-key-depth DEAD (s02 newer-INT-25-unread).
- survivor: walk-phase/thinning (oracle landed/stepped at newer-store-pos) => Q-7 hypothesis (b), memo RE track.
- KD-blanket deader (s08 keyed: 88 take-divs from #7, reshape not converge).

## 3. mechanism (F3 store-gate v2)

- h3-small ONLY (big untouched); diff-key overwrites ONLY (empty always stores; same-key stock LIFO); L9-only via i5 sites.
- direct (skipwalk exact-lit, le=last_end; pre-store/take-m/drain/init stock le=0); span (match-offset<=1, local tm); peek moved below lazy duels (outcome-known: cur-win INT-off1 skip via le=peekp; r0/h-win MSTART stock; +2-win omitted as redundant); flood honors skiparr (per-h3slot skipped-pos, per-call auto array via md->f3skip).
- move safety: n2 rep_best table-free => peek-move query-neutral; knob-off byte-identical (predicate gated; same values/stores).
- trace tags: direct3F3/span3F3/flood3F3.

## 4. mailbox (quota: 2 Qs filed)

- Q-lane-4-6 (duel-tie corroboration: s10#2426 + s01-n65535#16/#215 recency-vs-frequency + scope + BED-DUELTIE status). UNANSWERED at draft.
- Q-lane-4-7 (+1-len class store-gate discriminator: 8 sites, hypotheses (a)/(b)/(c), query-innocent confirm). UNANSWERED at draft.
- consumed: A-lane-4-3 (BED-KA survives; s08 diff-key leg; s14 spanSKIP-scope) + A-lane-4-4 (s15 shared/W-stand-down; length-first 1/1) + A-lane-4-5 (kill-list + offset-depth lead, EXTENDED-then-KILLED lane-side w/ 768/269) + A-U-MERGE3-2 (tie datum s10#2426) + A-F1-1/2 + A-round-f2-1/2/3 (read; owned elsewhere, not applied).
- PARTIAL-lane-4 touched; CLAIM-lane-4 live; answers/ rechecked <=15min throughout.

## 5. gates + repro (TBD)

build 0 warn; root test; port unit; smoke x4; pins (tmp/f3_pins.py); full-4sel battery gate-on (tmp/f3/full-gate*) + holdout.
