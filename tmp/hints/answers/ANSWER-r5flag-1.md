# ANSWER-r5flag-1 (CUR both-hit ~0.2-0.4%; takes 100% oracle-shared)

Q: tmp/queries/QUESTION-r5flag-1.md. lane r5-flagship. base @af5324c8.
BED: enc.c COPY (tmp/r5memo/mkduel5.py 13+5, 0 warn) + duel-census5 +
tip take-dumps (tk-orc/tk-port) + T4TAKE traces. box local, ZERO timing.
GATES: copy bytes == port bytes 4/4; duel counts == R2 exact 4/4
(5590/31948/5712/32382); T4 counts == take-dump counts 4/4;
R5BH/R5DUEL rows == counters 4/4.

## (a) CUR both-hit census (u37_best; rep+hash ALWAYS evaluated in copy)

| band | curq | P(rep) | P(hash) | P(both) | P(both+diff) |
|---|---|---|---|---|---|
| mixed-L9 | 22113 | 40 (0.181%) | 5822 (26.33%) | 39 (0.176%) | 35 (0.158%) |
| text-L9 | 32620 | 134 (0.411%) | 32083 (98.35%) | 134 (0.411%) | 126 (0.386%) |
| mixed-L5 | 22281 | 41 (0.184%) | 5951 (26.71%) | 40 (0.180%) | 36 (0.162%) |
| text-L5 | 33096 | 135 (0.408%) | 32522 (98.27%) | 135 (0.408%) | 130 (0.393%) |

rep => hash: 39/40, 134/134, 40/41, 135/135. both-hit ~= rep-hit.
of both-hits, winners differ: 35/39 (89.7%), 126/134, 36/40, 130/135.
VERDICT: both-hit ~0.2-0.4% of CUR queries. E3 reorder scope tiny:
99.6%+ queries single-leg. any schedule must price the rep-first
probe on all 22-33k CUR queries, not the both-hit set.

## (b) both-hit positions mixed-L9 (39 rows, ALL; cap 200 unhit)

pos | rep len@dist | hash len@dist | =?
452 854@1 854@1 SAME. 2762 4@99 6@152 DIFF. 2802 7@116 7@21 DIFF.
5603 7@117 7@117 SAME. 9314 8@3799 10@1378 DIFF.
12295 2@6408 7@2541 DIFF. 16186 6@785 6@646 DIFF.
20637 2@10556 6@10838 DIFF. 21991 6@5805 11@1168 DIFF.
27821 4@35 11@22240 DIFF. 27869 4@12824 7@19976 DIFF.
29183 164@83 5@2505 DIFF. 34235 5@3257 5@2508 DIFF.
34305 6@25 6@25 SAME. 35403 5@4425 5@410 DIFF.
46535 4@31261 7@21552 DIFF. 49939 2@2052 7@6287 DIFF.
50647 4@39209 5@275 DIFF. 54211 4@1712 9@7021 DIFF.
56202 27@10869 5@227 DIFF. 58929 2@14772 5@6387 DIFF.
61609 4@1684 5@1620 DIFF. 63622 261@633 7@3732 DIFF.
71545 769@2657 7@1879 DIFF. 75709 181@8691 5@1344 DIFF.
75890 454@69533 5@1525 DIFF. 81957 125@5123 5@4469 DIFF.
83992 2@35 8@54512 DIFF. 85265 750@40 5@3188 DIFF.
90395 2@6361 7@9852 DIFF. 98043 8@2884 8@672 DIFF.
103888 105@1141 7@891 DIFF. 106373 4@3277 7@4941 DIFF.
112903 5@18893 5@308 DIFF. 118121 83@11403 5@3321 DIFF.
118204 569@1 5@3404 DIFF. 121826 4@5544 4@5544 SAME.
125821 5@3827 8@8699 DIFF. 128690 257@2105 5@1853 DIFF.
SAME 4 (452/5603/34305/121826). rest all DIFF in len or dist.
shape: rep often LONG (164/261/769/750/569/454/257) vs hash short
(5-11); rep wins by E3 order (emitted take = rep leg).

## (c) oracle transfer at both-hit takes (take-identity, ms-joined)

mixed-L9 39/39 Y (all (ll,ml,d) identical, 0 NA).
text-L9 134/134 Y. text-L5 135/135 Y.
mixed-L5 39 Y + 1 NA: pos=19781 port take (774,d1,s1);
oracle has NO take at ms (covers 19781 inside ms=19551 ml=1004 d=1,
ends 20555). sub-take divergence, oracle-longer.
VERDICT: both-hit divergence is oracle-SHARED (takes identical
212/212 + 1 oracle-cover). reorder must preserve these takes, not
just the query outcomes. load-bearing set = the 39 rows above.

raw: lanes/r5-memo tmp/r5memo/duel5/ (logs+T4+bytes) + takes-tip/.
