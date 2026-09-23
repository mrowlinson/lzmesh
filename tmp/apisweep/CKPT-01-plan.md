# CKPT-01 — apisweep plan + wall log

Side: SPEC (dirty). Probe: API-surface census.
Wall: KICKOFF + 03(full) + 02(1-1001) + 10(133+166 once). No searches. No second 10-window.
Note: 10-window tool over-returned past 298. Lines beyond 298 disregarded, unused.
Sibling evidence dirs unreadable (READ-FORBID). Exercised verdicts = allowed-docs + own probes only.
Writes: this dir only. TMPDIR pinned here. No commits. No compression.h open. Signatures from 03 §7.3-7.4 + nm names.

Steps:
1. nm/otool census (this ckpt)
2. harness: dlopen/dlsym + id sweep 0x0000-0xFFFF + E00-E0F scratch + stream probe
3. lldb fallback if nm stub-empty
4. APISWEEP.md verdict
