# LANE-R8-MEMO (resident memo: mix1neutral L5-WHY + l9new + proactive)

branch: lanes/r8-memo | base: lanes/lane-4 @22665c5d8 (rev-parse verified x2)
worktree: tmp/wt-r8-memo | style: caveman. fragments. numbers-first.
verdict: RESIDENT-DONE (bed-only; port/ ZERO-diff; answers derived).
claim: tmp/CLAIM-r8-memo.md (main; remove at land).

## 0. HEADLINE

- Q/A: diff 0 at every poll (3 polls; r8 flagships at base, 0 Q filed).
- rigs: r7memo verbatim -> tmp/r8memo (store7/duel7/sweep7/r6join),
  all gated EXACT vs r7. NEW: mki58.py i5-call census (17e+1r+1ra,
  9/9 IDENT). builds 0 warn x8.
- hard Q CLOSED-bedded (S23 L5-WHY): L5 executes ZERO E1D1D2 sites
  (S7 all-0 @L5/L9, 4 cells); sole shared touchpoint u37_best;
  .text +1096/+2024 100% inside u37_parse (53KB); E2 zero-source-
  dynamic-delta yet slower+bigger => layout QED. cold-split sketch
  (e2s1) restores parse -2484B, 6/6 byte-IDENT.
- HINTs (proactive, branch tmp/hints/): HINT-R8-L5WHY (S23) +
  HINT-R8-L9STACK (S24: i5 arms, run-hoist + h1-version + skipback
  fuse candidates, IRA-overlap warning). answers: none owed.
- port/: UNTOUCHED (by design; flag-off ident by construct).

## 1. ANSWERS (main tmp/hints/answers/; parent lands)

- none filed (0 Q). polls: P1 ~04:10 (0 r8 Q), P2 ~04:25 (0),
  P3 final (0). HINTs on branch (sec0/5). resident loop exits at
  diff 0 + no live lanes (parent relaunches when r8 Qs land).

## 2. RIGS (tmp/r8memo/; copy-only precedent, byte-gated)

- mkstore7.py (count/nb/nk/ns) + store-census7.c + sweep7.py +
  mkduel6.py + duel-census7.c + r6join.py: carried from
  lanes/r7-memo@f233c4955 (git archive, r7memo->r8memo).
  port/src/ ZERO-diff aa28097f8->22665c5d8 => anchors verbatim.
  gens: store 7e+11r, nb 1e+3r, nk 1e+2r, ns 1e+2r, duel 13e+6r.
- mki58.py (NEW, this lane) + i5-census8.c: i5 direct/span/flood/
  skipback calls+iters+arms. 17e+1r+1ra (repall runskip x3).
  2 anchor fixes (pos+3 x2 disambiguated, skipback sig range).
- layout/ scratch: enc-{base,fork,e2}.c (git show) + .o + -g .o
  + sketches enc-{fork,e2}s1.c + cli-e2s1 (regen/bytes excluded
  from commit; summaries committed).
- commit set: *.py + drivers + *-summary.txt + HINTs + LANE.
  excluded (regen): enc_*.c binaries census bins *.out *.port
  *.log *.o layout/ bytes.

## 3. GATES

- builds: base port_cli 0 warn; store/nb/nk/ns/duel/i5 0 warn x6;
  layout base/fork/e2/s1 x2 0 warn (rc 0 x5).
- bytegate8 (bench L1 e01): count==port 3/3; nb/nk/ns==port 9/9.
  out 34181/82232/27. census EXACT vs r7 (mixed 25878/10184/3836/
  1211/108/5137/38; text 43655/35609/109/976/61/34524 g0=184).
- duelgate8: 9/9 IDENT. R5/R6 EXACT vs r7 (sec: checkpoint1).
  pins 34181/32799/32708/82232/79704/79169 9/9.
- div8 (store7-count @L5/L9, NEW cells): S7 ALL-ZERO 4/4 cells;
  store/nb/nk/ns==port 16/16 IDENT. R2D pins hold.
- i58 (i5 census, NEW rig): 9/9 IDENT (3 bench x L1/L5/L9).
  L1/L5/zeros all-zero; L9 arms countable (sec5).
- sketch e2s1: 6/6 IDENT (mixed/text x L1/L5/L9 vs port_cli).
- full: NOT rerun (port/ == land bytes; land FULL stands).
- flag-off ident: port/ ZERO-diff vs 22665c5d8 => holds by construct.

## 4. L5-WHY BEDS (S23 serve; mix1neutral revival cond-a)

- divergence: S7 all-0 @L5/L9 both corpora (mxq/link/hide/k5/
  short/loss/viswin/elig0/g0-2/stv/sts/stg). div8-summary.txt.
- call-graph: u37_best sole shared touchpoint (1 parse site);
  visit x5 + catchup x1 parse-gated !i5_on (stv=0 proves dark);
  i5_catchup (L5-live) -> STOCK mx_link (fork added _ng only);
  r0 bodies L1-leg-only (fork dispatch / E2 L1-leg direct).
  fork L5 source-delta +1 br/query; E2 ZERO (same calls+count).
- static: __text +1096/+2024; u37_parse +1096/+2024 (100% of
  growth in 53KB hot fn); hunk-zone ~1224/~1204B (line-table
  approx); e2 ~820B codegen outside touched lines (reorder
  ripple). layout-summary.txt.
- sketch: e2s1 parse -2484B vs base, __text -308, 6/6 IDENT.
  revival pointer: E2-shape + cold-split. L1 prize NOT proven
  (needs Air 951 by fix lane).

## 5. PROACTIVE HINTS (branch tmp/hints/)

- HINT-R8-L5WHY (S23): sec4 + verdict + NEEDS (Air 951, PMU
  split if short, followup beds <1h: align map, cold-vs-noinline
  -vs-section sketches).
- HINT-R8-L9STACK (S24): i5 arms (flood 1.00/B king; span
  0.82-0.88/B; direct 0.21-0.25/B) + trace/tail CLOSE + run-hoist
  (337K tests, env-default-0) + h1-version (370K/730K iters,
  IRA-overlap warning) + skipback degenerate mixed-only (825c/
  835i) + MSH-distance CLOSED-pointer (r4 answer stands).
  NEEDS: l9new direction => version/deletion COPY variants.

## 6. LOG

- checkpoint1 c447a1b94: claim + rigs + bytegate + duelgate + LANE.
- final: div8 + layout + sketch + i58 + 2 HINTs + LANE close.
  worktree dirt left: binaries, enc_*.c, .o, *.out/*.port/*.log,
  bytegate8/div8/i58/duelgate8 full logs, layout/ bytes (regen).
  main dirt: CLAIM-r8-memo.md only (remove at land).
