# ENC-BATT-R22 -- ARCHITECTURAL batch 7: TAILREP + FRESHVIS + U33 (EXEC)

Date: 2026-09-20. Lane: ENC-BATT (execution). Confinement: LZMESH-cleanroom
only; zero main-LZMESH contact. No commits (cleanroom has no git; no
worktree/branch possible — recorded). Follows ENC-BATT-R21 (COMPLETE
231L: 47,740 cells, 3,841 ENC_DIFF, FIXED-94 vs R20, REGRESSED-0; FIX-O +
FIX-P landed; R22 orders in §7).

STATUS: PARTIAL-1 (leg 2 TAILREP LANDED as FIX-Q + unit green + copy
validated FIX-1/REG-0; legs 1+3 OPEN; battery NOT re-run).

## 1. RESULT (headline)

- R21 RE-VERIFIED (adopted COMPLETE-231L as §7 orders source; wave-2
  steps 1-5 all confirm green, no rework): md5 aff13e9b pre-land,
  battery 47,740/3,841 (pass 91.95%), r21diff FIXED-94/REGRESSED-0/
  SAMEKEY-0, unit 956/13/0 m30-E XFAIL kept, build zero warnings.
- R21 §7 orders taken (ARCH batch 7): leg 1 ARCH-FRESHVIS + leg 2
  ARCH-TAILREP + leg 3 ARCH-U33. This packet: leg 2 ONLY (smallest,
  concrete: s02-n59-alphabet o59/p65 + run-tail census).
- OWNS-PATHS EXPANSION recorded: wave owns (R21.md + enc.c) exhausted
  (proven: unit green + build clean + battery verified); expanded to
  nearest uncovered area = this R22 file + continued enc.c (same lane
  family, R21 §7 orders). No other lanes touched.
- RESULT: TAILREP RULE FOUND (L1 rep0 take iff run+tail>=10, tail=n-P;
  60-cell FIXN64+P46 map + 8 disambig probes, r+t wins over P-boundary
  8/8) + FIX-Q LANDED (veto only firing heads; s02 byte-AGREE) +
  validated (failset 3,841: FIX-1/REG-0/MOVE-0; sweep 279: 24/24 moves
  byte-agree FIX, 0 REG) + unit green (956/13/0, m30-E kept).
- Pass% (predicted, battery NOT re-run): 3,840 (3,841-1 s02), 91.96%.

## 2. FIXES APPLIED (this round: FIX-Q landed; 1 leg executed)

### Census (run-tail class): exactly 1 member

- Over R21 e01 fail vectors (n<=4096): REPHEAD-ONLY (oracle COMP tok=1
  dist=0 + port RAW + no-fresh6 + rep-head P<=257) = 1: s02-n59
  (head P=53, run=3, tail=6). Class size 1 → max predict +1, as
  ordered. (1,412 other-shape, 346 skip-size.)

### s02 anatomy: oracle tok=1, veto spurious

- Oracle s02 = single COMP (ds=59, bo=11, fo=48, modes=74, tok=1,
  len=1, lit=59, dist=0) → litonly, NO take. Port RAW via
  u35_no_rep_take (a1x3 head at P=53). L1 rep floor=2 passes, P=53
  step-1 VIS → old model says take; oracle disagrees → boundary
  unknown → map (r,t).

### Map: r+t>=10 (P-boundary confound killed)

- Synth: s02-like 4-symbol alphabet streams, single RUNV run (r),
  tail (t), no other heads, no fresh6 (r<=5 only: r>=6 self-matches
  fresh6 at dist 2, can never be rep-head-only).
- P46 map (44 rows valid): r=2 control 1/1 agree once keep passes
  (n>=58); r=3,4 take iff t>=10; r=5 takes from t>=5.
- FIXN64 (n=64, P=64-r-t, 52 cells): T(3)=7, T(4)=6, T(5)=5 → take
  iff r+t>=10. Confound: all boundaries also P=54 → disambig.
- Disambig 8/8 for r+t: P=50/r3/t6 (r+t=9) o=1 kills P-rule-take;
  P=56/r5/t6 (r+t=11) o=2 kills P-rule-skip. RULE: take iff r+t>=10.
- s02: r+t=9 → no take ✓.

### U35-REP (FIX-Q): LANDED in tmp/portrepo/src/lzmesh_enc.c

- Copy (content-anchored OLD-function replace; build clean, zero
  warnings): veto head at P fires iff run+tail>=10 (run counted
  exactly lo/hi; tail=n-P; P<=257 zone kept).
- Copy validation: s02 byte-AGREE (o=c=59); failset 3,841 FIX=1/
  REG=0/MOVE-0 (FIX==s02 predicted); sweep 279 (N=64/200/1000 x
  r2-5 x t2-14 x 3 seeds) 24/24 moves byte-agree FIX, 0 REG
  (192 stylediff = take-zone + keep-fail, copy==port bytes).
- Fix (1 edit): u35_no_rep_take body (FIX-Q comment). P>=258 +
  multi-head + no-head paths byte-identical (veto still fires all
  r+t>=10 heads).
- Blast radius: cert-newly-passing inputs only (old-veto + all
  heads r+t<10); every observed move is a byte-agree FIX.
- md5 d99add3b... (was aff13e9b). Diff vs R21 base = FIX-Q ONLY.

### Not landed / record-only

- Leg 1 FRESHVIS (P-edge 21, S>=14? hypothesis): OPEN, dataset
  r21work/overmap.log untouched.
- Leg 3 U33 (SHAPE-E5 census): OPEN.
- R21-S63/QM-handoff, T2 PARKED, SUB WONTFIX, PAD CLOSED: stand.

## 3. VERIFICATION (pre-battery)

- `make port_cli`: rebuilt clean, zero warnings (FIX-Q).
- `make unit`: exit 0; 956 PASS-lines (950 PASS + 6 XPASS); 13 XFAIL
  (== R21); 0 FAIL. m30-E XFAIL KEPT (identical line).
- Smoke: s02 portlen 59 == oracle (was 65 RAW); byte-identical.
- Battery NOT re-run (10 shards x ~50min out of window): §6 empty.

## 4. FIX-VS-SPEC LEDGER (rev R21 section 4)

| Item | R21 disposition | R22 disposition |
| R4-A4 (Huffman limit rule) | tie-DOWN hypothesis to QM | unchanged |
| R2 L3-L9 / e01-e09 general COMP | -3 BTAB, -91 OVER | -1 REP (FIX-Q); take-shape still missing |
| R21-BTAB / R21-OVERMAP | CLOSED (landed+verified) | stand (re-verified this wave) |
| R22-TAILREP (rep veto r+t) | — (new) | FIX-Q LANDED (rule r+t>=10; 1 corp + 24 synth FIX, 0 regress) |
| R22-FRESHVIS (P-edge 21) | — (new) | OPEN (leg 1 next) |
| R22-U33 (SHAPE-E5) | — (new) | OPEN (leg 3 next) |

## 5. RESIDUAL NOTES (R22)

- s02 class CLOSED (1/1 cleared). O35-only remaining: 3
  (s17/s65-n4097 + s40-n9999 NCAP; rep-veto member gone).
- NEW SCENT (R23 candidate): no-head litonly disagree — 2 synth
  cells (n=64 4-symbol, r=2 no heads) oracle COMP tok=1 fo=48
  olen=59 vs port RAW plen=70. Not veto (no heads): BTAB-decline
  over-fire vs keep-margin vs layout — undiscriminated. Repro =
  r22tailrep synth(P,2,t) seeds (P=55,t=7),(P=51,t=11).
- r>=6 runs can never be rep-head-only (fresh6 self-match at
  dist>=2) — census/map need not cover r>=6 for this family.
- Take-zone (r+t>=10) oracle tok=2 cells stay DIFF (port has no
  u35 rep-take emit) — scheduler/take-shape territory, not cert.
- Tooling on disk: tmp/encbatt/r22tailrep.py (census+map) +
  r22tailval.py (copy build+failset contrast) + r22work/
  (tailrep.log, tailval.log, unit-r22.log, enc-tailrep.c,
  r22tailrep-cli).

## 6. RE-RUN RESULTS (EMPTY -- battery not re-run)

- Predicted: 47,740 cells, 3,840 ENC_DIFF (s02 fixed), pass 91.96%.
- Next wave: run 10-shard battery on FIX-Q source + r22diff vs R21
  (expect FIXED-1/REGRESSED-0/MOVE-0) then COMPLETE.

## 7. REMAINING CLASSES + NEXT LEGS (R22 orders cont.)

- R22-TAILREP (FIX-Q): LANDED + VALIDATED (copy proof; battery
  pending). CLOSED pending battery confirm.
- Next packet: leg 1 ARCH-FRESHVIS (P-edge 21 etiology, S>=14?
  probe; dataset r21work/overmap.log) + leg 3 ARCH-U33 census.
- Avoid-list += u35-rep-veto (landed). All prior avoid-list stands.

## 8. ARTIFACTS

- Report: this file (PARTIAL-1: leg 2; legs 1+3 + battery open).
- Source: FIX-L..FIX-P + FIX-Q (md5 d99add3b...; FIX-Q-only diff).
- Tooling: `tmp/encbatt/r22*.py` (2 scripts) + `r22work/` (3 logs,
  1 enc-copy pair + cli).
