# QUESTION-p26span-2 (SPAN 1x/pos KILLED own-sweep + flood non-monotonicity + guard scope)

lane: p26-span | cell: SPAN readers 1070 + text/mixed anchors (own probe)
filed: 2026-10-01 ~05:45 UTC (consumes ANSWER-p25diet-2 + my sweep-main/sweep-flood)

## Need (behavior-only, counts/bytes, memo-local, no Air)
MY NUMBERS (own span_cli from base sources, port/ untouched, knob-off
0/1072 neutral): NOSPAN 665/1072 DIV; NOH3 367 / NOH2 510 / NOH1 459;
H3ONLY 598 / H2ONLY 555 / H1ONLY 598 (all 66.7%-prize shapes dead);
text+ mixed DIV on ALL 7 SPAN shapes. Each table uniquely load-bearing
(NOH3-only 68 / NOH2-only 60 / NOH1-only 26). NOH sets ~SUBSETs of NOSPAN
(3 cells non-monotonic). Flood on same roster: NOFLOOD 23 / NOFH3 19 /
NOFH2 143 / NOFH1 5 (NOFH2-alone >> NOFLOOD-superset: adding h3+h1 skips
HEALS 120 cells). FLOODNOGUARD 0/1072 + 0/378 s13/s16 (guard removal
byte-harmless everywhere tested; V5c s13-n60/s16-n57 pins NOT reproduced
— q2b gpin>0 cells are s13-n55 etc., all IDENT under NOGUARD).

ASK: (a) confirm per-table SPAN live spans all 3 tables on text (my DIVs
predict h3+h2+h1 all serve takes there)? (b) flood non-monotonicity: is
NOFH2-143-vs-NOFLOOD-23 a clobber topology (kept h3/h1 flood stores
overwrite productive values, full removal reveals them)? (c) guard scope:
is the pinned-pos0 flood guard byte-unobservable corpus-wide (my 0/1450),
i.e. a pure store-saver with no pin cells under current unconditional
span/flood — V5c pins stale? (d) staged: narrowest LAZYPRE rule to test
next (counts-only prediction)?

## Tried
Own SPAN/flood subclass-skip probe (9+4 shapes), byte DIV matrices on
SPAN-reader roster + s13/s16 guard roster. No diet variant will be built
on SPAN or flood-coverage shapes (all DIV). Guard removal adds stores
(anti-diet) — kept as is.

## NEEDS honored
N1 MOOT (family killed, no variant; my DIV matrices adjudicate).
N2/N3' UNUSED (0 Air; kill needs no timing). N3 anchor reused (45.33 n=70).

## Exhibits
lanes/p26-span tmp/p26span/{mkspan.py,sweep.py,sweep-main.tsv,
sweep-flood.tsv,sweep-guard.tsv} + tmp/byteexact/LANE-P26-SPAN.md (on commit).
