# GAP-06 predictions addendum — committed BEFORE follow-up probes run
Follows from wave1 evidence (ORD dst-on-0 channel works, R5-03 term-clobber).
All preds below frozen before followups2.py runs.

## Order model under test (from ORD-1..6)
M1: lit-run copied BEFORE dist check (ORD-1: ABC present on C13 reject).
M2: len-missing fails BEFORE any copy (ORD-5: only 'A').
M3: lit overrun copies zero-fill, reject comes later (ORD-2/4).

| cell | forge | pred ret | pred dst-on-0 (cap fill CC) | intent |
|---|---|---|---|---|
| ORD-7 | lit1, tok=[80,00] (tok1 run2-overrun+len2, tok2 len2), ds=20, fo=12. cap32 fillCC | 0 | tok2-replayed→ 41+6×00 then CC (len7); stopped→ 41+4×00 then CC (len5). PREDICT len7 (C18-end-only, no per-token C15 stop) | C15-per-token vs C18-end |
| ORD-8 | lit3 [41 42 43], tok=[00] then... single tok run0+D8bad already ORD-3. Instead: tok1 0x00, tok2 0x20 (new1 len0, run0) D8bad, lit1, dist1 [07], ds=30. cap32 | 0 | PREDICT 41 41 41 + CC (tok1 AAA, tok2 no lit, C13 before match) | C13 clean multi-token |
| R3-17 | raw5 + FF + 16 pad bytes (trailing after END) | 5 | 41..45 | trailing-after-END ignored? (S4.8 returns on END) |
| R5-03d | raw20 (41..54) at 64, dst=75, cap=10 (backward overlap, term@89 untouched) | 10 | memmove→ 41..4A correct; memcpy-fwd→ bytes6..9 corrupt | memcpy-vs-memmove discriminator |
| R4-11 | enc(random25KB + zeros25KB) E05, walk | mixed blocks? (predict ≥1 RAW + ≥1 COMP) + roundtrip exact | raw-restore trigger search |
| R4-12 | enc(zeros25KB + random25KB) E05, walk | mixed? + roundtrip exact | order-reversed mixed search |
| R4-13 | token dump: R4-01/03/07/10 byte_region token bytes + recents trace (RAW/REPEAT only) | tokens listed, recents traced | encoder-direction COPYB-edge survey |
