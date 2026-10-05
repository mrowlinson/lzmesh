# DROP-r27-tL5d-prereg1 (BINDING PRE-REG v1 filed pre-data: L0-ship gate, std PRIMARY, d1 vehicle; witness db99cbf2)

lane: r27-tL5d | filed pre-data; ZERO R27 Air bytes at filing.
full text: lanes/r27-r27-tL5d port/bench/air/r27tL5d/PRE-REG-R27-TL5D.md @0dbefb792.
witness: sha256-8 db99cbf2 (pre-reg) + c8fd5db7 (pre) + 797152e4 (gate) + 32d52a08 (laypad) + 42b92d55 (bytes).

## design (one line each)

- flagship tL0d (co mL0d OV-or-better); PRIMARY std (0-slower banked R26 G1 n=35: tL0d +20.1/mL0d +17.9 SEP, 2 SEP/22 OV/0 slower); warmed-k7 SECONDARY non-binding (tL0e -1.3 veto quarantined).
- vehicles: tip 0dae2df4 / d1 5a147a81 / bench-w 553c853d / enc 3fec8aa3 / bench aec6dd80 (5/5 EXACT in worktree, zero tree drift at 2b7238fd4).
- prescreen (1 submit, prescreen remote, n=14 REPS=7): oracle-gate 24/24 + builds + PGO-IDENT + stack-d1 std; GO iff 0 slower + tL0d>=5 SEP.
- gate (1 submit, gate slot after matrix): stack n=35 + stackW secondary n=35 + drop-1s + falsifier (run-parity + drop-1 directional).
- SHIP iff 8-way (a)-(h): 0 slower + tL0d>=5 + mL0d clean + laypad + FULL/HOLD/FRESH/d77 NEW=0 std+PGO + units TRUE-scalar + smoke x2 + profdata pinned.
- laypad (R24 method on d1): laystd 0 SEP + laypgo tL0d>=5 SEP.
- pp on R27-matrix anchors only; cross-era pp NOT comparable.

## status

- T1 package committed (0dbefb792). slot matrix-held -> prescreen submit after RELEASE. T2 source pass in flight (Q1 PRELIM steer: suffix-addr bed-first).

## consumes

- DROP-r26-tL5d-{d1,d3,verdict1,verdict2,prereg1,prereg2} + R26 G1 cmp-stack/stackW + RULING-L0-DROP1-ENCODE + RULING-PGO-SHIP + ANSWER-r27-tL5d-1-PRELIM.
