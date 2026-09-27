# LANE-Z-MERGE10 (wave-Z F2 merge-10; branch lanes/z-merge10; base f821837e)

Heads merged (green only, 0 conflicts):
- z-e09finder 9e115089 (TC6->4; 10->8 NEW 0; FLIP s07small+s11 e09)
- z-duel 5f96db27 (J4LIT1+IMM0; 8->3 NEW 0, hold 7->5 NEW 0; FLIP s03/s04/s07big/s09/s12 e09 + s17/s18 e09)
- z-e01pair abf0c232 (L1 cut-reset R2; 8->6 NEW 0, hold 7->6 NEW 0; FLIP s12/s13 e01 + s17 e01; EVO s18 e01 conv)
- z-s13take 9d43e7a9 (TC4->0; 8=8 NEW 0; s13 e09 gap 35->1)
Skipped: z-flex1 749e5361 (verify-only, zero port/src), z-liftmap af844932
(maps-only, zero code delta vs 9e115089), z-memo1/2/3 (memo-only).
Merge commits: 3dfda428 + f06e3ce5 + 16f8546f + bb0a939f. Conflicts: 0
(code hunks disjoint: TC-default line sequential, J4/U3 block vs L1 blocks).

Gates: build 0 warnings; unit all suites fail=0 (roundtrip 131/0,
s3padsim 8/8, comp-rt 90/0; xfails pre-existing). Default env.

FULL (seeds17 off0, e00/e01/e05/e09, 12784 cells, 555s): 10->0 NEW 0.
HEALED 10 (union + 1 interaction): s07small/s11 (e09finder) +
s03/s04/s07big/s09/s12 (duel) + s12/s13 e01 (e01pair) + s13 e09
(INTERACTION flip, TC0 x J4LIT1 — neither lane flips alone).
EVO 0 rows (every cell oracle-IDENT; fulldiff vs BOTH m9-full and
9e115089-full clean).
Holdout (seeds4 off17, 3008 cells, 110s): 7->4 NEW 0.
HEALED 3 lane-SAME: s17 e01 (e01pair) + s17/s18 e09 (duel).
EVO 1 lane-SAME CONV: s18 e01 p33081 e33607fa97d1432a (gap +8->-9;
knob-repro matches e01pair-alone EXACT; TC0/duel-inert).
SAME 3 byte-identical (s17-sp e05/e09, s18-n256 e01).

Interaction proof (s13 e09 union flip; probe tmp/z-merge10/probe_union.py):
- union default 38034/20267e233fd4397b = ORACLE IDENT (FLIP).
- TC4+duelOFF 38069/f256d9c3 = 9e115089 base EXACT.
- TC0+duelOFF 38035/8a47c7cf = s13take-alone EXACT.
- TC4+duelON 38069/d211a6e0 = duel-alone lateral EXACT.
- TC0+J4only (IMM stock) = ORACLE IDENT; TC0+IMMonly = s13take-alone.
Verdict: J4LIT1 back-1 rule heals the last 1B only in the TC0 frame
(TC4 frame never proposes that take; there J4 is lateral-neutral).
Takes-frame census not re-run (bytes-IDENT on all 5 battery checks decisive).

Mailbox: Q-z-merge10-2 (s13 union residual) + Q-z-merge10-3 (holdout
adjudication) filed, quota 2/2. Q-z-merge10-1 ADOPTED (merge verdict):
memo 4-family map CONFIRMED with 1 correction — s13-e09 F4 x F3 layers
are NOT independent (TC0 x J4LIT1 interaction flip); all other pair
verdicts hold (e01 twins joint, s03+s04 joint, s07small+s11 joint,
s09/s12-residues solo). Consumed ANSWER-z-merge10-1 + ADD1-MEMO3
(inspected). No ANSWER-z-merge10-2/3 at commit (memos async;
answers/ re-checked pre-commit).

Findings: tmp/z-merge10/full-ship (0 rows, PASS) +
tmp/z-merge10/hold-ship (4 rows) + probe_union.py (knob matrix).
