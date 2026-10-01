# PARTIAL-p29-mf FINAL (2026-10-01 ~08:45Z) — DONE, claim released

lane p29-mf | branch lanes/p29-mf @64be5748 | base 25236985 drift 0
commits local-only (a43362f7 code + 64be5748 evidence/doc). NEVER pushed.

## verdicts (Air-gated): SHIP A1, SHIP A2, SHIP A3 (stack), KILL B
- A1: 4 SEP (text L1+3.3 L5+4.0 L9+3.9, mixed L5+3.0), 0 slower.
- A2: 2 SEP (L5 +4.2/+3.0), 0 slower (warm run; incremental unmeasured).
- A3 stack: 4 SEP (text L1+2.4 L5+7.6 L9+4.4, mixed L5+5.9), 0 slower.
- B runskip: KILLED (own 52/1504 + bench DIVs; memo T-ladder triangulates).
- bytes: FULL/HOLD/FRESH NEW=0 FIXED=0 x9; oracle-gate 12/12; units 1076 x8.

## landing pointers (parent)
- merge lanes/p29-mf (port/src/lzmesh_enc.c +94/-69 + tmp/p29mf + LANE doc).
- force-add at land (P28 precedent): tmp/queries/QUESTION-p29mf-1/2.md +
  tmp/PARTIAL-p29-mf.md (this file) + tmp/hints/answers/ANSWER-p29mf-1/2.md
  (memo-owned, already on main disk).
- staged, NOT chased: g6big-only run-interior skip 0/758 (memo crumb,
  diet-shaped, prize-unknown).
- claim tmp/CLAIM-p29-mf.md REMOVED at end. worktree tmp/wt-p29-mf kept.
- remote Air job dir cleaned; main root clean (p29mf/ pull dir removed).
