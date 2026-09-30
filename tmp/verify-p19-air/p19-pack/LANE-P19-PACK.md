# LANE-P19-PACK (p19-pack; base 332615fa; NO-SHIP)

STYLE: caveman. wall: black-box + own-source only. Effective-first/only Air timing slot (red yielded).

## 0. verdicts (numbers first)

- NO-SHIP. Target cell text enc L9 Apple +5.0% SEPARATED stands.
- KILL S-T0LAZY (c4e07a74, md5 ded17c70): n70 0 SEPARATED / 24 OVERLAP
  (10/10 PASS, load 1.31-1.36, base medians == README); L9 -0.1% OVERLAP.
  Ceiling (+0.5% memcpy+mmap) unrealized. Neutral + 106 lines = not shippable.
- KILL S-ESCLAZY 2nd time (3a6c1c17 over T0, md5 a1ea2398; line-identical
  to p18 37cdff35): marginal-negative on T0 tree (direct T0-vs-combo smoke:
  L9 -0.5% SEP-, L5 -0.7% SEP-, L1 -1.0% SEP-), reproducing p18 slot3
  (L5 -1.3% SEP n=70 vs spanhoist). Slower on spanhoist AND spanhoist+T0:
  true negative interaction with spanhoist, not measurement error. Combo
  never n70'd (killed at selection). PERMANENT CLOSE recommended: two
  independent SEP-slower readings; ceiling (~0.5%) below noise+interaction.
- Gates GREEN both trees (all meaningful: fresh binaries, compile-line
  asserted): FULL 91=91 NEW=0 FIXED=0, hold 3=3 0/0, fresh 9=9 0/0;
  units 1076/0 x2 each (+base x4); smoke 12/12+smalls fail=0;
  oracle 24/24 IDENT sha 1e627ce5 (init + slot re-gate).
- Bed B-TOKS0 (132 cells bed==base): sg restores 71/71 noop, fs/rb 0 fires,
  sp1d=4/93 (all multi). Proof (sole mutation arms-cut + adjacent spcuts++)
  stands; timing says the saved work is unmeasurable.
- PGO: no source ships => PGO numbers stand (no re-measure owed).
- Route to parent/P20: ANSWER-p19-red-1 A1 B-PARSESELF (parse-self 34.4%
  timer-split; ownerless since red exit). Pack-side structural remainder
  ~0 after this lane (split/emit tapped: T0 neutral, ESC closed, G1 PARKed
  no-lever, acc tapped, measure-gates 0-fire per p18).

## 1. fresh profile (Air, 332615fa, ~3.9k samples/cell)

- tx-e09 self%: parse 34.0, catchup 26.3, slot_best 8.8, memset 5.2,
  u27 4.3, i5dir 3.9, split 3.4, probe 2.8, acc_put 2.5, extend 2.0,
  g1 1.3/1.9tot, huf_emit 1.1/3.9tot, huf_measure 1.0/3.0tot,
  h3multi 1.0/10.8tot. In-harness 38.7 MB/s (~= README 39.75).
- ~= p18 shape (spanhoist moved ~1%: split 3.3->3.4 self). mx-e09 +
  tx-e05 parsed too (see prof/). Red's independent profile agrees
  (34.4/25.1/9.1/5.0/4.1).
- Raw: prof/*.sample + prof-run.log (parse via p18 parse_sample.py).

## 2. beds (Air; bed==base 132/132 IDENT; 0 warnings)

- B-TOKS0 + B-ESCREFILL (bed_p19_pack.py, 12 string-anchored edits;
  local syntax 0-warn pre-ship): 12 bench cells + 120 synth
  (textlike/alphabet/sparse/zeros x 64/1k/16k/64k/256k x s1/s2 x e01/e05/e09).
- toks0: f1 fires 93 (L1 28/L5 33/L9 32); bkB=4.3MB bkns=349us;
  h3n1=71 h3nm=22; fx=22 reparse=10 conv=22 nonconv=0; fs=0 rb=0
  (h3need=22/22); sg=71/71 NOOP (7.3KB); sp1d=4 sp1c=89; pred=6 prec=16.
  tx-e09: bkB=640KB bkns=25us, reparse=0 (p0skip), h3need=1, 0 restores.
- escfill (vs new tree): ef=105 nsum=369904 ns=525us; tx-e09 n=32083
  ns=37us (fill cost intact post-spanhoist; neutral result is timing, not bed).
- Bed binary proven fresh (compile line + BED-P19 strings guard + live output).

## 3. implementation

- c4e07a74 S-T0LAZY (+106/-11, 1 file): malloc stays pre-split (OOM->f1=0
  preserved); memcpy deferred post-split iff (!conv || mutated); split gains
  cutlog out-param (pass-1 site only, NULL x3 elsewhere; malloc-on-first-cut);
  restores = memcpy+repair; sg path repair-only; rb guarded by t0have.
  Proof: sole mutation `toks[i].litrun -=` + adjacent spcuts++; h3_multi
  const (no toks writes); conv monotonic 1->0 intra-iter only; 6/6 exits
  free log+toks0 (audited). md5 ded17c70.
- 3a6c1c17 S-ESCLAZY over T0 (+35/-25): line-identical to 37cdff35
  (verified by sorted-diff); done/fail hunks hand-placed around cutlog
  lines (only overlap). md5 a1ea2398.
- No push. Branch lanes/p19-pack.

## 4. gates (Air, oracle-gated 24/24 IDENT sha 1e627ce5)

- FULL: combo 91=91 0/0 + T0 91=91 0/0 (cmp-batt.py row-level; base
  per-shard 0/0/17/13/24/11/17/9 EXACT p18 match).
- Hold 3=3 0/0 + fresh 9=9 0/0, both trees.
- Units 1076/0: base x2 (default+scalar, twice) + combo x2 + T0 x2.
- Smoke 12/12 IDENT + smalls fail=0, both trees (fresh binaries).
- Stale-build audit (post red STALE-WARN): every shipped binary traced
  to a compile line (initial combo build was stale 0-line => rebuilt
  clean + re-smoked + re-united; T0/bed/base fresh first time).
  Rail incident: red's box-wide pkill 18:04 EDT killed my 8 new-shards
  (rc=143) + their own chains; base findings survived; new-only rerun clean.

## 5. timing (Air effective-first slot; cmp.py only)

- Pre: SLOT-ACTIVE posted; 0 batt/build procs; bz idle (0.1%); oracle
  re-gate IDENT; pin taskpolicy-t0l0; 0 refusals (all exits 0).
- 3 selection smokes (RUNS=1 REPS=2, AB base-then-new per run):
  T0-vs-base (8SEP/16OVER; L9 -0.0 OVER, L1 +1.3 SEP+, L5 +0.4 SEP+);
  combo-vs-base (16SEP/8OVER; broad SEP- incl impossible dec cells =>
  drift-inflated); direct T0-vs-combo (13SEP/11OVER; enc L9/L5/L1
  -0.5/-0.7/-1.0 SEP-, L0 +3.7 SEP+, dec neutral+ => ESCLAZY marginal-neg).
- SINGLE n70 (RUNS=10 REPS=7) base-vs-T0: 0 SEPARATED, 24 OVERLAP
  (cmp-n70-t0.txt; local repro EXACT from TSVs). Target L9 -0.1% OVERLAP.
- Verdict: NO-CLAIM. Nothing ships.

## 6. consumed / mailbox

- Consumed: LANE-P18-PACK + PARTIAL-p18-pack/finder/verify + slot2 cmp-n70
  (freshness-audited: 1 compile line each => p18 neutral was REAL, not
  tautology) + WINS-BACKLOG (P4 remainder: e00/e05/dec items, none L9-enc;
  live remainder from P16/P17/P18 lane reports) + ANSWER-p19-red-1
  (A1 ownerless => P20 route, §0) + red STALE-WARN (audited mine, §4).
- Filed: 0 QUESTIONs (pack-side verdicts all data-closed first-hand).
  Polled answers/ at open/bed/impl/gate/slot/close + red Q1 arrival.
- Territory: split/f1/emit + esclazy-interaction (mine) vs REDBRANCH
  (red, exited NO-SHIP). No double-beds (red profile cited, not rerun).
- Claim filed 21:16Z (second), slot-done 23:05Z (effective-first after
  red yield), removed at close. Air /tmp/p19pack* removed at close;
  Air checkout @ed9443a8 untouched (verified clean). No push.

## 7. provenance

- Base 332615fa; branch lanes/p19-pack; code c4e07a74 (T0) + 3a6c1c17 (combo).
- Air: /tmp/p19pack/{port,port-new,port-combo,port-bed,oracle_probe,
  prof_harness,ev-combo,ev-t0,ab-smoke-*,ab-n70-*,...} (removed at close).
- This dir: LANE + prof/ + bed19.txt + bed/run/unit/slot scripts +
  builds + smokes + units + oracle pin/gate + FULL/HF logs + jobs +
  slot/ (4 ab-dirs + 4 cmp-txt; n70 repro EXACT).
