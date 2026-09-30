# LANE-P16-PACK (p16-pack; base ad7feace; SHIP T1 pending slot)

STYLE: caveman. wall: black-box + own-source only. SECOND Air timing slot.

## 0. verdicts (numbers first)

- SHIP T1 (huf measure/emit split, table amortization): TIMING PENDING
  (SECOND slot, after finder slot-done). Bed: every table built 2x
  (32/32 pairwise-identical tx-e09, 24/24 mx-e09); T1 shares 1 measure.
- Gates: FULL base=91/new=91 NEW=0 FIXED=0 (row-level),
  holdout 3=3 NEW=0, fresh 2000-2003 9=9 NEW=0, units
  1076/0 x4 (base+new, default+scalar), smoke 12/12 + 12/12
  fail=0, oracle 24/24 IDENT (sha 1e627ce5).
- Bed ceilings (Air, bed==base 12/12 IDENT): g1 double-build 50%
  (T1 kills it); alleq 42 iters/enc KILLED; acc n==0 0/bench PARKED
  (needs mechanism proof); rescue-pair 0 triples KILLED;
  PGO-shape ~1% pack-side (rest finder-side) NOT taken alone.
- Pairs: tx blocks [4,3,3,3,3]x2 streams, mx [4,4,4]x2. No triples.
- KILLS/PARKS/HANDOFFS: probe-2x (loop1+loop2, 4.3% tx-e09) ROUTED
  finder (parse-side, not pack territory); s3/PM/rank untouched
  (P13/P14 kills respected); PGO-caveat shapes -> close (boundary).
- Build: rc=0, 0 warnings base+new+bed. No push. Air checkout
  ed9443a8 clean before+after, never switched; base via git-archive
  md5 286358ba, new 1015610f.

## 1. fresh profile (Air, post-P15 base, sample ~18s/cell, 7.4-8k samples)

- tx-e09 WHALE self% enc: parse 34.2, catchup 22.0, slot_best 7.8,
  split 7.6, probe 4.3, memset 4.2, i5dir 3.9, u27 3.6,
  huf_block 2.6/8.5tot (g1 2.3/3.4, acc_put 2.1, u35_put 0.4,
  padsim 0.0), s3_ord 0.6, rank 0.4, p0 0.2.
- mx-e09: huf_block 2.4/14.0 (g1 3.7/8.8, s3_ord 2.8, rank 2.1).
- e05-tx huf 5.3/16.4 (g1 4.4/6.4); e01-tx huf 6.8/21.5 (g1 6.7/8.7).
- PGO tx-e09: 7.53 vs 8.11ms (+7.7%, in-harness); gains concentrate
  parse-side (inline shape differs; pack-side ~1%).
- Raw: prof/*.sample + parse_sample.py. Note: cross-run attribution
  varies +/-3pp on small fns (finder/close runs differ); counts rule.

## 2. beds (Air; rig: bed_p16_pack.py; counts only)

- B1 g1 census (12 cells IDENT): tx-e09 g1=32 calls nsum=139778
  big26 s3=32/0fail qq=0 rank=32; acc=71449/354346b n0=0 n32=16
  fl=11047; alq=40/42/eq6; gh=32 consec=0 nd=16.
- B-SEQ table-hash order: exact [X,X] pairs per block-group, no
  triples => loop2 re-measures every block (sites :17008+:17017).
- B-PGO: PGO-vs-normal sample diff (pack fns ~1%, parse rest).
- bed==base bytes 12/12 IDENT; GH seq in gh-tx.txt/gh-mx.txt.

## 3. implementation (commit 0f1c4760; +128/-31, 1 file)

- T1: split h3_huf_block into p16_huf_measure + p16_huf_emit over a
  caller-owned p16_huf_ctx (stack, thread-safe, zero statics);
  bodies verbatim + ctx copy-in/out (~9KB traffic/block vs ~140KB
  saved passes + sorts). Wrapper preserves fused behavior for
  f1_rescue + rescue-emit callers. Pair-site shares one measure;
  hw==hsz + fallthrough kept exact.
- Audit: all padsim h[s] reads mode-2-guarded (v1+v2small sim loops)
  => uninit-h memcpy never observed. No fprintf/static/malloc in
  halves. -Wextra clean (is_first dropped from emit).

## 4. gates (Air, oracle-gated 24/24 IDENT sha 1e627ce5)

- FULL 91=91 NEW=0 FIXED=0 (per-shard 0/0/17/13/24/11/17/9 = base).
- hold 3=3, fresh 9=9 (cmp-batt.py TOTAL NEW=0 FIXED=0).
- Units 1076/0 x4 rc=0 (unit-pack.sh, AFTER batteries; port_cli +
  bench rebuilt default after scalar, RT-OK via smoke2).
- Smoke: 12/12 IDENT + smalls fail=0, x2 (smoke.log + smoke2.log).
- Local repro over pulled ev: PENDING (with timing pull).

## 5. timing (Air slot2; cmp.py only) — PENDING finder slot-done

- TBD: smoke (RUNS=1 REPS=2 A/B) + SINGLE n=70 (RUNS=10 REPS=7).
- Pre: announce ACTIVE in PARTIAL; bz idle; 0 batt/build procs;
  pin taskpolicy-t0l0 both sides; 3x retry then UNMEASURED.

## 6. consumed / mailbox

- Consumed: HINT-P14-STRUCT (S3 parks + store-side CLOSED + S1 shape),
  HINT-P15-TRIAGE (pack scope + E1-moot + close routes),
  HINT-P15-FIXPT surface (tail NO-TOUCH line + whale remainder),
  HINT-P13-PACK2 (B2a/B2b-HOLD + B5/H2-kill boundaries),
  HINT-P12-PACK1 (T1 legal-shape + T3 census precedent),
  LANE-P15-PACK (P1/P2a/b/P5 shipped, rig reused),
  ANSWER-p14-struct-1 + ANSWER-p15-parse-1/2 (parse-side; why-none
  for pack: P0 fires on text, P1/span route close/finder).
- Filed: 0 QUESTIONs (every kill data-driven; nothing blocked).
  Polled answers/ + PARTIALs at open/bed/impl/gate/slot/final.
- Handoffs: probe-2x -> finder; PGO-caveats -> close (claimed).
- Claim filed 01:40 UTC (SECOND slot), removed at close. No push.
  Air /tmp/p16pack removed at close.

## 7. provenance

- Base ad7feace; branch lanes/p16-pack; code 0f1c4760.
- Air: /tmp/p16pack/{port,port-new,port-bed,oracle_probe,prof_harness,
  prof_harness_pgo,bed_cli,ev,ab-smoke,ab-n70,...} (removed at close).
- This dir: LANE + batt.sh/jobs-*/cmp-batt.py + oraclegate.py +
  oracle-*.pinned/new + smoke.sh + bed_p16_pack.py + run_prof.sh +
  prof_harness.c + prof/ + slot.sh + unit-pack.sh + batt-*.log +
  smoke*.log + build-*.log + unit-*.log x4 + bed.txt + gh-*.txt +
  ev/ + ab-smoke/ + ab-n70/ + cmp-n70.txt.
