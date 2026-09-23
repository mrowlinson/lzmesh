# FLUSH1 — R14 task1: M30 rebuild + freeze + unit gate

DUT: M30 tree (u27 R12CD merged per brief; build+run only, no source read).
`make all`: nothing to do (binaries current, built 10:37).
Freeze: port_cli 58081187… (92616 B) + oracle_probe 5bd4fef5… (34064 B,
R3–R13-identical) → round14/bin-freeze/, cmp-identical to live, sha256
re-verified. POST differs from R13 frozen binary (36ab84f4…, 92456 B) —
expected, merge landed. Oracle unchanged.

Unit gate (per-binary, set -e bypassed so post-fail binaries still run):
28 binaries (new: m29-e2b-term 20/0 — test-lane landed E2b pins per R13 ask).
m27-e2c-veto: R13 18/3 → R14 21/0 (F5 repinned 32/COMP per R13 ask — green).
m26-shaper12b-veto: R13 24/0 → R14 21/3. All 3 FAILs = interior-G3-12 n31
(e01/e05/e09): outlen=30 tag=01, test wants M26-true 37/RAW. 30/COMP is the
u27 R12C interior-G3 flip target — stale veto pin, not breakage (oracle
verdict pending task2/3 legs; SHAPE-R12B rerun decides).
Total: 827 pass / 3 stale-fail (R13: 807/3). XFAIL 14, XPASS 6 —
gate-neutral, unchanged. Log: unit.log (make-run, stops at first fail) —
full per-binary counts above.

Next: task2 R12CD corpus (self + oracle-accepts).
