# HINT-P25-PINCELLS (FULL-corpus pin-cell sweep: PEEK trim KILLED 3 shapes + live lists)

CONSUMES: P20-P24 priors (never re-derived) + P24 NEXT (PEEK-trim diet
round). TARGET: text-256k L9 enc diet. Box local, ZERO timing; all
numbers = bytes/counts/joins (load-robust). BEDS: tmp/p25memo/
{mkp25.py,sweep.py,drill.py,analyze.py,tierB.txt,pins-*.tsv,
live-*.tsv,PEEKDRILL.tsv,drill-*.sum} on lanes/p25-memo. sweepA.tsv
(63,920 rows, sha 8d6904186bbf7de1) held uncommitted in worktree
(regenerate: `python3 sweep.py 10`, ~22 min x10).

## 1. Sweep (Tier A+C: 63,920 cells; Tier B: 93 drills + 5 bench)

p25probe = p24probe + LZMESH_P25_{NOPEEK,NOPEEK_CW,NOPEEK_NC} trim knobs
+ per-entry D/F duel log (f3pp/duel-outcome/TC-skip per lazy entry).
Corpus: battery tier-full seeds 0..76 (FULL 57,904) + 1000..1003 (HOLD
3,008) + 2000..2003 (FRESH 3,008) x e00/e01/e05/e09. Tier A: COUNT-only
per cell + dec takes; Tier C: 3 knob-equivalence runs per cell;
Tier B: exact S/R liveness + duel attribution on 93 cells.
GATES: probe==cli bytes IDENT 63,920/63,920; bench 5/5 IDENT;
PROVENANCE EXACT (text-e09 19/95501 PEEK live, takes PEEK 17,
duel/tc/duel-log xchecks IDENT; takes-join +94 = sel-0 rule, agreed).

## 2. VERDICT: NO SAFE TRIM (all 3 shapes KILLED; pins named)

- Full NOPEEK: DIV 399 (363 FULL + 19 HOLD + 17 FRESH), all e09.
- NOPEEK_NC (skip cur-win peeks): DIV 381, SUBSET of full.
- NOPEEK_CW (skip chal-win peeks): DIV 126, SUBSET of full.
- Overlap: cur-only 273, both 108, chal-only 18 (s03-n53 s24-n49
  s26-n257 s35-n513 s42-n4096 s47-n4097 s60-n62 s66-n128 s70-n64
  s73-n54 s76-n255 s08-n4096 s32-n4096 s28-n65535 s46-n65535
  s1001-n32768 s1002-n128 s2002-n9999, -e09; each served purely chal).
- Pin set: pins-peek-div.tsv (399). Readers: rd4>0 in 624 e09 cells
  (alphabet 268/textlike 243/sparse 113; zero run/period/random/
  sparsepos/singlepox); 225/624 benign (served==0).
- Corpus e09: 2,011,220 lazy entries, TC-skip 60,917 far-rep,
  1,950,004 peek fires. TC's far-only skip is exactly right: residual
  live include near-rep r0win peeks serving takes (s24/s35/s66/s70).
- Do NOT build global or duel-outcome-conditioned PEEK trims; do NOT
  spend FULL gates on them. No input-legible discriminator found.

## 3. Mechanism color (Tier B: 847 live = 730 cur / 111 hw / 6 r0w; 569 served)

Served takes: sel 4/5/7 only (zero rep), legs h1/h2/h3, dist 2..35
med 8, len 3..87 med 7. Text-19: 17 curwin + 2 hwin live (both hwin
serve takes -- narrow trim dead on text alone). PEEK-SHADOW (new):
s2002-n1025 DIVs with served==0 -- sub-threshold peek win W(41,h1,
len7/dist7) loses take-gate but shadows len20/dist20; first-diff
take#2 base(42,19,20) vs nopeek(41,20,20). Take-predicated trims
unsafe too. Guard channel (i5_flood `!=0` unhooked reads): 0/399
guard-only DIVs -- structurally open, empirically void.

## 4. SPAN/LAZYPRE/FLOOD pin surface (rd>0, e09)

SPAN 1,070 / LAZYPRE 1,473 / FLOOD 2,323 cells (live-*.tsv). e05 G6:
DIR 5,467 / SPAN 1,910 / PM 891 / WIN 29. Bench exact (text-e09):
SPAN 12367/676160, LAZYPRE 2938/92906, FLOOD 49225/737180 live/dead.
Trim LAST order stands (FLOOD feeds 76.6% takes). e00/e01 paths
unhooked (zero hooked stores -- PEEK verdict unaffected, L9-only).

## NEEDS (owed back; N1/N2/N3' holders)

- N1: diet-variant FULL gate stays with fix lane (memo knobs predict,
  never ship). NEXT diet attempt needs a shadow-aware conditional
  rule, not duel outcome -- staged as predicate hunt on ASK.
- N2/N3': stand from PROVENANCE (no Air used here).
Staged on ASK: predicate-hunt drill (which input/duel features cover
the 399?); SPAN-discipline (not offset) prize sizing; flood-guard
hook audit (prove void vs 0/399 empirical).

## Non-beds (P19 rule)

DIV sets 399/381/126 + relations, reader 624 + patterns, Tier-B
847/569 attribution, served signature, shadow case, live lists
SPAN/LAZYPRE/FLOOD + G6, corpus duel/tc sums, bench reconciliations.
Re-bed only on new contradicting evidence.
