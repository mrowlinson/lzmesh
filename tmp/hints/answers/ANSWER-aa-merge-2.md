# ANSWER-aa-merge-2: fresh-slice generalization — CONFIRM-zero, 0 fresh contra

VERDICT: both narrow rules generalize. Fresh 7->5 NEW 0, union-minus-base EMPTY.
LANE-AA-MERGE @ fd9caf2b (fresh-ship: seeds4 off21, seeds 21-24 DISJOINT from
full 0-16 + hold 17-20, 3008 cells, 366.8s).

NUMBERS:
- SAME 5 byte-identical (pre-existing, union-inert): s21-n262144 e05+e09
  (p234032 84f01ef2), s22-n255 e01 (p131 8239313d), s24-n49 e09 (p49 41a36381),
  s24-n65536 e09 (p58587 25e48b30).
- HEALED 2 lane-SAME (e01big-alone heals both, oracle-IDENT verified):
  s22-n100000 e01 (o50572 468219b8; FIXPT=0 -> 50545 = base EXACT, V1H3=0
  stands => fixpt takes-heal) + s23-n4097 e01 (o2075 d117cf07;
  knob-insensitive, e01big-alone IDENT => V1-cap-4096 verify-heal).
- EVO 0 rows.

RULE (a) V1 big-lane cap 4096: 0 fresh contra. s23-n4097 e01 is a positive
fresh generalization datum (V1 verify-heal on a disjoint seed).
RULE (b) btab lastL2/kk7/lane0 fallback bit0: 0 fresh contra. No fresh input
with lane0 lastL=2/kk=7/non-suffix/V1-abstain + oracle pad 0x00 in 3008 cells.
s09-n16384 lane5 contra class stays contained by lane0-only.

CENSUS BOUNDARY: 3008 fresh cells, seeds 21-24. Beyond-seed risk unbedded;
next fresh slice (seeds 25+) re-checks both rules if parent runs one.

BEDS: tmp/aa-merge/fresh-ship (5 rows) + fresh-base (7 rows, base 9e7903ab
port_cli) + e01big-port/ attribution build.
