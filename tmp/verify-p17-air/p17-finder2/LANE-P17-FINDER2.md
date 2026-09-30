# LANE-P17-FINDER2 (p17-finder2; base 38c21888; SHIP win256 ONLY)

STYLE: caveman. Wall: black-box + own-source only. FIRST Air timing slot.
Adopted lanes/p17-finder @ 08aa9616 (dead agent: stale claim removed, verified
2.5h dead: no PARTIAL, no commits since 12:08Z, Air scratch cold).

## 0. verdicts (numbers first)

- SHIP: win256 window-skip (08aa9616, 3 sites, TRIAGE F-WIN256 proof).
  GATED: FULL 91=91 0 NEW, hold 3=3, fresh 9=9, units x4 1076/0,
  12/12 IDENT, n70 textL9 +1.6% OVERLAP (lean, unseparated), 0 regressions
  in 24 cells, mixedL5 +3.1% SEPARATED-faster (non-P17 cell).
- KILL full flood-delete: B-FLOODFULL bytes IDENT (FULL 91=91 0NEW, hold
  3=3, fresh 9=9) BUT B-FLOODSHADOW div=360 FULL + 18 hold + 36 fresh
  (all L9, both sites incl cur; bench text div=0, mixed divn1=1 duel-killed).
  Gate DIVERGE=0 fails -> NO-SHIP per ANSWER-2 terms.
- KILL S-SVSKIP (flood same-value store skip): correctness gates PASSED
  (FULL 91=91 0NEW, hold/fresh, units x4, 12/12 IDENT) but n70 #1 TOXIC:
  textL9 36.50->30.08 MB/s = -17.6% SEPARATED-slower, mixedL9 -3.9%.
  Mechanism: data-dependent skip branches (h2 leg ~50/50) mispredict-storm
  the flood loop, swamping store-uop savings. Reverted (b698b10d).
- CLOSE duel (no implement) per ANSWER-1: legs already minimal, +2 envelope
  narrow but membership IS the probe (339 sound-skippable evals ~0.001ms).

## 1. beds (Air; bed==new IDENT each; oracle 24/24 IDENT 1e627ce5)

- B-FLOODFULL: port-stflood (noflood-from-base stub) vs base over FULL +
  hold + fresh: 91=91 / 3=3 / 9=9, all 0 NEW 0 FIXED (cmp-flood.txt).
- B-FLOODSHADOW (new bed, shadow_patch.py): dual big/small/sprev tables,
  flood stores omitted in shadow; slot_best wrapper compares (ret,len,dist)
  per query at cur (site1) + n1 (site2) call sites; counts q/same/occdiff/
  div + per-level/site splits; first-8 SHDIV detail. Bench: text q=64434
  div=0 occd=0; mixed q=27663 div=1 (site2 n1, live=miss sh=(1,4,1588),
  bytes IDENT = duel-killed); e05 occd=0/div=0 over 93k queries (mirror
  completeness self-check); e01 q=0 (MX chains, no slot_best). FULL:
  div=360 (s0:38 s1:48 s2:32 s3:12 s4:74 s5:52 s6:82 s7:22), hold 18,
  fresh 36; s7 split all-L9 (div1=div5=0), divcur=16 divn1=6, same-len
  diff-dist shape (e.g. live=(1,3,18) sh=(1,3,1675)); findings match base
  every chunk (bed bytes intact). NOTE: ev-shadow/ detail logs deleted on
  Air before pull (my error); chunk div totals preserved in batt-shadow.log
  + s7/SHDIV splits quoted here from first-hand inspection.
- Bed hygiene: 0 build warnings; 12/12 IDENT no-env + env IDENT both bench
  cells; two bed-only bugs caught by warnings/review before any verdict
  (braceless-if mirror association, else-chain site tag).

## 2. implementation (1 file, 2 commits + revert)

- 08aa9616 win256 (adopted): skip clear+mark+walk + early return when
  gap<=256 (step is 1 while (v-ins)<256, no else-leg fires; vis pure
  scratch; m<ins underflow fails open to stock). 3 sites.
- 82325b7a S-SVSKIP (KILLED): skip flood store iff cur==i (h3/h2/h1 legs);
  proof: skipped store writes its own value (tables identical), qlink
  prev_record no-op by own guard, traces preserved. Proof held (bytes
  IDENT everywhere) but PERF toxic (see S0). Reverted by b698b10d; HEAD
  tree == 08aa9616 (empty diff).
- Shipped-to-Air md5s: base e8d04533, win256 522064be, combined ed0234c4.

## 3. gates (Air; ship tree win256-only b698b10d==08aa9616 tree)

- FULL 91=91 0 NEW (cmp-win256.txt; local repro EXACT), hold 3=3, fresh 9=9.
- Units x4 1076/0 (base/new x default/scalar; unit-f2c.log).
- 12/12 bench IDENT (WIN256_IDENT12=12, batt-f2win2.log head).
- Smoke PASS + oracle re-gate IDENT pre-slot.

## 4. timing (Air FIRST slot; cmp.py only; MB/s, higher=better)

- n70 #1 (combined win256+svskip, KILLED): textL9 -17.6% SEP-slower,
  mixedL9 -3.9% SEP-slower, mixedL1 +3.6%/L5 +4.0% SEP-faster. TSVs deleted
  before pull (my error); numbers quoted from first-hand cmp output.
- n70 #2 (win256-only, SHIP): 1 SEP (mixedL5 +3.1% faster), 23 OVERLAP,
  0 slower. textL9 +1.6% OVERLAP (36.41->37.00). Full TSVs in ab-n70/ +
  cmp-n70-win256.txt. All run gates PASS (load1 2.68-2.82, pin t0l0).
  Backblaze paused by parent mid-slot (was active at re-ACTIVE).

## 5. consumed / mailbox

- Consumed: ANSWER-p17-finder-1 (CLOSE-duel, no dig) + ANSWER-p17-finder-2
  (flood-delete gated: ran B-FLOODFULL + B-FLOODSHADOW, killed on div=360;
  S-SVSKIP fallback tried + killed on perf) + HINT-P17-L9TAX/LAZYIDX +
  QUESTION-p17-finder-1/2 + stub/bed17 exhibits (lanes/p17-finder).
- Filed: 0 QUESTIONs (every verdict data-closed first-hand; nothing blocked
  on Apple-behavior questions).
- Evidence: tmp/verify-p17-air/p17-finder2/ (ev/, ev-flood/, ab-n70/,
  ab-smoke/, logs, cmp outputs, jobs files, shadow_patch.py, shadow_batt.sh,
  shadow_wrap.sh, cmp-flood.py, cmp-batt.py). rig scripts committed.

## 6. handoff

- Merge: win256 (08aa9616 tree) is small, gated, timing-clean; takes the
  finder P17 cell from "stalled" to a +1.6%-lean ship. Flood volume remains
  THE whale (14.7% ceiling) but full-delete is now PROVEN unsafe at decision
  level (360 FULL divs incl. cur-site, take-inert only by duel luck);
  future wave needs take-level shadow or duel-aware characterization, NOT
  re-bedding of bytes-IDENT.
- Pack slot2: rail RELEASED (PARTIAL DONE 16:20Z); pack may proceed.
