
#### CR-926 — L7-hit: visit+verify+backext
- E2 (L7 P500 n1507): 499 skip (empty). 501: bucket cand 473, low 6B zero -> verify-pass -> take (500,7,28). Visit 501 minus backext 1. Then (508,999,d1).
- Backext: pos-1 vs cand-1 equal -> extend <=7 capped pos-anchor. E2 k=1 (V[0]).
- E3 PROOF (L6 P501 n1507, odd): verify-pass (501,cand473) -> take (501,6,28) direct. Len6 TAKES at visited pos. No minlen gate.
- Rule: 6B-window fit at VISITED pos (+ backext). Not length threshold.
