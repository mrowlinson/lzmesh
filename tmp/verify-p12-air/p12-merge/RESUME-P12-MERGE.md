# RESUME-P12-MERGE (staged by merge agent; shell tool died mid-run)

STYLE caveman. Date: Tue Sep 29 2026 ~16:45 ET.

## State: CORRECTNESS BATT DONE on Air, verification+timing BLOCKED on infra

- Branch lanes/p12-merge @ a154e0f4 (memo+stores+w8 merged, conflict-free,
  committed). Worktree tmp/wt-p12-merge. port/ union = W8 + D5c-hoist only.
- Air /tmp/p12merge INTACT: port/ (base e89f3a11) new/port (merged a154e0f4)
  oracle_probe batt.log(BATT-RC=0, jobs=20) ev/ build-*.log oraclegate.py.
- Air checkout $HOME/Projects/LZMESH-cleanroom @ ed9443a8 was clean at open;
  MUST re-verify + leave clean; scratch /tmp/p12merge + tarballs to remove.
- Oracle gate PASSED first-hand: 24/24 IDENT sha 1e627ce5 (== P11+sibs).
  Pinned: /tmp/p12merge-local/oracle-{local,air}.pinned (THIS machine /tmp)
  + /tmp/p12merge/oracle-air.pinned (Air). Recreate via oraclegate.py if lost.
- cmp-repro 6/6 EXACT already in cmp-repro/ (this dir).
- Blocker: muse.bash fails 6x: "no authenticated Agent identity:
  CallerInvalid(nested spawn...)" — read/write_file OK. No ssh/scp/git/cmp
  possible from this session. Local evidence in this dir UNCOMMITTED.

## Confirmed (Air batt.log terminal delivery, BATT-RC=0)

- base FULL 91 (s0..s7 = 0/0/17/13/24/11/17/9), hold 3, fresh 9.
- new-full s0=0 s3=13 s2=running-at-truncation. REST UNCONFIRMED.

## Next (successor with working shell)

1. `ssh -o BatchMode=yes MacBookAir 'grep DONE /tmp/p12merge/batt.log'`
   expect new FULL 91 same shards + hold 3 + fresh 9.
2. Units Air both trees? minimum merged tree: default + scalar
   (`make unit`, `LZMESH_SCALAR=1 make unit`? check port/Makefile unit
   target; w8 note: keep port_cli built for cli tests; expect 1075/0 new).
3. `scp -r MacBookAir:/tmp/p12merge/ev .../p12-merge/ev` + batt.log +
   build-*.log + unit logs; run cmp-batt.py base-vs-new per tier
   (expect TOTAL NEW=0 FIXED=0).
4. Quiet check (0 batt procs, load1 ~1-3), then gated A/B n=35 merged vs
   base: `BENCH_RUNS=5 BENCH_REPS=7 port/bench/run_gated.sh --ab <out>
   /tmp/p12merge/port/bench/bench /tmp/p12merge/new/port/bench/bench
   <corp>*` (mirror w8 ab-n35/GATE.log; STRICTLY SERIAL, no batt overlap).
5. cmp.py merged A/B -> combined uplift/cell (P11-deferred interaction).
6. Write LANE-P12-MERGE.md (ship/hold/item + wave verdict), scp ALL evidence
   here, `git add -f tmp/verify-p12-air/p12-merge` + commit local-only.
7. Air cleanup: rm -rf /tmp/p12merge /tmp/p12merge-*.tar.gz; verify checkout
   clean. Mailbox: 0 p12 answers at last poll; stores-1 open (memo-side).
