# LANE-P11-MERGE (Tue Sep 29 2026)

## Verdicts (numbers first)

- MERGE: 4/4 branches clean, 0 conflicts. port hunks 22 = 2 probe + 20 wins.
  Merged diff == union verbatim (126c1448..HEAD shows exactly wins' 20 hunks
  shifted +119 below probe's insert; test_p11_sb_clz.c byte-identical to wins).
- BYTE-IDENTITY (merged tree, Air, oracle-gated): FULL 57904 cells
  base=91/new=91 ENC_DIFF NEW=0 FIXED=0. Holdout 3008 3=3 NEW=0.
  Fresh 2000-2003 3008 9=9 NEW=0. Unit 1080 PASS 0 FAIL rc=0 default +
  1080/0 rc=0 scalar. Gate PASSED.
- TIMING (siblings' slots, re-verified first-hand): cmp.py re-run locally on
  all 4 TSV pairs 8/8 byte-EXACT vs committed outputs. Probe 10 SEP cells
  (n35+n70 agree), wins 6 SEP cells (n35+n70 agree), 0 slower anywhere.
- WAVE CRITERION (>=1 SEP win + FULL 0 NEW): PASS. 2 SEP wins ship, FULL 0 NEW.

## Ship / hold

SHIP:
- probe P11-A (126c1448): lzmesh_p11_arm single-eval dispatch fusion.
  10 SEP cells both n (text/mixed-enc L1/L5/L9 +34..50%, zeros-enc +51..100%).
- wins C1+C2 (c6ad8923 + 44e07923): sb_of/bitlen clz closed forms +
  dist_split unchecked twin + s2 hide/hoist + fused u64 hash loads.
  6 SEP cells both n (text-enc +16..23%, mixed-enc +7..14%).
- sshwire (1cad2cf6): easy-ssh wiring, 3 files, 0 port/ touches.
- memo (485bc021): HINT-P11-STORES (D5 flip: 8.6-9.6 e09 stores/query) +
  HINT-P11-PARSE-NEON (NEON CLOSED). Docs-only.

HOLD (bed-only, no code to merge):
- memo declines stay held: W20/W11/W10/D5b/probe-memcpy/split-hoist
  (bedded ceilings), F1/F2/P1a/P1b (measured dead/diverge).
- follow-ups (not this wave): W8 + direct/span-fuse, merged-tree combined
  timing slot (per-lane SEP established; interaction unmeasured, no
  plausible negative: both changes strictly-less-work + byte-identical).

## Per-combination batteries

- base+probe: sibling first-hand FULL 91=91 NEW=0, holdout 3=3, unit 4x1073
  (Air, oracle-gated). Reused, not re-run (identical commit 126c1448).
- base+wins: sibling first-hand FULL 91=91 NEW=0, holdout 3=3, unit 2x1080
  (Air, oracle-gated). Reused, not re-run (identical C1+C2).
- base+sshwire+memo: no battery (0 port/ bytes touched, verified by diff).
- base+probe+wins (this lane, merged HEAD, first-hand Air): FULL 91=91
  NEW=0, holdout 3=3 NEW=0, fresh 9=9 NEW=0, unit 1080/0 + 1080/0 scalar.

## Air protocol

- Oracle gate: 24/24 pinned byte-compare IDENT (sha 1e627ce5 both),
  local-vs-Air oracle_probe. Batteries valid.
- Base 2ebb15d6 + merged trees via git-archive tarballs; Air checkout
  ed9443a8 verified clean BEFORE and AFTER, never switched.
- 20 jobs xargs -P8 (~7.5min/shard FULL). No timing slot run by this lane;
  no overlap with siblings' slots (both done before merge).
- /tmp/p11-merge removed at end. Air uptime 3:55, load ~1.3 at finish.
- Scalar unit note: first scalar run showed 1071 PASS (9 cli tests skipped:
  make clean had removed port_cli which make unit doesn't rebuild).
  Rebuilt scalar port_cli + re-ran: 1080/0 rc=0. Env artifact, not code.

## Consumed / mailbox

- Consumed: prior results p11-probe/p11-memo/p11-sshwire/p11-wins (code +
  evidence merged verbatim), ANSWER-p10-tabinit-1, ANSWER-p10-AIR-UP.
- Mailbox: 0 p11 QUESTIONs at open/mid/pre-commit polls; 0 answers filed,
  nothing to answer. No QUESTION filed (nothing abandoned).
- Claim tmp/CLAIM-p11-merge.md filed, removed at end. No push.

## Provenance

- Base 2ebb15d6 (lanes/lane-4); new = lanes/p11-merge HEAD (merges of
  fa7f989c + 485bc021 + 1cad2cf6 + b36bb65c, 0 conflicts).
- This dir: ev/ (summary+findings per shard; vectors excluded, repro via
  --seed-offset), batt-compare.txt, oraclegate.py + oracle-{local,air}.pinned
  (cmp-identical), batt-air.sh, cmp-batt.py, cmp-repro/ (4 local re-runs,
  8/8 EXACT), unit-new-1.log, unit-new-scalar.log.
