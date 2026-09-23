# FLUSH3 — R17 task3: trailing-short batch PROOF (u29 R1/R2)

Discovery (discover_r17.py, 288 cells enc-only PREvsPOST): 24 flips,
ALL trailing R1/R2 (2-run/3-run/run live prefixes), zero elsewhere.
u29 fires R∈{1,2} only on gapless all-long prefixes.

Proof (trailproof_r17.py, 172 rows, PRE M30 vs POST M32 vs oracle):
LIVE 126: flips 96 RAW→COMP, ident 96/96 (every flip oracle-byte-
identical), fliplegs 96/96, alllegs 126/126, nondet 0, REFUTES 0.
NONFLIP 30: oracle agrees RAW 30/30 (size/TIER gate, both sides).
FREEZE 6: flips 0, ident 6/6. BOUND R3 6: pre-COMP (u28 land),
ident 6/6. VETO short-prefix 18: flips 0, oracle agrees RAW 18/18.
SPOT gap/lead R1/R2 12: port RAW vs oracle COMP 12/12 — fail-safe
gap (legs exact both dirs), lane follow-up, NOT refutation (port
never claims these). E00 4: RAW n+6, ident 4/4 (L0 out holds).

Acceptance ledger: every POST-COMP cell self+o_dec_p PASS exact;
every oracle-COMP cell p_dec_o PASS exact — 0 ledger failures.

First grid (trail_r17.py, 192 rows): flips 0 — prefixes missed the
lane (B35+R: oracle COMP/port RAW = wider trail gap incl R3-R9 on
wide prefixes; n24/run22+R: both RAW). Kept as FAILSAFE record (42).

Next: task4 primes (BLOCKED — no definitions in allowed reads) +
task5 COMPVERIFY-R17.md.
