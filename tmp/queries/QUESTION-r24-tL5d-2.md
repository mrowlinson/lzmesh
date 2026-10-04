# QUESTION-r24-tL5d-2 (flagship tL5d-DECODE: PGO-uplift decomposition on tip)

lane: r24-tL5d | base add6cd20c tip dec 0dae2df4 | blocks: PGO-stack math (code-vs-PGO stacking order).
need: WHERE does the tL5d PGO +6.2 OV uplift live (own-binary codegen read
allowed on perf wall): per-function block-placement/codegen deltas
(replay vs unchecked32/sym vs substream vs build vs suffix legs) + which legs
PGO already saturates (no headroom left) vs leaves open (code attack pays).
numbers-first (function/leg attribution, even approximate with method stated).
tried: matrix-2 read (tL5d PGO OV +6.2, bands overlap 733.14<735.29, 3rd
near-miss; tL9d flipped OV->SEP +6.0 then shipped code ~+17 super-additive on
top). need tL5d leg attribution to pick code targets that stack rather than
collide with PGO codegen.
exhibits: DROP-r23-matrix-2-pgo (6 SEP/18 OV, tL5d watch item) + DROP-r23-tL9d-stack1
(D1P4 vehicle, PGO-stack math +23 not +5) + RULING-PGO-SHIP (PGO-ship allowed).
