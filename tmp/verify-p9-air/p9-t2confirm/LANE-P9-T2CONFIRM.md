# LANE-P9-T2CONFIRM — landed-T2 vs pre-T2 gated confirm, Air slot 2

STYLE: caveman. base 9661aafe. branch lanes/p9-t2confirm. timing-only: port/ == base.

## 0. verdict

- T2 CONFIRMED, encode-only speedup. Quote n=70 (protocol doubling; n=35 agrees cell-for-cell).
- text enc: L1 +4.2% / L5 +2.5% / L9 +11.6% SEPARATED faster. L0 +0.7% OVERLAP (NOISE).
- mixed enc: L1 +9.5% / L5 +6.8% / L9 +26.7% SEPARATED faster. L0 -2.2% SEPARATED SLOWER (stable both n).
- e01 (enc L1, brief's named cell): SEPARATED faster both corpora, both n. text +3.8/+4.2, mixed +9.4/+9.5.
- All dec cells OVERLAP (text -0.2..-0.5%, mixed -1.4..+0.6%). zeros all 0.0% OVERLAP (timer-floor).
- 7 SEPARATED / 17 OVERLAP at both n=35 and n=70. Same cells, same signs. 0 suspect flags n=70.
- Byte-ident: 12/12 (3 files x e00/e01/e05/e09). T2 = pure timing change, no output delta.
- 0 gate refusals both runs. P8's T2 UNMEASURED tag now MEASURED: ship-positive on timing (parent ships).

## 1. setup (Air: MacBookAir.lan, M1, ncpu=8, clang 16.0.0)

- Air checkout $HOME/Projects/LZMESH-cleanroom @ 9661aafe, clean before + after. Slot 2 (p9-w7 done).
- base = git-archive 26339400 port/ (pre-T2, enc.c bbe7a11c...). new = git-archive 9661aafe port/
  (landed T2, enc.c 6ef649e74c350133c5b2356a0d8195ba = P8 T2 pin). Built in /tmp/p9t2 scratch only.
- src/ base-vs-new diff: ONLY lzmesh_enc.c. bench.c identical => binary delta is T2 alone.
- Builds: `make port_cli bench` exit 0 both, 0 warnings (build-base/new.log).
  (First attempt `make lib ...` exit 2: no `lib` target. Corrected, no evidence impact.)
- Corpus pins OK (mkcorpus --check); md5 mixed 2d678b3f / text 348be8c7 / zeros fcd6bcb5.

## 2. runs (interleaved --ab, pin taskpolicy-t0l0 both sides, driver from new tree)

- n=35 (5x7): 00:24:12-00:24:24Z, load1 3.21-3.51 (thr 16), exit 0, 10/10 PASS, 168 rows/run.
- n=70 (10x7, protocol one-doubling): 00:24:40-00:25:03Z, load1 2.93-3.31, exit 0, 20/20 PASS.
- n=35 appendix: 7 SEPARATED incl mixed-L0 -2.4% slower + 1 suspect (text-L0 base:run5, overlap cell).
  n=70 kept all 7 with same signs; magnitudes within 0.5pt. No dissolution => real, not wiggles.
- mixed-L0 opt-slower reproduced both n (-2.4/-2.2): stable, reported as-is. Small-table regime
  (L0 init cost dominates; memset call overhead vs short loop — mechanism unproven, one line only).

## 3. headline tables (full: cmp*.txt; both reproduce byte-identically from committed TSVs)

n=70 enc (quote):
  text-L1: base 13.61 (13.39-13.71) opt 14.18 (14.02-14.35) +4.2% SEPARATED
  text-L5: base 8.95 (8.79-8.99) opt 9.18 (9.00-9.19) +2.5% SEPARATED
  text-L9: base 4.75 (4.65-4.80) opt 5.30 (5.19-5.32) +11.6% SEPARATED
  mixed-L0: base 44.82 (44.36-44.93) opt 43.83 (42.25-44.00) -2.2% SEPARATED(opt slower)
  mixed-L1: base 16.85 (16.73-16.98) opt 18.46 (18.18-18.53) +9.5% SEPARATED
  mixed-L5: base 12.28 (12.03-12.41) opt 13.12 (12.88-13.20) +6.8% SEPARATED
  mixed-L9: base 5.22 (5.14-5.31) opt 6.61 (6.48-6.65) +26.7% SEPARATED
n=70 dec sample: text-L5 -0.4% OVERLAP, mixed-L9 +0.6% OVERLAP (all dec OVERLAP).

## 4. files (tmp/verify-p9-air/p9-t2confirm/)

- LANE-P9-T2CONFIRM.md (this), PROVENANCE.txt, ident.sh + ident.log (12/12)
- build-base.log, build-new.log, ab-n35.log, ab-n70.log, cmp-n35.txt, cmp-n70.txt
- gated-ab-n35/ + gated-ab-n70/ (GATE.log + bbase/bnew run TSVs+logs; 30 TSVs + 30 run logs)
