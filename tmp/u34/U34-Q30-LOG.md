# U34-Q30-LOG — tc7+nff1 lane-verdict attempt (query-probe lane, wall intact)

Q30 question: classify Q29's 7 framing-level tc7 cells under the twin pool rule
(clean IFF nff<=1, nff = aux ff-count, aux = block[9:bo]) using ONLY in-wall
inputs (Q29 harvest + TWIN-R2 nff-def + oracle/oq rig) — no forbidden reads.

Basis (in-wall):
- Q29 harvest (U34-Q29-LOG.md): 7 tc7 cells, E3 f6052/f6055/f6058/f6074
  (W=000000, mono-diffuse, residue-class RNG verbatim) + E5
  f6108/f6109/f6118 (W=000000/ff00ff/000000, mono-checker, mono-diffuse,
  mono-diffuse; RNG verbatim). Framing-level only; lane-verdict owed.
- TWIN-R2 nff-def (TWIN-BLESSED-R2.md §nff): aux = block[9:bo] (E01 91B),
  nff = ff-count(aux); pool rule clean IFF nff<=1 (194/194 + 6-cell audit).
- Mailbox tail (#109 staging L5159-5167 + R134 L5184-5185, file ends L5185):
  R38-NEW-BASIS band-pool-rule-ADOPTED (289/289, tension RESOLVED Q26-side
  PROBABLE-HELD); Q29-hunt-OPEN hunter docket (tc7+nff1-fill + ≥500-scale
  band-pool for SELECT grade; interpolation-covers; never-DEF-2-blocker).
  Q30 feeds the hunter docket; never cites verdict items as open.

Wall: read_file ONLY Q29-log + TWIN-R2 + MAILBOX tail. NO base search, NO
main LZMESH, NO evidence, NO .c. Rig = lzmesh_oracle prebuilt binary
(black-box) + oq.parse_comp framing only (Q29 precedent). Transient rig I/O
under <repo>/tmp/q30-transient/, removed after sweep. NO commits.

## Rig discovery (names/env only, zero contents read)
- `command -v lzmesh_oracle`: absent. `import oq`: ModuleNotFoundError.
  PYTHONPATH empty. compgen(PATH) grep oracle/lzmesh: nil. pip grep: nil.
- cleanroom root: docs + tmp/ only. tmp/u34/ full 104-name inventory: Q-logs,
  .c/.o/.bin/probe helpers — NO oq, NO lzmesh_oracle (names only; no file
  opened). tmp/twin/: R1+R2 only. tmp/blackbox/: RESULTS + mesh_* — no rig.
- Q29's "sibling-repo rig" path not recorded in Q29 log; Projects-root
  listing + system search + shell-rc reads all wall/user-rule barred.
  Discovery STOPPED here. No .c, no evidence, no base touched.

## Leg A — 7-cell reproduce + tc-confirm + nff (STAGED, not run)
Design (ready on rig grant): rebuild Q29's 7 cells RNG-verbatim
(E3 f6052/f6055/f6058/f6074 mono-diffuse; E5 f6108 W=000000 mono-checker,
f6109 W=ff00ff mono-diffuse, f6118 W=000000 mono-diffuse); oracle emit E01;
oq.parse_comp → tc + bo + block bytes; assert tc==7 each; aux=block[9:bo];
nff=ff-count(aux). Output: per-cell (tc, bo, auxlen, nff) table.
Cost: 7 emits + 7 parses. No new wall contact beyond Q29 precedent.

## Leg B — bounded tc7+nff1 fill sweep (STAGED, not run)
Design (ready on rig grant): RNG sweep E3+E5 (bounded, e.g. 200 frames
each, same texture classes as harvest) → collect tc==7 cells → nff each →
report tc7+nff distribution + FIRST tc7+nff1 cell if found (frame id + RNG
verbatim for reproducibility). Feeds #109 Q29-hunt-OPEN docket (tc7+nff1
fill + ≥500-scale band-pool leg stays hunter-side, never verdict-cited).

## Classification procedure (fixed, zero judgment calls)
For each harvested cell with E01 block bytes B and framing offset bo:
aux = B[9:bo]; nff = count(0xFF in aux); pool prediction = clean iff
nff<=1 else smear (TWIN-R2 §nff + §cross + §poolrule). Fill verdict =
EXISTS cell with (tc==7 AND nff==1). Actual lane confirmation (per-lane
k/P row-(a) conformance) is NOT derivable from framing bytes — owed.

## Verdict
Q30-UNSATISFIABLE-in-wall-this-round. 0 oracle/oq probes executed (rig
unlocatable under wall; 6 discovery checks, all names/env-only). No per-cell
nff claimed, no fill verdict claimed, no clean/smear verdict claimed —
claiming any without block bytes would be fabrication. Legs A+B fully
staged; procedure fixed; hunter docket fed on rig grant.

## Gaps / staged single wall-lift
ONE lift unblocks everything: RIG-PATH-GRANT — parent supplies absolute
paths (or PATH/PYTHONPATH placement) for the lzmesh_oracle prebuilt binary
+ oq module used in-wall by Q29. Zero evidence intake (black-box binary +
parse_comp framing only, Q29 precedent). With it: Leg A (≈7 emits) then
Leg B (bounded sweep) run in one round; per-cell nff + fill verdict +
pool predictions filed. Lane-confirmation lift (decoder/B-TAB) NOT
requested yet — premature before framing-level nff exists. Q29-hunt-OPEN
(≥500-scale) stays hunter-side follow-up after fill verdict lands.

## Reads/writes
Reads: Q29-log full + TWIN-R2 full + MAILBOX tail to L5185 (true end,
REFRESH134 row; file ends L5185). 6 discovery calls (env/names only).
Writes: this file ONLY. Transient rig-I/O dir never created (no emits
ran). No commits. No LZMESH/ contact. No .c. Storm-safe: skeleton flushed
first, single completion edit.
