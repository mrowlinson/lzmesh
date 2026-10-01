# LANE-P25-DIET (PEEK-trim diet: KILLED with proof, family closed)

lane: p25-diet | base: lanes/lane-4 @365a3343 (tip verified, drift 0)
branch: lanes/p25-diet | box: LOCAL only (counts/bytes, load-robust; no Air)
TARGET: fixed-cost gap via dead-store diet (PEEK 95.5K writes / 17 takes)
evidence: tmp/p25diet/ (mkdiet.py, enc_diet.c, verify.py, tcext.py,
rederive.tsv 624 rows, tcext.tsv) | status: KILLED (no-safe-trim VERIFIED)

## 0. HEADLINE (kill, first-hand)

HINT-P25-PINCELLS says NO SAFE TRIM (399/381/126 DIV). Re-derived
INDEPENDENTLY (own knob from base sources, own byte compares): cell-by-cell
agreement 624/624 on all 3 shapes + TC-extension DIV=5 (4 named near-rep
cells + 1 NEW: s47-n65537-alphabet-e09). Canon text-256k (79169) + mixed-128k
(32708) both DIV under full NOPEEK. No surviving trim shape: global,
duel-conditioned, take-predicated (shadow), and TC-residual trims all dead.
NO diet variant built, NO FULL gate spent, NO Air consumed. Kill fast: done.

## 1. Independent re-derivation (not memo trust)

Probe: mkdiet.py patches base lzmesh_enc.c copies ONLY (port/ untouched):
env-gated skip of the T4 peek-store block (LZMESH_P25D_{NOPEEK,NC,CW,TCEXT}),
0 warnings (-Wall -Wextra), knob-off byte-identical to base build.
Roster: memo pin lists as cell NAMES only; every verdict re-derived here.

624-reader matrix (rederive.tsv), e09, base diet_base_cli vs diet_cli:
- full NOPEEK: mine DIV=399, memo 399, agree 624/624
- NC (skip cur-win): mine DIV=381, memo 381, agree 624/624
- CW (skip chal-win): mine DIV=126, memo 126, agree 624/624
- knob-off: 624/624 IDENT (probe neutral)
- roundtrip: 399/399 DIV cells dec(base)==dec(nopeek)==input (real
  re-encodes, not corruption)
- benign 225/225 IDENT under full removal (served==0 tolerated, confirmed)
- canon: text-256k n=262144 out=79169 DIV; mixed-128k n=131072 out=32708 DIV
  (outs match q5 SMOKE bytes EXACT)

## 2. TC-residual closure (tcext.py: TCEXT DIV=5/624)

TCEXT extends stock's far-only TC skip (cdist>19) to near-rep (any cdist):
DIV on all 4 memo-named near-rep-live cells (s24-n49 s35-n513 s66-n128
s70-n64 alphabet-e09) + s47-n65537-alphabet-e09 (NEW 5th, memo full/nc/cw
all DIV, mine agree). TC's far-only boundary is EXACTLY right; the residual
is load-bearing and untrimmable by duel outcome. Overlap/blocking classes
(cur-only 273 / both 108 / chal-only 18) reproduced via the 624/624 matrix.

## 3. Kills banked (this lane, first-hand bytes)

1. Global PEEK trim KILLED: 399 DIV incl HOLD 19 + FRESH 17 (fresh-seed live
   confirmed independently — roster cells re-derived, not trusted).
2. Duel-conditioned trims KILLED: nc 381 + cw 126, both SUBSETs of full
   (re-derived subsets match: nc-only 0, cw-only 0 per matrix).
3. Take-predicated trim KILLED by reference: shadow case s2002-n1025
   re-derived DIV (in matrix); served==0 attribution is memo's (no
   provenance in this probe — stated, not claimed).
4. TC-residual trim KILLED: TCEXT 5 DIV (4 named + 1 new).
5. Diet-stack V6b base untouched: no variant stacked (nothing to stack).

## 4. Mailbox + hazards + protocol

- Q1 (QUESTION-p25diet-1): predicate-hunt ASK (DIV vs 225 benign features,
  shadow scope, narrowest shadow-aware rule). Q2 (QUESTION-p25diet-2):
  s47 drill + guard-hook audit + SPAN-discipline prize sizing. answers/
  re-checked at finalize: no same-wave answers yet (memo async).
- NEEDS honored: N1 MOOT (no variant; 624-cell matrix is the adjudicator),
  N2/N3' UNUSED (kill needs no timing; 0 Air slots), N3 reused (p24-fixed
  job24a base 45.33 n=70).
- 3 hazards: MOOT — no Air used (no quiet-wait/serial/pipe-floor exposure);
  all counts LOCAL (load-robust byte compares; spawn untimed, never quoted).
- Sizes/pins unchanged: port/ == base EXACT (git status: only tmp/p25diet/
  + this doc added); base `make test` GREEN (api 41/41, roundtrip 152/152,
  cli smoke 9/9, ROOT-TEST-GREEN).

## 5. NEXT (for parent)

PEEK family CLOSED — do not re-propose PEEK trims in any duel/outcome/
take-predicated shape. Next diet direction is SPAN-discipline (coverage,
not offset: memo prize sizing ASKed in Q2) or LAZYPRE rules from the live
lists; FLOOD trim LAST (feeds 76.6%). Staged: Q1 predicate-hunt answer may
nominate a shadow-aware conditional rule — gate it here if one appears.
