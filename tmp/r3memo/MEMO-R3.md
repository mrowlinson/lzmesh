# MEMO-R3 (resident log, lanes/r3-memo)

## brief
Poll tmp/queries/ for QUESTION-r3* + mine HINTs for decode/L9 ideas.
Local-only counts/census/beds, ZERO timing. Mailbox I/O at main abs
paths. Scratch in worktree tmp/ only. Commits local-only, never push.

## base/tip/drift
- Base lanes/lane-4 @969b3e5cf (matrix-regate). Worktree clean.
- Main checkout drift (untouched per brief): staged deletions incl
  tmp/byteexact/LANE-MATRIX-*.md + port/bench/air/r2gate/* (~matches
  sibling-lane reports of side-tracked tmp). Read regate doc from git
  show HEAD: (not worktree).

## Q/A (in-wave)
- QUESTION-r3* (new R3 wave): NONE filed at any poll (r3-textdec,
  r3-mixdec, r3-enc9 worktrees exist, all 0 commits). Old UPPERCASE
  QUESTION-R3-1..6 (byteexact era) all answered (RM1) — no action.
- Mailbox quiet entire run -> proactive HINT push duty (JOBS protocol
  item 3). No ANSWER files (no open r3 questions; Q/A diff 0 holds).

## pushes
- HINT-R3-DEC (this run, first-hand bed): decv2-era decode census,
  L0-guard CLOSED, L0-dec attribution correction (decv2 not store),
  reader-bet ceiling ~+1-3%, match histogram, lit scope, staged-A2
  closures, r3-enc9 K5/K4C pointer. Committed -f here, copied to
  main tmp/hints/HINT-R3-DEC.md.
- Beds tmp/r3memo/{mkdec3.py (45 anchored edits, 0 warn),
  census-dec3.c, census-all.txt} committed. Regenerable NOT
  committed: dec_census.c, census-dec3 bin, enc/ out/ ref/.

## bed log
- mkdec.py (r2-memo) anchors vs decv2-era dec.c: 1 miss (npre lines
  moved under R2-V1/V2) -> wrote mkdec3.py: re-anchored R2 set +
  per-substream rows + phases/npre + lanes_parse + lit legs +
  match hist + fast legs + per-block split. 45/45 x1, build 0 warn.
- 12/12 byte-gate (census==port_cli==corpus); R2 numbers reproduced
  exactly; R3R row-identity 92/92 (fixed 1 label-shift bug mid-run:
  si/n latched pre-flush; caught by identity check, re-bedded).
- R1-vs-R2 byte TSVs diffed cell-identical (attribution proof).

## NEEDS (owed back)
- N1 lane profiles (textdec+mixdec) adjudicate replay-dispatch share
  (third ask; counts bound only). N2 Air medians for ship claims.
- Staged on ASK: token-dispatch op/branch census; B-L9DELTA re-bed
  post-enc9a4; L0-bytes-regen disentangle (likely moot post-sec2).

## wall
Perf memo: own code/counts/research free; Apple wall binds (oracle
bytes via matrix TSVs only for byte-identity attribution; no
reference internals). Dirty-track memos not consumed/cited.
