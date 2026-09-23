# FLUSH3-partial — campaign 6/8 shards (M33 DUT, SAME pools/seeds/oracle)

| shard | R9 find | R10 find | REV | ZA | agree-ok | agree-ref |
| 00 | 56 | 111 | 0 | 111 | 3412 | 10197 |
| 01 | 56 | 93 | 0 | 93 | 3427 | 10200 |
| 02 | 48 | 104 | 0 | 104 | 3473 | 10143 |
| 05 | 35 | 123 | 0 | 123 | 3374 | 10223 |
| 06 | 47 | 126 | 0 | 126 | 3479 | 10115 |
| 07 | 56 | 106 | 0 | 106 | 3361 | 10253 |

Pattern all 6: REV 0 (R9 REV closed), ZA up big (both-ok-equal -> ZA
moves; both-refused ~standstill +REV closes). New-refusal wave consistent
with B1-reject and/or Q1-shape over-refusal. Valid-row check + added/
removed identity pending aggregate after 04+03.
DUT note: tree at M34 (enc-u30, ENC-ONLY, dec untouched M33) — campaign
dec-only so enc immaterial; DUT dec = M33 u6w bytes, sha 6f40761e.
