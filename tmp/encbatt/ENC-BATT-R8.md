# ENC-BATT-R8 -- L0 B-TAB pads (FIX-H) + tie/qm offline (EXEC)

Date: 2026-09-18. Lane: ENC-BATT (execution). Confinement: LZMESH-cleanroom
only; zero main-LZMESH contact. No commits. Follows ENC-BATT-R7 (COMPLETE:
47,740 cells, 4,036 ENC_DIFF, failset byte-identical to R6b).

STATUS: COMPLETE (R8b battery: 47,740 cells, 3,999 ENC_DIFF, zero
every other bucket; vs R7: FIXED 37 / REGRESSED 0 / 9 same-key pad-only
moves, all e00).

## 1. RESULT (headline)

- R7 READ FULL; verdict ADOPTED (COMPLETE) + R7 section 7 taken as orders.
- R8 no-fix battery: 47,740 cells, 4,036 ENC_DIFF, byte-identical to R7
  (0 FIXED / 0 REGRESSED / 0 same-key; third identical failset R6b=R7=R8).
- FIX-H (L0 B-TAB pads, NEW FINDING): oracle fires B-TAB(lastL,k) pads at
  L0 with lastL = length of LAST SYMBOL dealt to the lane (not lane bytes
  as port assumed); 896-lane fit (91 fire + 805 quiet, 0 miss either way).
  Direct repro: 37/215 residual cells fixed (22 alphabet + 14 textlike +
  1 sparse). R8b battery (with FIX-H): 3,999 total as predicted.
- e00: 215 -> 178 (-37). e01/e05/e09 unchanged (1,822/996/1,003).
- Pass%: 43,741/47,740 = 91.62% (R7: 91.55%).
- A4e tie-key search: 128 PM-key variants x 6 definite ties => NO fit
  (best 2/6 + 894 broken rows). NEGATIVE (data, not forced).
- A4b qm validation: gap>=3 rule holds on 682 (cell,q) samples; M==4 2D
  rule 84/84; r-s48-n255 stands as SOLE singleton exception. NO FIX.
- Residual census (frame parser, NEW TOOLING): 287 sparse blocks are
  oracle-SUBOPTIMAL (port PM-optimal, oracle worse -- WONTFIX class);
  18 true tree-misses (oracle UP, port DOWN); ties widened 6 -> 37 blocks;
  3 qm-gap-2 cells (s19/s48/s71-n*-textlike); 1 KIND COMP>RAW.
- `make unit` green with FIX-H (exit 0; fail=0 all); m30-E XFAIL KEPT.

## 2. FIXES APPLIED (this round: FIX-H)

### FIX-H: L0 B-TAB pads (lastL = last-sym-len)

Packing-only blocks (same sym+meta tables, same len, bytes differ) traced
to last-lane-byte pad bits: oracle ORs nonzero P where port emits 0.
P values {8,32,96} = B-TAB value set; key is NOT lane bytes (lanes have
1000+ bytes, B-TAB lists only lastL 7/9/10) but the last symbol's LENGTH
in that lane: P == B-TAB(lens[last sym of lane], k) on 91/91 pad lanes;
converse 805/805 agreeing lanes have B-TAB == 0.
Port: `lzmesh_u35_emit_inner` ORs `(P<<m)` into each lane's last byte
(L0-only gate; lanes without syms keep P=0; kk==0 lanes untouched).
Pure last-byte OR: bitc/lengths/tot/rollback/gates untouched. L1+ keeps
zero pads + existing decline (unvalidated there; stays open as R4-A3-L1).
R4-A3 carve-out ("B-TAB does not fire at L0") REFUTED for pads (it fires;
keyed on last-sym-len); L1+ emission still open.

### Files changed

- `tmp/portrepo/src/lzmesh_enc.c`: FIX-H pad block (~20 lines in
  `u35_emit_inner`). No test changes (m30-E XFAIL still XFAILs).

## 3. VERIFICATION BEFORE BATTERY

- `make port_cli`: rebuilt, zero warnings (cc -O2 -Wall -Wextra).
- `make unit`: exit 0 (943 PASS lines); fail=0 all suites; m30-E XFAIL
  KEPT (`shaper12cd-L0 E n=315`); same 6 pre-existing e00 XPASSes.
- PM reimpl: 5,809/5,809 sym+meta .qx rows exact (both caches).
- Frame parser validated: 19/19 cached oracle tables reproduced from raw
  oracle bytes; all 430 residual outputs block-parse clean, END-ok.
- FIX-H direct repro: 37/215 R7-e00-residual inputs now byte-identical
  (22 alphabet + 14 textlike + 1 sparse); predicted set == fixed set.
- Wrapper transparency: probe shard (wrappers) reproduces R7 s00-e00
  fails 4/4 incl sha; CLI learned: `<bin> enc|dec e00` via stdio.

## 4. FIX-VS-SPEC LEDGER (rev R7 section 4)

| Item | R7 disposition | R8 disposition (interim) |
| R4-A4 (Huffman limit rule) | RULE FITTED + LANDED; residue A4b/c/d/e | A4e simple-key NEGATIVE (0/128); A4b VALIDATED (3-cell outlier class); A4c now 18 crisp tree-miss samples (R9); A4d open; ties 6->37 samples, Huffman+clamp hypothesis (R9) |
| R5-A5 (E-B6 degenerate meta) | CLOSED by FIX-G | unchanged |
| R4-A3-L1 (L1+ B-TAB emission) | open; u35 keeps declining | SPLIT: L0 pads RULE FOUND + LANDED (FIX-H); L1+ still open, zero-pad kept |
| R3-A1 (L1 P0-insert model) | open (spec lane) | unchanged (record-only, not this lane) |
| R2 L3-L9 / e01-e09 general COMP | architectural | unchanged |
| NEW sparse-subopt class | (in ties hypothesis) | 287 blocks oracle-suboptimal, port PM-optimal; R6 tie hypothesis REFUTED for sparse; WONTFIX unless oracle-mimicry desired |

## 5. RESIDUAL NOTES (R8 findings)

- Tie-key space (lexdir, prefix, expand, child, base, listorder,
  pairing): best 2/6 ties + 894 broken; single flips fix <=1 tie,
  break >=179; listorder/base/prefix no-ops. Oracle assignment rule is
  not a small PM-key perturbation (or not PM). R9: fit on 37 samples
  (`results/encbatt-r8foren/r9ties.json`) or non-PM hypothesis.
- 18 P-SUBOPT@OPT textlike-small (all oracle-UP/port-DOWN, omax=pmax+1,
  1-2 bits): crisp A4c/tree residue (`r9treemiss.json`). Tree tweak = R9
  (needs corpus refit + battery validation; not a minimal R8 fix).
- 3 META-DIFF qm cells (s19-n129, s48-n255, s71-n256 textlike; oracle
  qm5 vs port qm4, same sym tables+len): A4b outlier class widened 1->3
  (same meta shape). R9: 3-sample separator hunt.
- 1 KIND COMP/HUF>RAW (alphabet small, oracle COMP port RAW): port gate
  decline; single cell, R9.
- Sparse 287 O-SUBOPT@PM blocks (77 multi cells + 29 small blocks): port
  BEATS oracle on data cost at same-or-better maxlen. Fixing = mimicking
  oracle's suboptimal heuristic (perverse). Recommend WONTFIX (record).
- Multi-block walk DONE (105/105 multis): schedules identical oracle/
  port everywhere; 49 ident + 49 symident(meta/pads) + 4 tie + 258
  oracle-subopt blocks; 0 kind-diffs. Sparse-multi port-BIGGER (68/77
  cells) explained: oracle-subopt tables + (ex-)pads, not ties.
- Tooling (tmp/encbatt, new): r8anal/r8pm/r8val/r8fit/r8fit2 (PM
  reimpl + key search), r8wrap.py + r8repro.py (CLI crack + 215/215
  repro), r8walk.py (frame parser + walk), r8tab.py (PM-opt census),
  r8meta.py (meta census + R9 datasets), r8ties.json.
- Forensics dir: `tmp/portrepo/results/encbatt-r8foren/` (215 oracle +
  215 port outputs, e00.json, multis.json, r9ties.json, r9treemiss.json).
- Probe dir: `tmp/portrepo/results/encbatt-r8probe/` (wrapper validation).

## 6. RE-RUN RESULTS (FINAL -- R8b)

R8 no-fix command (same 10-shard layout as R2-R7):
`battery.py --oracle ./oracle_probe --port ./port_cli --out
results/encbatt-r8/shard<off> --tier full --seeds <n> --seed-offset <off>
--selectors e00,e01,e05,e09`
(10 parallel shards via xargs -P10; idempotent runner
/tmp/encbatt_shard_r8.sh; all shard exit=1 = battery FAIL-verdict code.)

- Cells: 47,740. ENC_DIFF: 4,036 (== R7). Every other bucket zero.
- By selector: e00 215, e01 1,822, e05 996, e09 1,003 (all equal R7).
- vs R7 failset: FIXED 0 / REGRESSED 0 / SAMEKEY-DIFFBYTES 0.
- R8b (with FIX-H, same layout, /tmp/encbatt_shard_r8b.sh): Cells
  47,740. ENC_DIFF: 3,999 (R7: 4,036; -37). Every other bucket zero.
- By selector: e00 178 (R7: 215), e01 1,822, e05 996, e09 1,003.
- vs R7 failset: FIXED 37 (all e00: 22 alphabet + 14 textlike + 1
  sparse -- exactly the repro-predicted set) / REGRESSED 0 /
  SAMEKEY-DIFFBYTES 9 (all e00: pads fired 1-3 bytes each, cells still
  diff on co-resident tie/rulemiss blocks; verified pure B-TAB ORs).
- e00 residual 178 = sparse 110 + textlike 60 + alphabet 8.

## 7. REMAINING CLASSES + NEXT LEGS (R9 orders)

- R8-T1 (ties, 37 blocks): signature oracle {L,L,L} vs port {L-1,L+1,
  L+1} with f1=f2+f3 (14x at L=5 alone); oracle BALANCES 2:1:1 triples
  where PM skews. R9 hypothesis #1: oracle = Huffman + limit clamp
  (deflate-style overflow correction). Test offline vs `r9ties.json` +
  preservation on non-tie cells before any landing.
- R8-T2 (tree-miss, 18 textlike-small, all oracle-UP/port-DOWN,
  omax=pmax+1, 1-2 bits): corpus refit of v3 tree thresholds + battery
  validation. `r9treemiss.json`.
- R8-A4b (qm outlier class, 3 cells s19/s48/s71-n*-textlike, IDENTICAL
  mfreq [27,0,1,2,3,5,10] gap-2 oracle-qm5): separator hunt vs 138
  gap-2->4 population, or accept 3-cell residue.
- R8-SUB (sparse oracle-suboptimal, 287 blocks): port PM-optimal beats
  oracle; recommend WONTFIX (record; fixing = oracle-mimicry).
- R8-K1 (KIND COMP/HUF>RAW, 1 alphabet small): port gate decline;
  single cell.
- R8-PAD-L1 (L1+ pads): FIX-H gated L0-only; L1+ firing unvalidated,
  stays open under R4-A3-L1 (spec lane input welcome).
- R3-A1 P0-hunt (spec lane); R2 L3-L9; e01/e05/e09 general COMP;
  A4d ultra-skew (zero battery impact).

## 8. ARTIFACTS

- Report: this file (INTERIM flushed pre-battery, INTERIM-2 on FIX-H,
  FULL on R8b completion; single file updated in place).
- Battery: `tmp/portrepo/results/encbatt-r8/` (no-fix: 4,036, kept) +
  `results/encbatt-r8b/` (FIX-H Final: 3,999).
- Forensics: `results/encbatt-r8foren/` (215+215 outputs, e00.json,
  multis.json, r9ties.json, r9treemiss.json); probe:
  `results/encbatt-r8probe/` (wrapper validation).
- Source: FIX-H in `tmp/portrepo/src/lzmesh_enc.c` (uncommitted, ~20
  lines); tooling `tmp/encbatt/r8*.py` + `r8ties.json`.
