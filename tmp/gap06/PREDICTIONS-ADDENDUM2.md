# GAP-06 predictions addendum-2 — committed BEFORE round-3 probes run
Trigger: R4-12 blk1 replays 41980 but ds=41978 (terminal len2 overhangs by 2, Apple
decodes own output → term-clamp hypothesis: intra-token match overhang truncated to ds;
whole-token remainder still rejects = C21). Round 3 forges discriminate.

| cell | forge | pred ret | pred bytes | intent |
|---|---|---|---|---|
| T1 | V0-shape ds=13 (replay 15, match overhang 2). fo=12 | 13 | 'A'*13 | term-clamp ACCEPT (R4-12 model) |
| T2 | R1-21 3-tok shape ds=16 (replay 19, overhang 3). fo=15 | 16 | 'A'*16 | clamp amount >2 |
| T3 | 2-tok [07,00] lit1 len1 [05]: tok1→15, tok2→17. ds=15 (fills after tok1, tok2 remains). fo=13 | 0 | — | C21 whole-token remainder |
| T4 | same 2-tok ds=17 (exact) | 17 | 'A'*17 | C21 control ACCEPT |
| T5 | V0-shape ds=14 (overhang 1) | 14 | 'A'*14 | clamp boundary 1 |
| R4-14 | enc('AB'×5000 + rand20K + 'AB'×5000) E05; walk + tokdump + roundtrip | roundtrip exact; mixed likely (RAW middle?) | restore hunt: newD-before-RAW + rep-after? |
| R4-01b | partial dump R4-01.enc tok/len/dist RAW bytes + dist sb values | bytes listed | 900KB/80B block anatomy |
