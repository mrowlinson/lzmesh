# PARTIAL-r27-r27-flex8 (STAGED-COMPLETE, 14 commits tip cd2b7e2ec; run needs TAIL call — re-staff tail)

lane: r27-flex8 | branch: lanes/r27-r27-flex8 | worktree: $NVME/wt-r27-r27-flex8
base: 2b7238fd4 | filed: 2026-10-05T10:2xZ | claims REMOVED at wrap (free for re-staff).

## why PARTIAL not DONE

- chain FINAL (TAIL-r27-flex8-1): tipbase -> tL5d-units -> flex4 #2 -> flex8 TAIL.
  call hours out (tL5d on tip-d77 at wrap). session ending; everything runnable
  is staged+committed+bus-logged. successor = relaunch or flex5-reactivate.

## DONE (committed, 14 commits, tip cd2b7e2ec — verify: git log --oneline lanes/r27-r27-flex8)

- port/bench/air/r27flex8/batch-tiers.sh + merge_shards.py (md5 553bf198):
  r26ref-backup+failfast (cleanwipe fix), vectors/corpus preflight,
  pins (enc/dec/cli/merge), oracle-gate 24/24 (pin 1e627ce5), builds
  warn0+bins-differ+streams-identical, ./port_cli re-plant + full FORMIN-1
  unit bar on-box (rc0+SKIP0+^FAIL0+failN0+X6/X6+50/50 x2 modes), smoke
  1232/0 x2 gate, gate 0-NEW + cell counts (3008/3008/12784/57904),
  forensics IDENT-to-R26 + DIV-ladder. sh -n OK every commit.
- probes (local, ZERO Air): pins 4/4 match, battery selftest OK (1232),
  merge dry-run exact 6768/1/max200.2/vectors-2/2, gate-shape probes vs
  flex1 banked log (skip=1 trips, 0/6/6 pass; failN tight pattern 0+2/2).
- Q/A 2/2 FORMIN diff 0 (units bar SET + crash bar SET). drops x5:
  cleanwipe1, sibscan1 (NEG), vecship1 (flex4 save#1), cliskip1 (canon
  stands; flex4 save#2), tl5dunits1 (tL5d (f) VOID; owned+rerun queued).
- LANE-R27-FLEX8 (sec10 wrap) + all drops/Qs committed on lane (-f).

## LEFT: successor recipe (at TAIL call from dispatcher, post-flex4 STOP)

1. Adopt: new lane claim (or overwrite CLAIM-r27-r27-flex8.md); read LANE +
   this PARTIAL + TAIL-r27-flex8-1 + FORMINs (inbox already drained to ACKs).
2. Claim-poll: submit ONLY when tmp/CLAIM-air-slot.md ABSENT (re-check!);
   sleep jitter 0-180s; caps --mem 4G --cpus 2; oracle cite 1e627ce5
   (in-script gate HALTs on miss; matrix proved sha on box 07:19Z).
3. From worktree $NVME/wt-r27-r27-flex8 (branch lanes/r27-r27-flex8):
   `easy-ssh --remote batch push`
   then explicit vectors ship (ignore-excluded!): `rsync -a
   port/tests/unit/vectors/ <remote-batch-job>/port/tests/unit/vectors/`
   + remote `ls` verify (26 files, manifest b3ffd167) BEFORE submit.
   then ONE submit: `easy-ssh --remote batch submit --mem 4G --cpus 2
   "sh port/bench/air/r27flex8/batch-tiers.sh"` (run from port/).
4. Run ~6-9h capped serial. On completion: pull results/ + r27matrix-logs/;
   pull-verify bar: units rc0 + 1083/1076 BOTH modes + SKIP=0 +
   ^FAIL=0 + failN=0 + X6/X6 + scalar 50/50 -D + WHAT-list banked +
   bins-differ + streams-identical; smoke 1232/0 x2; gate 0-NEW x4 +
   counts; forensics IDENT (md5 28e88582/c67cba34/d41d8-empty/6aa36424).
   Crash => FORMIN-2 report (shard/rc/tail/23-24/KEEP) + single-shard
   re-run + offline merge (full-arm NOT owed).
5. Bank port/results/r27matrix-* + logs on lane; LANE-final; REPORT;
   remove claim; DONE. land merges to canonical.

## handoff notes

- dispatcher: TAIL call must go to successor (this session dead). flex5
  stands down per TAIL-r27-flex8-1; re-activate flex5-conditional ONLY if
  no successor (they'd run the r27flex8 copy, NOT r27flex5).
- remote-clean after pull (all scratch rm'd).
- inbox r27-r27-flex8 drained to empty at wrap (last: ACK-r27-flex8-formin2).
