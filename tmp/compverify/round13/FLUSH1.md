# FLUSH1 — R13 task1: M29 rebuild + freeze + unit gate

DUT: M29 tree (u28-rework merged per brief; build+run only, no source read).
`make all`: nothing to do (binaries current, built 10:20).
Freeze: port_cli 36ab84f4… (92456 B) + oracle_probe 5bd4fef5… (34064 B,
R3–R12-identical) → round13/bin-freeze/, cmp-identical to live, sha256
re-verified. POST differs from R12 frozen binary (75768 B) — expected,
merge landed. Oracle unchanged.

Unit gate (per-binary, set -e bypassed so post-fail binaries still run):
27 binaries, 26/27 green with counts IDENTICAL to R12.
m27-e2c-veto: R12 21/0 → R13 18 pass / 3 FAIL.
All 3 FAILs = F5-E2bE1 n39 (e01/e05/e09): outlen=32 tag=01, test wants
M27-true 45/RAW or drift 35/COMP. 32/COMP is the u28 oracle-32B target —
stale test pin, not breakage. Total: 807 pass / 3 stale-fail (R12: 810/0).
XFAIL 14, XPASS 6 — gate-neutral, unchanged. Log: unit.log (make-run,
stops at first fail) — full per-binary counts above.

Next: task2 E2b n39-class 3-leg proof.
