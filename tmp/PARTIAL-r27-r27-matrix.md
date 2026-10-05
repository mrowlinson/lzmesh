# PARTIAL-r27-r27-matrix (timing DONE+committed; tiers await BATCH-WINDOW; session infra-blocked)

lane: r27-r27-matrix | worktree: /Volumes/NVME/lzmesh-cleanroom/waves/wt-r27-r27-matrix | branch: lanes/r27-r27-matrix
ckpt: e0ddb62e4 (timing evidence + RANKING + LANE-draft + drops; LANE has 1 uncommitted line: Q2-FORMAL concur — recommit at final)
base: 2b7238fd4 | filed: 2026-10-05T08:15Z

## DONE (verified first-hand)
- job1 matrix 23/1 n=70 EXACT-24/24 x2 (oracle 1e627ce5, DIV 5d68b09c==R12-R27) + job2 PGO 6/18 EXACT-24/24 x2, both exit 0, slot RELEASED 07:41Z (tL5d confirmed next, handoff clean).
- RANKING.md + RANKING-mechanical.txt + recompute outs + drop-1s + plateau 119.0 + SHIP-CONFIRM (tL5d +0.9/+0.5pp in-band, tL9d +0.3/+0.2pp) + HOLD reconfirm (d1 868.06 + V0 119.39 above tip bands).
- drops x2 in mailbox + branch. Q/A 2/2+ CLOSED (Q1 PRELIM+FORMAL extended tripwire; Q2 FORMAL concur SEP stands, drag=flag-only). tL5d L0 anchors delivered+ACK'd.
- REPORT: tmp/REPORT-r27-matrix.md. dispatcher ruling (b) POST-GATE-SERIAL granted (RULE-r27-matrix-batchwin).

## LEFT (successor recipe)
1. Adopt lane: overwrite tmp/CLAIM-r27-r27-matrix.md (this session dead; claim stale on arrival). inbox: tmp/comms/inbox/r27-r27-matrix (drain FIRST; Q2-FORMAL + memos may have follow-ups).
2. Wait for BATCH-WINDOW call from dispatcher (slot CLAIM-air-slot.md ABSENT + window msg). tL5d held slot 07:44Z (prescreen+gate+laypad serial); mL9 follows; window after.
3. At window: `easy-ssh --remote batch push` from worktree, then ONE capped submit (`--mem 4G --cpus 2`): units default + TRUE-scalar (`make LZMESH_SCALAR=1`, verify 52 cc-lines/-D flag, bins differ, streams identical; canonical 1083-anywhere/1076-linestart) + smoke x2 (1232/0 vs oracle, `make smoke` + scalar) + tiers gate arm (tip-vs-tip, expect 0 NEW) + forensics arm (oracle-vs-tip, expect byte-IDENTICAL to R26: HOLD 3 md5 28e88582 / FRESH 8 md5 c67cba34 / FULL 0 / d77 same 90).
   Tier seeds: HOLD full offset 1000 n=4 / FRESH full offset 2000 n=4 / FULL full seeds 0-16 (4 shards 5/4/4/4) / d77 full seeds 0-76 (6 shards 13x5+12); merge via tmp/r27scratch/merge_shards.py. File port/results/r27matrix-{hold,fresh,full,d77} + -vsoracle (summaries+findings).
4. LANE-final: fill Bytes-gates section (replace PENDING), append comms (RULE/RELEASE-ACK/FORMAL-INs/Q2 msgs), commit (unset TMPDIR for git!), remove lane claim, REPORT+drop-notice if new, DONE.

## why PARTIAL not DONE
- muse.bash hard-failed 4x (CallerInvalid attestation, infra) — bus/Air/git unreachable from this session. read/search/write work. successor with working bash resumes at step 1.
