# CHECKPOINT-00 — e01gate start
- t: 2026-09-16 (session). wall: KICKOFF + 03full + 02[1-1001] + 10[w133/166 once] + E01SRC.md. no doc search. no other reads.
- model under test (from E01SRC.md): L0/L1 dispatch plain cmp w5; TIER-1 per-block D>fo->COMP else RAW (Flush+2180 b.le); TIER-2 whole-input outpos<=n keep else whole-raw (Enc+7828 b.ls). outpos excl ff.
- plan: PREDICTIONS.md (55 cells) committed BEFORE any probe runs. then own dlopen harness + lldb TEXT-only. all writes under tmp/e01gate only. no commits.
- next: write PREDICTIONS.md, then harness, then run.
