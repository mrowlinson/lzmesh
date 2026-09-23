# REFRESH5-NOTES.md — verdict refresh5 checkpoint log

Task: refresh VERDICT-DRAFT.md with M21 + R6/COMP-R6/PERFMUST-R3 +
R4-battery + u19/u20 + PARITY-BRIDGE + re-grade gates + percent +
done-def.
Wall: read_file ONLY on allowed lanes (verdict/portrepo-DECISIONS/
fuzzdec-round6/compverify-round6/perfmust-round3/fullbattery-round4/
triage/derivation/implenc-u19-u20-headers). No .c contact. No commits.
Writes: ONLY tmp/verdict/VERDICT-DRAFT.md + this file.
Lane notes: NO M22 — DECISIONS.md ends at M21 close (absent, not
skipped); u19/u20 merge-pending. COMP-VERIFY-R6 read DIRECT this
round (R5 was second-hand). u20 gaplog EXISTS (Task1+2 flushed) —
newer than triage refresh6 read (which says absent).

## Flush 1 (reads complete + header — task 1)

- DECISIONS M21 (round-9 enc-u18 + dec-u6p): enc wholesale 2353 lines
  (9 hunks u18-only +336), dec wholesale 1506 lines (12 hunks D-B2-only
  +26) after u6p FINAL Flush4; both cmp-identical, zero merge edits;
  u6o never landed (racer-O no-show). Gates: build zero-warning
  (rebuilt after EACH merge), unit 474/0 (10 baseline M20-identical
  byte-freeze + 4 m19-* 17/16/9/55), selftest OK, smoke PASS 1232/0.
  T6 SHAPE-P-SUF proof 72 COMP self-exact oracle-accepts ident 71/72
  (p31/e01 take-point style delta); boundaries p9n35 RAW / p9n36 COMP
  exactly lane-predicted (ds36 bo21 fo26, 37B = fo+11).
- FUZZDEC-R6 (M21 DUT, oracle pinned R2->R6): PASS-WITH-KNOWN-REMAINDER
  null-delta. 107,520 mutants + 2,240 valid (109,760 pairs, ~221k
  execs). Findings 425 -> 425 IDENTICAL SET (added 0 removed 0;
  both-ok 27,785 + both-refused 81,550 exact standstill). TRUNC stays
  GONE, expansion stays GONE, valid-DIFF 0, 0 crash/timeout/nondet.
  e00 REV-8 NOT closed (wrap hypothesis FALSIFIED — non-wrap, non-cap
  mechanism); ZA-417 NOT closed (set-identical R4->R5->R6, untouched by
  wrap fix). Repros R6R1/R6R2 == R5R1/R5R2 bytes (seed-stability proof).
  Campaign cannot confirm wrap-split behaviorally (no wrap-adjacent
  mutant in family — COMP-R6 forged vectors cover that axis).
- COMP-VERIFY-R6 (M21 DUT, direct read): M21 encode half CONFIRMED,
  decode half SPLIT. SHAPE-P-SUF 144/144 COMP across two families (was
  0/72-class), self 144/144, oracle-accepts 144/144, ident 143/144
  (single NONIDENT = p31/e01 take-point delta, merge T6 reproduced
  EXACTLY); boundaries + len-esc + harmonic guard hold; 0
  crashes/nondet/misses in 175 cells. Wrap spots: lit leg PASS (L1/L2
  e00 L0 both-refuse — u6p lit-FAIL CONFIRMED oracle-aligned); match
  leg DIVERGES (7 probes all escape kinds + both overflow points: port
  ACCEPTS, oracle REFUSES — pre-fix port refused and AGREED; lane
  P2/P4 prediction FALSIFIED). Clamp controls M5/M6 both-accept + M7
  both-refuse: Apple = u32-wrap then C21 refuse = pre-fix port.
  Recommendation: match FAILs on (wrapped || mc+2-overflow) like lit,
  before next fuzzdec (expect 0 wrap-class ZA flips; multi-token
  DEC_DIFF risk until fixed). 179-corpus four files byte-identical to
  R5 (zero drift; M12/U15/N35/EXP pins hold). Spec note: S4.4 needs
  wrap carve-out (evidence covers overhang 1..3+ only).
- PERFMUST-R3 (M21 DUT): parity UNCHANGED. (a) FAIL 90/288 (by-fam
  identical; port bytes 0/288 changed — u12/u15/u17/u18 fire on no
  matrix input); (b)/(c)/determ/xAP PASS unchanged; A1 identical
  census (x3); A2 PASS 0 skewed (noise). Headline: port zeros-run ENC
  ~2x slower SYSTEMATICALLY (join med 0.49 over 42 identical-27B cells,
  Apple 0.98 = not rig noise; worst 0.11) — suspect want_comp shape
  analysis on run inputs; lane-owned perf follow-up, bytes unchanged.
  Same signature: runs-1K enc s38 sub-0.5 class (0.21-0.28x); A5 WARN
  49 -> 62/576 (+13 enc-side). Zeros DEC flat (tail IMPROVED 0.008 ->
  0.021); raw DEC 15-30% framing; raw ENC VACUOUS. Extra probe 37
  cells: u18 parity 14/15 (only P31/L1 delta) xAP=xPA=15/15
  (independently confirms COMP-R6); u15 1B deltas + u12 pins reproduced;
  M12 closure holds 62881..65535 (xAP=xPA=1), >=65536 still RAW (G8);
  M12-62879/80 TENSION (in-process byte-exact says Apple REJECTS port
  27B at 62879+62880 vs M12 CLI "62880 accept both sides" — re-probe
  owed, window <=80 inputs).
- DIVERGENCE-R4: re-read, no new battery round — still the ONLY battery
  file, M16 DUT, staler (post-M16 u15/u17 + M21 u18 narrow unmeasured).
- OPEN-FIXES refresh6: 6 closed (M21-merge MERGED, u18 PROVEN, u6p
  lit-FAIL leg PROVEN, R6/COMP-R6/R3 legs ran) + R5 closures hold R6;
  3 new rows (match-FAIL P1, S4.4 carve-out spec-side, u19
  in-progress) + P1-mech-hunt re-scope + 2 folded notes (PERF-enc-2x,
  M12-tension) + u20-absent (stale — gaplog now exists). Open 18
  (0 P0; 3 P1; encoder docket 6; 0 merge-pending; 1 rerun bundle).
- REFRESH6-NOTES: P1-mech TOP over encoder volume (fresh REV divergence
  must reverse before it bakes + wrap excluded re-scopes hunt); 8
  reruns owed; staleness traps (R4 ceilings, R6-vs-COMP-R6 axes,
  forged-probe scope, (a) M21-DUT, seed-stability, M12 method tension,
  A5 enc-side).
- PARITY-BRIDGE: 0/288 explained per-fam (96 need no periodic shape,
  144 fail exact-period test, 48 L0 level-excluded; join 0/288
  confirms). Periodic line DONE — u19/u20 must NOT extend p-range/G4.
  u19 gates: fire last, r_i>=3/k>=2 cut, L0 excluded, HUF->0 fail-safe
  (large-k stays RAW correct), measure-then-gate (n24 TIER-2 equality
  KEEP), S5.9.a labels, single-pass scan after cheap fast path (R3
  §3.1 overhead). u20 gates: E2a split only (S5.4c ds=16385), budget
  region discipline, no single-block widening, G8 adjacent-distinct.
  S5 cross-check + invented-rule audit PASS.
- PROMOTE-CHECKLIST round4: 9/21 GREEN, unit 377/0 baseline — stale vs
  M21 (G5 says R4 absent, G16 says R5 owed, G17 says R3 owed — all
  since superseded; verdict re-grades independently).
- GAPLOG-u19 headers: SHAPE-R rep-chain k>=2 r_i>=3 L1/5/9; hunks 1-4
  flushed (decls, want arm u12->u15->u18->u19, seam route, ~200-line
  section); compile/freeze/COMP-rate owed. Targets E1 rep-chain
  subclass (n24 two-run r12+r12 bo=fo=14 need=25B TIER-2 equality).
  e00-E1 needs Huffman lit (out of no-H scope).
- GAPLOG-u20 headers: E2a budget-split; Task1+2 FLUSHED (sched
  [16385,32768,r2] + TEST2/TAIL13, n=22027 -> [16385,5642] 53B EXACT
  anchor; 2-block identity PROVEN-by-construction pending battery;
  3-block middle PROBABLE px1 +-6 risk). Gaplog EXISTS — triage
  refresh6 "absent" read is stale. Merge-pending (NO M22).
- Header + OVERALL rewritten (decoder ~97% with match caveat, encoder
  ~70%, NO-GO general).

## Flush 2 (gate table — task 2)

Gate count 9/21 → 9/21 GREEN (no gate fully closes — fresh match
divergence + narrow remainders + owed reruns block formal closure):
G1-G4 hold via M21 (unit now 474/0); G7/G9/G10/G13/G15 hold (+u6p
merged, u6o no-show, zero merge-pending). Partials: G5 (still only R4
file, FAIL-ENC, staler build); G6 decode-green++ WITH fresh
match-divergence caveat (R4 59,752 decode-0 + adv 180/180 + R6 valid
clean + COMP-R6 DIRECT 175/179 + M12 closed + lit-FAIL proven; open:
match-FAIL + killers + wrap-excluded P1 + M12-tension); G8 (u18
MERGED+PROVEN 143/144 + u19/u20 in flight + R3 1B-delta reproductions;
stale-high E1/E2a/E2b + seq/text + split-schedule open); G16 narrow
~92% (R6 null-delta + wrap excluded; match-FAIL + R7 + reruns owed);
G17 RED but numbers FRESH M21-DUT (+NEW enc-2x overhead item, worst
dec tail improved); G18 (A1 x3); G11/G12 (+U18/u19 sub-gaps, S4.4
carve-out); G14/G19 (+u18/u6p lanes, ~698k clean)/G20/G21 RED; wall +
iOS GO.

## Flush 3 (blockers + percent — task 3)

§2: 9-blocker list rebuilt (decoder P1 retakes #1 per triage — fresh
divergence + re-scoped hunt; encoder docket #2).
CLOSED preamble adds M21-merge, u18-PROVEN, lit-FAIL leg, R6/COMP-R6/R3
legs, R5-closures-hold-R6. New rank: 1 decoder P1 (match-FAIL + hunt),
2 encoder docket (E1/E2a/E2b + u19/u20 + PARITY-BRIDGE steer), 3 proof
bundle (match-FAIL land + fullbattery-R5 + R7 + M12 re-probe + finals),
4 killers ((b) now FRESH, COMP-R6 direct), 5 models (+U18/u19/S4.4),
6 G5+R-130, 7 perf (R3 FRESH + enc-2x NEW), 8 G19+minors (u19/u20 join
at merge), 9 G20/G21+DOCS batch.
§3: ~82% → ~84% (decoder ~98%→~97% on fresh match divergence,
encoder ~65%→~70% on u18 proven + u19/u20 in flight, verification
~72%→~78% on three legs ran + COMP direct, publish ~35%→~36%).
Basis rebuilt: M21 474/0, R6 425->425 + wrap excluded, COMP-R6 143/144
+ zero drift + 0/7 split, R3 fresh (a)/(b)/(c) + enc-2x + M12 window,
u19/u20 headers. Gate sanity 11/23 ≈ 48% lower bound → ~84% weighted.
NOT-87% guard (E1 20k, unmerged lanes, match-FAIL unlanded,
fullbattery-R5 + R7 unrun, G5, license all ~0%).

## Flush 4 (done-definition — task 4)

§4 rebuilt: boxes unchecked (re-verify on final tree), per-item (Now: …)
states. GREEN: G1-G4 (M21 474/0 baselines), G7 (+u6p merged, match-FAIL
rides G6/G16), G9, G10, G13 (+474/0 mtf suite), G15 (+audit #14). RED
PARTIAL: G6 ~85% with match caveat (was plain ~85%), G8 (u18 proven
143/144, u19/u20 added). RED: G5 (staler build), G11, G12 (+U18/u19
sub-gaps), G14, G16 NARROW ~92% (R6 leg done, match-FAIL+R7 + reruns
owed), G17 (R3 FRESH, O5 open, PM STATIC), G18 (A1 x3), G19
(+u18/u6p, ~698k clean), G20, G21. Wall+iOS GO (no new runs). Waiver
log empty.

## Flush 5 (this file — DONE)

Refresh5 COMPLETE. No new gates. No commits. Wall kept (read_file on
allowed lanes only; COMP-R6 direct this round; u19/u20 headers only;
writes to the 2 allowed files). Net: 9/21 GREEN held (+strengthened
partials, +1 fresh divergence tracked), ~82% → ~84%.
Note on "decode gates should close": decode EVIDENCE on valid cells
stays complete (R4 59,752 decode-0 + adv-0, R6 +0 rows, COMP-R6
179-corpus zero drift) and wrap is now EXCLUDED for both P1 — but M21
match-saturate is a FRESH port-accept/oracle-refuse divergence on 7/7
COMP-R6 wrap probes (pre-fix agreed) with multi-token DEC_DIFF risk.
Flipping G6/G16 now would claim clean where a known fresh divergence
sits unlanded. Close path: match-FAIL land → R7 zero-new-rows →
killer proofs → P1-mech hunt → G6/G16 GO.
Note on u20: gaplog Task1+2 EXISTS at verdict read time (sched impl
flushed, 53B EXACT anchor) — triage refresh6 "u20 absent" is stale by
a lane flush; u20 is merge-pending work, not a no-show. NO M22 in
DECISIONS — mergeround10 had not landed at read time.
Triage 18-open reconciled: 0 P0, 3 P1 (match-FAIL + REV-e00-8 +
ZA-mut-417) + encoder docket 6 + u19/u20-in-flight + rerun bundle +
models + batch-7 carry as verdict blockers 1-9.
Top risks: match-FAIL landing + R7, E1 20k-cell gap, u19/u20 merges
(+fullbattery-R5 re-census), seq/text general 0%, P1-mech hunt
(non-wrap non-cap), killers, models (+S4.4 carve-out), G5 two-build,
enc-2x overhead, re-audit, license/docs. Live-misdecode class stays
GONE on valid cells (R4+R6 valid-DIFF 0); fresh divergence is
fail-open on forged wrap vectors only, reversal is fail-closed.
