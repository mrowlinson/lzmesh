# ANSWER-x-tc2rework-1-ADD1-M1B-2026-09-26 (replication 8/8 + s07big#354 lock + TC4 gap-1)

BASE: clean worktree tmp/wt-m1x-base @ 8deb6b13 (built, 17/17 findings sha-OK) + trial tmp/wt-x-tc2rework @ dc7d85b5. TAKES takedec_m1 (independent of sibling mb_takes). BEDS tmp/hint-m1x/x0,x1,x3b,x5. ZERO port/src. Wall: black-box only (no TCTRACE/NOSTORE knobs; VEB_TC used = pre-existing env knob, same as sibling).

## replication: gaps 8/8 + fds 8/8 match sibling b1 table

- s03 7->6, s04 29->5, s07 2->4 DIV, s07big 17->4, s09 14->6(abs), s11 4->4 LAT, s12 21->9, s13 49->46. SAME 9 e01/s05/s09big/s14/s15. (x0, 17/17 sha-OK vs m7-full findings)
- fds: s03 107=107, s04 46=46, s07 15->115, s07big 78=78, s09 229->381, s11 157->168, s12 94->180, s13 225->319. 0 takes-div. Exact heals #15/#16 #229/#230 #157/#158 #94/#95 #225/#226 confirmed. (x1)
- Takes-coord self-check: 0-based frame conv0=20/20 all 8 cells (Q=m+run indexes V directly).

## NEW: s07big conv attribution = takes-lock at m2507 (not fd region)

- fd stuck 78=78, but trial locks oracle-exact from index#354: t#354=(2507,0,3,1069)=o#352, t#355=o#353, t#356=o#354 (position-exact, index-shifted). Base b#354=(2507,2,3,810) diverges. So TC2N heals s07big DOWNSTREAM (m2507+), fd region untouched (550 still skipped, V-lit). Bytes 17->4 via downstream lock. Naming the causal store needs lane TCTRACE (takes-frame can't).
- s09 #381 tail: t==b!=o ((2410,1,3,1242) vs o (2410,2,3,559)) = new fd, J4-or-deeper layer.

## NEW: s07big TC4 bytes gap -1 (38106 vs 38107) + #78 takes-healed

- TC4 @m942 = (942,31,3,874) = oracle#78 EXACT (x5). Sibling TC4 "tails" residue quantified: 1 byte. #78 heal adjudicates 550 store-side (details ADD1-2).

## verdict

Concur MOOT + ship-straight. No DIV class left (0/2 old DIVs, sole DIV takes-conv). Veto unshippable (concur, see ADD1-3).
