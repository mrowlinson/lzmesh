# LANE-P8-T2 (parse table-init fills -> memset-class; lanes/p8-t2)

STYLE: caveman. numbers-first. base 26339400.

## verdict

- CODE COMPLETE + CORRECT. uplift: ~+8% implied on enc-e01 cell via
  5-run-median % attribution (tight bands, separated); ABSOLUTE bench
  UNMEASURED (0/24 cells separate, load 86-111 during runs).
- gate: FULL 0 NEW + hold 0 NEW + fresh EXACT 5 + PGO-FULL 0 NEW +
  unit x3 green (0 source warnings) + TSVs/cmp committed. ALL GREEN.

## change (port/src/lzmesh_enc.c only, +15/-17)

- 5 explicit fill loops -> memset(...,0xFF,...), EXACT semantics:
  EMPTY=0xFFFFFFFF + head -1 = all-1 bits; sizes from code exprs
  (n*sizeof *p, sizeof arr, H3SIZE*sizeof), never magic.
- sites (base lines): u2_init big+small (:138/:141, uncalled legacy,
  same class) + u37_parse f3arr (:12486) + qlink (:12537, L9) +
  head (:12546, L1) + big/small (:12550/:12552). dead loop vars
  k/qn/i removed (j kept: reused at recent[] scan).
- string.h already included. memset(p,..,0) safe (size==0 qlink).

## measure-first (confirm % on tip, P7 method, load-robust)

- base e01-s22 2100it/20s sample x5: :12546 self med 9.1%
  (8.6-9.7). P7's 9-19% CONFIRMED at this base.
- post x5: :12546 = 0 all runs; _platform_memset med 1.5%
  (1.4-1.5). freed 7.6pts -> 1/(1-.076) ~= +8.2% on cell.
- redistribution balances (+8.0 vs -8.2, rounding); u37_best-line
  rise is renormalization + DWARF granularity, not new work
  (same instruction stream otherwise; out bytes identical all runs).
- out=50572 byte-identical all 10 profile runs.

## correctness (setdiff vs tmp/verify-p7, bases never re-run)

- FULL 12784: summary MATCH + findings MATCH (0 rows). hold 3008:
  MATCH + EXACT (0). fresh 3008: MATCH + EXACT same 5 ENC_DIFF.
- PGO-binary FULL 12784: MATCH + EXACT 0 NEW.
- unit: default 1064 PASS fail 0 warn 0; scalar 1064/0/0;
  pgo-unit pass fail 0, 0 codec warnings (90 -Wprofile-instr-*
  = pipeline noise on test_/cli/bench files, pre-existing class).
- bench n=1 + n=35 rc=0 both binaries (roundtrip verify).

## absolute timing (LOAD RULE)

- attempts logged tmp/p8-t2/LOADLOG.md + bench-load.log. 1-min
  load: 759 (start) -> 2.8 (1 transient min, battery running,
  unusable) -> 61-320 rest of run. NO quiet window.
- n=35 TSV pair captured at load ~100-111 as noise-record:
  0/24 separated; untouched dec cells swing +-66% (pure noise).
  NO absolute claim shipped. TSVs + cmp_bench.py + cmp committed.

## mailbox

- no questions filed (mechanical transform, no blocking need).
  answers/ re-checked: nothing for p8-t2.

## evidence (this branch)

- tmp/p8-t2/bench-{base,t2}.tsv + bench-cmp.txt + cmp_bench.py
- tmp/p8-t2/prof/cmp/{base,post}-e01-r{1..5}.sample+.log
- tmp/p8-t2/bat-{full,hold,fresh,full-pgo}/{summary,findings}
- tmp/p8-t2/unit-{default,scalar,pgo}.log + LOADLOG.md
- base bench binary built from git-show 26339400 sources.

## APPLIED-HINTS

- none (mechanical transform; no memo/hint consumed).
