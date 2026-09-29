# LANE-P10-MERGE — union record+memo+tabinit+symdec, mfl9 held

STYLE: caveman. base ed9443a8. branch lanes/p10-merge. worktree tmp/wt-p10-merge.

## 0. ship/hold + wave verdict

- SHIP record (docs-only PERF.md P9 pins, 0 port-behavior): trivially safe.
- SHIP memo (docs-only 4 files, 0 port-behavior): trivially safe.
- SHIP tabinit (qlink calloc->malloc+memset, L9-only, traffic 8n->4n): FULL
  0 NEW here + lane timing NOISE (neutral, keeps the traffic win for free).
- SHIP symdec (guard-once + x8 sym rounds, dec-only): FULL 0 NEW here +
  text-dec +1.9-4.7% SEP x4 (n70, repro EXACT). Mixed-dec NOISE (no claim).
- HOLD mfl9 (F1 load fusion, enc-only): FALSIFIED verified first-hand
  (cmp repro EXACT: L5/L9 enc SEPARATED SLOWER both corpora both n).
  Textually disjoint from tabinit (merge-tree 0 conflicts) — held on perf,
  not conflicts. Bed/census stays on lanes/p10-mfl9 as bed-only.
- WAVE: 4/5 shipped (2 code + 2 docs), 1/5 held-falsified. Merged tree FULL
  0 NEW + holdout 0 NEW + unit green + 24/24 ident. No new timing run (merge
  reuses lanes' gated slots; all 6 cmp repros EXACT).

## 1. merge (4 commits, 0 conflicts, md5-identical to sources)

- 16be94e5 record: port/docs/PERF.md +120 (cherry-pick 80ae3d9f, clean).
- 37f36330 memo: tmp/byteexact/LANE-P10-MEMO.md + 3 HINT-P10 memos
  (cherry-pick 79c81281, clean).
- a6721976 tabinit: port/src/lzmesh_enc.c +5/-2 qlink
  (cherry-pick 0cf97fbc, clean; diff md5 27516216 == lane).
- 40aca35d symdec: port/src/lzmesh_dec.c +239/-2
  (checkout 63d8fe4c -- dec.c only, clean; diff md5 4fa830ab == lane).
- Evidence dirs NOT copied (live on source branches, referenced here).
- mfl9 exclusion proof: merge-tree HEAD+5c6615f7 = 0 conflict markers
  (hunks <=12114 vs tabinit @12517, disjoint) => drop is perf-only.
  File: mergetree-mfl9.txt.

## 2. correctness (merged tree 40aca35d, first-hand)

- FULL 57904 cells: base=91/new=91 ENC_DIFF, NEW=0 FIXED=0 (row-ident
  sets; per-shard fails match: 0,0,17,13,24,11,17,9 both sides).
  18 shards xargs -P8 local, same oracle both sides. batt-compare.txt.
- HOLDOUT 3008 cells: 3=3 ENC_DIFF, NEW=0 (same run).
- SMOKE per combo (local, same oracle): base/c3/new 256 cells 0 fail,
  findings 0/0/0, setdiff clean both pairs (smoke-compare.txt).
- C2 docs-only: port/src+bench+Makefile+include+tests ZERO diff vs base
  (PERF.md only) => build-inputs-identical, no battery needed.
- C3 chain: enc.c md5 == tabinit proven commit (lane FULL 0 NEW) + smoke
  clean here; C4 interaction covered by merged FULL (below).
- Air ident 24/24 (12 enc + 12 dec, base-vs-new, bench corpus, rc match):
  ok=24 fail=0, corpus pins OK (md5s match pre-reboot).
- Unit Air: base x1 rc=0 + new x3 rc=0 1073 PASS each, 0 warnings.
- Builds: Air base+new rc=0 0 warn; local base/c3/new rc=0 0 warn.
- X-venue: Air new-full-s2 vs local new-full-s2 (same seeds/code/oracle):
  17=17 findings, key-sets IDENTICAL (batt-xvenue.txt). Venue independence
  proven first-hand (Air 178.5s vs local 1268.1s = load, not verdict).

## 3. timing (no new slot; 6/6 lane cmp repros EXACT, local cmp.py)

- symdec n70 EXACT: text-dec +4.7/+1.9/+2.2/+2.2% SEP faster (4/4),
  mixed-dec OVERLAP (medians +2-4%, wide bands) = NOISE, enc/zeros OVERLAP.
- symdec n35 EXACT: 3 SEP (L1 OVERLAP+suspect, resolved SEP at n70).
- mfl9 n70+n35 EXACT: L5/L9 enc SEP SLOWER both corpora both n
  (text -1.7/-2.5%, mixed -2.5/-4.5%) => FALSIFIED verified, held.
- tabinit n70+n35 EXACT: 0 SEP/24 OVERLAP both => NOISE, ship-neutral.
- Files: cmp-repro/*.txt + cmp-repro-compare.txt.

## 4. venue/provenance (AIRMAX + reboot 09:23)

- Air pre: 15.2, oracle rc=10 refuse-all (matches tabinit); probe first OK.
- Air auto-updated 15.2->27.0.1 + rebooted mid-run: /tmp/p10merge wiped
  (first build/unit/ident evidence lost AFTER numbers observed: build 0/0
  warn, unit 3x1073, ident 24/24). Regenerated post-update, scp'd at once.
- Air post: 27.0.1 26A434, oracle rc=0 11B (OS gate lifted).
- FULL authoritative LOCAL (launched pre-update; sunk + reboot-risk; byte-
  identity load-insensitive; same oracle binary) + 1 Air shard x-check.
- Air checkout never switched, clean before slot + after (both sides).
- No gated timing run here => no slot to pollute; Air shard single-proc,
  no sibling bench procs observed. 0 gate refusals (no gates entered).
- See PROVENANCE.txt.

## 5. mailbox

- No questions filed (union + verify, no approach abandoned). answers/
  re-checked at commit: nothing for p10-merge.

## 6. files (this branch, tmp/verify-p10-air/p10-merge/)

- LANE-P10-MERGE.md (this), PROVENANCE.txt, cmp-batt.py, batt-full.sh,
  batt-compare.txt, batt-xvenue.txt, smoke-compare.txt,
  cmp-repro-compare.txt, mergetree-mfl9.txt
- air/: build-{base,new}.log, unit-base.log, unit-new-{1,2,3}.log,
  probe.{out,err}, probe-preupdate.txt, airx-new-full-s2{,.log}/
- batt-{base,new}-{full-s0..s7,hold-s0}/{summary.json,findings.jsonl}
  (vectors/ excluded, reproducible via --seed-offset; *.stdout.log kept)
- smoke/{base,c3,new}/summary.json, cmp-repro/*.txt (6)
- build-local-{base,c3,new}.log
- Binaries NOT committed (base = git-archive ed9443a8 rebuild).

## 7. APPLIED-HINTS

- HINT-P10-AIRMAX-PS2: consumed (probe-first, battery-then-timing sequence
  trivially held — no timing here; git-archive trees, checkout unswitched,
  evidence scp'd + committed; local fallback documented w/ cause).
- HINT-P10-MF-L9/SYMDEC/TABINIT: consumed via lanes (merge holds F1 per its
  falsification, ships symdec/tabinit per their gates).
