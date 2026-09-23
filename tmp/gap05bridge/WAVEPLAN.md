# GAP05BRIDGE wave plan — v1
Style: terse fragments. Pred=meas + bytes + transcript per claim.
Target: >=90 cells/traces, flush each wave. Decode+MOK every behavioral cell.

## Legs
- host27 only (Apple TEXT lldb, own harnesses). sim/Pal legs: OPEN (no 2nd build here).
- decoder: compression_decode_buffer via own C harness (dlopen harness = same, explicit scratch).
- encoder (S5.5/Q-DC2-1/stale): compression_encode_buffer via own C harness.

## Waves (gap-table order)
- W1 BEHAV-FORGE-A: =10 2-level Kraft (10 cells) + degenerate HUFFMAN-forced (8 cells) + maxlen edges (4 cells) = 22 cells.
- W2 BEHAV-FORGE-B: S5.5-test-4 + rollback (12) + symbol-stale survey P2-first (10) + Q-DC2-1 asym (8) = 30 cells.
- W3 TRACE-A: x23/T1-T3 hists, dead-4B, Msh-clz-51, spill-slot, guard-page, 9x-u32, fast-16, reject-PC = 8 sessions, >=24 traces.
- W4 TRACE-B: PADDING-trigger/static-routine/ib-maxlen-batch, watch-silence+host-L0, rbit-base/w10, orr-PCs, A1-x3, V1/V2/V3 = 6 sessions, >=18 traces. + WHY OPINION records (4).
Total >= 22+30+24+18 = 94.

## Per-item verdicts
CLOSED = pred=meas + bytes + transcript. OPEN = blocked, reason + next probe. OPINION = rationale only.
Impl-ground appendix only; Part A clauses only pad-rule + rollback + =10 if accepted.

## Artifacts
- waves/Wn-PRED.md committed BEFORE run. waves/Wn-LOG.md + cells/ traces/ flushed after.
- GAP05BRIDGE.md final: evidence lines + unresolved list.
- Harnesses: forge.py (block crafter), dec.c (decode+MOK), enc.c (encode+parse), lldb_*.py (trace drivers).

## Gate
No const dumps. lldb TEXT dis + regs + scratch/out mem only. No 2nd window docs/10. No search LZMESH docs.
