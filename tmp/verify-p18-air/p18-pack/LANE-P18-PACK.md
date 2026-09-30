# LANE-P18-PACK (p18-pack; base 26dd545a; SHIP S-ESCLAZY [SLOT PENDING])

STYLE: caveman. wall: black-box + own-source only. SECOND Air timing slot.

## 0. verdicts (numbers first) [TIMING PENDING]

- SHIP (TBD slot): S-ESCLAZY (37cdff35): lazy esc/cost/cn in
  lzmesh_h3_split; deletes upfront O(ntok) esc/cost pass + 2 mallocs
  (256KB). Bed ceiling ~0.4-0.6% tx-e09 (fill 26us + alloc traffic).
- Gates GREEN: FULL 91=91 NEW=0 FIXED=0 row-level (shards
  0/0/17/13/24/11/17/9 both sides, base sig EXACT); hold 3=3 NEW=0;
  fresh 9=9 NEW=0; units 1076/0 x4 (base/new x default/scalar);
  smoke 12/12 + smalls fail=0; oracle 24/24 IDENT sha 1e627ce5;
  builds rc=0 0 warnings (base/new/bed). Local cmp repros EXACT.
- KILL: B/M-hoist (~0.05%, inlined pure fns); twin-gate reorder
  (mlen<=3 pass 2.2% already, predictable); S-ACC2 (acc tapped:
  71449 puts, n0=0 n32=16, room 69%, unit contract bars check
  removal, ACCFUSE precedent <=0.2%); measure-gate elision (all 13
  early-outs 0/bench); sbb-fallback removal (fb=0 but fail-safe
  stays); padsim (0.0% profile).
- PARK (stands): B-G1 (16 calls nsum=69889 fail=0 pack0=0 mode2=16,
  EXACT re-verify of p17; ~0.5%, no count lever); PGO-txtL0 -1.8
  (NO-CLAIM cell, merge-lane re-measures; S-ESCLAZY PGO-neutral by
  construction); e01-arms 100% (NO-CLAIM).
- ROUTE (unowned closer territory, no p18-close lane): toks0 pass-1
  backup (:17683-17687, 640KB malloc+memcpy per f1 enc, pure waste on
  conv+mult-ok path; restores :17907/:17957/:17965 all post-fixpoint;
  lazy-backup shape needs FULL dirty-rate bed; ceil ~0.5-0.9%).

## 1. fresh profile (Air, lane-4 base, ~4k samples)

- tx-e09 self%: parse 33.4, catchup 27.6, slot_best 8.3, memset 4.8,
  i5dir 4.6, u27 4.1, split 3.3 (was 7.7: S-SPLITSKIP vindicated),
  probe 2.7, acc_put 2.7, extend 1.5, huf_emit 1.2/4.3tot,
  huf_measure 1.2/2.7tot, g1 1.1/1.6tot, h3multi 0.8/10.6tot.
- In-harness tx-e09 6.86ms (38.2 MB/s) ~= README 38.57.
- Pack-side attackable ~= 9-10% gross; structural remainder ~0.5%
  after shipped/tapped/PARK (this lane).
- Raw: prof/*.sample + prof-run.log + parse_sample.py.

## 2. beds (Air; bed==base 12/12 IDENT; 0 warnings)

- B-P18 (bed_p18_pack.py, 55 anchors, line-pinned): tx-e09 split
  1 call f1=1, nreal=iters=32083 (full run, no early exit),
  arms=690 (2.2%, 15us), litcut=spcuts=0, tokcut=smallrem=rem0=0,
  tailrem=1, lastit=0, gate=32082, blkchg=4, sea=0,0,0, yf=0,
  cut=4,0,0, taken=4; fill=26us loop=262us arms=15us total=291us.
- Measure: hm=5 ok=5, all 13 early-outs 0; alleqit=17 alleq=3
  n10=1; g1=16/69889/0/0/16; sbb=5 calls/31839B, store=31839,
  mt=31839. Emit: et=31839 hit=31839 fb=0; acc=71449
  n0=0/n4=27585/n10=43848/n32=16/nx=0/fl=11047/room=49355;
  posfail=0.
- Bed-build hygiene: timestamp-race stale-binary caught by added
  strings-guard (BED-STALE-BINARY); clean rebuild verified.
- Two bed-patch self-catches pre-run (unbraced-if EOL/PREPEND
  semantics), fixed + recompiled 0-warning before Air.

## 3. implementation (commit 37cdff35; +35/-25, 1 file)

- S-ESCLAZY: esc/cost/cn computed lazily: iter i consumes carried
  (escc,costc) iff !litcut && havec else fresh tok_esc; gate block
  computes fresh cn for pristine toks[i+1] + refreshes carry;
  tokb-cut continue (sole gate-skipping continue) voids carry.
- Proof: tok_esc pure; toks[i+1] pristine at iter i (arms cuts
  mutate toks[i] only; later iters haven't run); litcut recompute
  (S-ESC rule); i+1<n_real at gate by :15999 guard; stale carry
  never consumed (refreshed or voided every path); n_real==0
  loop-skipped as before. Upfront malloc-fail mode deleted with
  the arrays (b-fail path preserved).
- Base md5 bd69720e, new 9ec3e284. No push.

## 4. gates (Air, oracle-gated 24/24 IDENT sha 1e627ce5) [GREEN]

- FULL 91=91 NEW=0 FIXED=0 (cmp-batt.py row-level; local repro EXACT).
- Hold 3=3 NEW=0; fresh 9=9 NEW=0 (690s/chunk under shared 12-proc
  load with finder take_batt; correctness load-insensitive).
- Units 1076/0 x4 rc=0 (unit-pack.sh, AFTER batteries).
- Smoke 12/12 IDENT + smalls fail=0 (smoke-new.log).
- Local smoke pre-gate 12/12 SAME (ungated, correctness only).

## 5. timing (Air slot2; cmp.py only) [PENDING finder slot-done]

- TBD: smoke (RUNS=1 REPS=2 A/B) + SINGLE n=70 (RUNS=10 REPS=7).
- Pre: PARTIAL ACTIVE Slot2; bz idle; 0 batt/build procs Air-wide;
  oracle re-gate IDENT; pin taskpolicy-t0l0; 3x retry then UNMEASURED.

## 6. consumed / mailbox

- Consumed: LANE-P17-PACK + LANE-P17-FINDER2 + LANE-P17-CLOSE +
  LANE-P17-MERGE + LANE-P16-PACK + HINT-P17-L9TAX/LAZYIDX +
  PARTIAL-p16/17-pack + PARTIAL-p18-finder (bed-split, read-only) +
  ANSWER-p18-finder-1 (read-only, no pack route) + WINS-BACKLOG
  (P4-era; live remainder taken from P16/P17 lane reports instead).
- Filed: 0 QUESTIONs (every verdict data-closed first-hand; nothing
  blocked on Apple-behavior questions). Polled queries/answers/
  PARTIALs at open/bed/impl/gate/slot/final.
- Territory: pack/emit-side (split/huf/emit); finder owns
  parse-side + chain + probe (their plan + P17 routes).
- Claim filed 17:05Z (SECOND slot), removed at close. No push.
  Air /tmp/p18pack* + /tmp/p18pack-*.tgz removed at close.

## 7. provenance

- Base 26dd545a; branch lanes/p18-pack; code 37cdff35.
- Air: /tmp/p18pack/{port,port-new,port-bed,oracle_probe,
  prof_harness,ev,ev-hf,ab-smoke,ab-n70,...} (removed at close).
- This dir: LANE + batt/smoke/unit/slot + jobs + cmp-batt.py +
  oracle gate + bed_p18_pack.py + run_bed.sh + run_prof.sh +
  prof_harness.c + parse_sample.py + prof/ + ev/ + ev-hf/ + logs.
- Worktree incident (self-caused, repaired): redundant
  `git worktree add` hung + terminated by me, leaving stale
  index.lock, no index, 93k worktree files deleted. Verified no
  git procs, removed own lock, `git reset` regenerated index,
  restored 93k via checkout-index from HEAD; verified HEAD,
  edit (6 markers), rig intact; status 1-file; commits clean.
  Main checkout + sibling worktrees untouched.
