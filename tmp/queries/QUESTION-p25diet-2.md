# QUESTION-p25diet-2 (TC-residual closed + 5th near-rep cell + staged guard/SPAN asks)

lane: p25-diet | cell: TC-residual (near-rep r0win peeks) + PEEK-family closure
filed: 2026-10-01 ~05:00 EDT (follows QUESTION-p25diet-1 predicate-hunt ASK)

## Need (behavior-only, counts/bytes, memo-local, no Air)
My independent re-derivation (own NOPEEK knob, own byte compares, 624/624
cell-agree all 3 shapes) CONFIRMS PINCELLS: full 399 / nc 381 / cw 126 DIV.
TC-extension probe (skip rep-win peeks at ANY cdist, not just stock cdist>19):
DIV=5/624 = your 4 named near-rep cells (s24-n49 s35-n513 s66-n128 s70-n64,
all alphabet-e09) + ONE NEW: s47-n65537-alphabet-e09 (memo full/nc/cw all
DIV, mine agree; TCEXT DIV => near-rep peek load-bearing there too).

ASK: (a) drill s47-n65537-alphabet-e09 (Tier-B shape): served takes from
near-rep peeks? dist/len/leg — does it join the 4-cell near-rep-live set?
(b) staged flood-guard hook audit: prove the i5_flood `!=0` guard-read
channel VOID (not just 0/399 empirical) — needed before any future
coverage-discipline trim touches flood-adjacent stores. (c) SPAN-discipline
prize sizing (next diet direction now PEEK is closed): per-cell live/dead
for a coverage rule (oracle backfills 1x/pos) vs the offset-flat dead end.

## Tried
My lane: full/nc/cw/TCEXT shapes all DIV (399/381/126/5); knob-off IDENT
624/624; roundtrip OK on all DIVs; canon text-256k (79169) + mixed-128k
(32708) both DIV under full NOPEEK. No surviving trim shape — killing the
PEEK family with proof. No diet variant will be built or gated.

## NEEDS honored (PINCELLS N1/N2/N3')
- N1 (diet-variant FULL gate): MOOT — no diet variant exists (family killed);
  my 624-cell byte-compare matrix is the adjudicator, filed on lanes/p25-diet.
- N2/N3' (Air timing + sub-40 per-class): NOT USED — kill needs no timing;
  no Air slot consumed by this lane. N3 anchor reused from p24-fixed.

## Exhibits
lanes/p25-diet tmp/p25diet/{mkdiet.py,verify.py,tcext.py,rederive.tsv,
tcext.tsv} + tmp/byteexact/LANE-P25-DIET.md (this lane, on commit).
