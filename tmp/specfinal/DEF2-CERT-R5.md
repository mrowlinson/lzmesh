# DEF2-CERT-R5 — SPECFINAL-v8 certification (SPEC-APPLY-R5)

Date: 2026-09-18. Certifies SPECFINAL-v8.md (v7 + S5.6 pool +
S5.7.a battery; body otherwise verbatim). Reads: v7 full,
U34-Q38-LOG.md full, U34-Q40-LOG.md full, MAILBOX.md tail
(ends REFRESH153 L5258; #110-staging + REFRESH151 intact, no
blocker). No base search, no main LZMESH, no evidence, no .c.
No commits.

## §1 Identity check

v8 header = v7 history + v8 line (S5.6 pool + S5.7.a battery,
body otherwise verbatim) + changelog (v6-G3 RETIRED, 56 band
cleans, G2 24 candidates, battery77 fold) + scope pointer
here. Title flipped v7->v8. F1 line carries. PASS.

## §2 S5.6 pool-evidence checks (vs Q38 log)

- 519/500 (103.8%), 24 clean + 495 smear: Q38 §0/§3 EXACT.
- Clean 24/24; smear 495/495 class, 493-494 in-scope: §0/§3
  EXACT (in-scope split carries Q37 §5c per §4a/§5 — recorded
  in v8 implementer note, not graded here).
- Self 519/519; cross 1557/1557 EQ; 0 splits/refuses/
  counter-examples: §0/§3 EXACT.
- Q38 fresh 171 = 2 clean + 169 smear; 1900-enc harvest; 9.0%
  yield: §0/§2 EXACT.
- v6-G3 RETIRED (was 289+39=328): v7 line replaced, old figure
  quoted for audit trail. PASS.
- 56 band cleans (12 crux + 20 Q36 + 24 pool): arithmetic
  12+20+24=56 EXACT; v7 "32" superseded, quoted nowhere else.
- TWIN-G2 nff1 pooled 35 (19+15+1): Q38 §3 EXACT.
- G2 now 24 clean candidates (was 20): Q38 §5 EXACT (Q37 22 +
  Q38 2); decoder-grade still OWED — carried, never claimed.
- Q28 CONFIRMED + Q36 BAND-CONFIRMED carried: Q38 §3 EXACT.
- Evidence line: Q37/Q38 pool clause appended, hunter chain
  text otherwise verbatim. PASS.

## §3 S5.7.a battery-evidence checks (vs Q40 log)

- DET 77/77; RT self 308/308 + cross 231/231 (77/77 each
  X00/X05/X09); 385 encodes; 0 splits: Q40 §0/§2/§4 EXACT.
- Cross-matrix caveat recorded verbatim (E01-blob x
  other-level decoders assumed Q38-style; full matrix UNRUN
  per H3): §1/H3 EXACT — v8 claims no more than Q40 ran.
- Level-delta table: E00 tc1 77/77 pinned (bo15/m10/lc5/
  litc2645/dc0, len 2151-2154); E01 tc1-13 modes {2,10,18}
  dc0, collapse 11/77 byte-eq 11/11; E05 tc99-136 modes1170
  74/77 + modes1042 3/77 (bo90/104/94); E09 tc99-136
  modes1170 73/77 + modes1042 4/77; E05==E09 bytes 33/77,
  len+tc 46/77; 1042 level-jitter seed 14086: §2 EXACT.
- ib=9 universal 308/308; end_ok 308/308; fo=len-11 308/308:
  §2 EXACT.
- G1..G5 CLOSED; H1 modes1042 trigger unknown; H2 ceiling
  136 > pilot 128 (combined pool 127): §0/§5 EXACT.
- Q39 cited as pilot only (Q39 log NOT in read-allow; all
  numbers sourced to Q40 restatements). No Q39-direct claim.

## §4 Verbatim check

v8 vs v7 diff confined to: header block (L1-11 identity),
S5.6 G3/cleans/implementer paragraph, S5.6 evidence line,
S5.7.a battery paragraph (new, before S5.7 Evidence). All
other lines byte-identical (verified by diff; hunks = 4
zones only). PASS.

## §5 Verdict + gaps

Verdict: v8 CERTIFIED — both evidence folds exact, body
otherwise verbatim, caveats carried (Q37 §5c in-scope split,
Q40 H3 cross-matrix assumption, G2 decoder-grade owed, H1
hunter open).
Gaps (ride lanes, none block cert): G2 decoder-grade of 24
clean candidates (decoder lane); H1 modes1042 trigger
(hunter lane); H3 full cross-matrix if coordinator rules so
(probe lane); Q39-direct fold never owed (Q40 restates).
Zero emission legs. No commits.
