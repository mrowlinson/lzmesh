# LANE-P9-W7 — W7 ON/OFF remeasure, Air slot 1 (gated)

STYLE: caveman. base 9661aafe. branch lanes/p9-w7. timing-only: port/ == base.

## 0. verdict

- Pinned corpus (24 cells): NOISE (n=70, bands overlap). No uplift claim.
  Headline enc: text-L5 +0.2% OVERLAP, mixed-L5 -0.7% OVERLAP (n=70).
  Confirms P7 tight-run reading (~0, below box resolution).
- ownedheavy enc: SEPARATED opt faster L1 +506.5% / L5 +562.7% / L9 +562.9%
  (n=70; n=35 appendix agrees +506/+564/+564%). Mechanism claim ALLOWED.
- All dec cells 0.0% OVERLAP (W7 encode-only, as constructed).
- Ship reading: exact-micro (P3-N2 precedent) — byte-identical 16/16 +
  hook + pins, ~0 corpus, 6.6x owned-heavy. Parent decides ship vs bed-only.
- 0 gate refusals both runs. W7 code stays HELD (scratch-build only).

## 1. setup (Air: MacBookAir.lan, M1, ncpu=8, clang 16.0.0)

- Air checkout $HOME/Projects/LZMESH-cleanroom @ 9661aafe, clean.
- W7 = lanes/p7-w7 enc.c diff (7f6dc2d2 vs 4d107cc0) applied onto 9661aafe
  in /tmp scratch (applies clean; T2 regions disjoint). Patch md5
  714855fdd8a3bf8f400194d29c797e12 (w7_enc.patch, committed here).
- Builds: base enc.c md5 6ef649e74c350133c5b2356a0d8195ba (= P8 T2 pin);
  W7 enc.c e610679e2c1ce1b74c2fc60f5afc1ce0. Both `make lib port_cli bench`
  exit 0, 0 warnings (build-base/w7.log).
- Corpus pins OK on Air (mkcorpus --check); ownedheavy.bin md5
  e7ffc8483b310817d71dee1ba7a99c65, gen: b'A'*262143+b'B' (P8 recipe).
- ON==OFF==base ident: 4 files x L0/1/5/9 e05 enc, 16/16 cmp-identical.

## 2. runs (interleaved --ab, pin taskpolicy-t0l0 both sides)

- n=35 (5x7): 00:16:44-00:16:57Z, load1 2.83-2.86 (thr 16), exit 0,
  10/10 gate PASS, 224 rows/run (4 files x 4 lv x enc/dec x 7).
- n=70 (10x7, protocol one-doubling): 00:18Z, load1 7.43-9.09 (box busier
  mid-run, still < gate), exit 0, 20/20 PASS.
- n=35 pinned: 2 SEPARATED (mixed-L0 enc +2.5% faster, mixed-L5 enc -0.9%
  slower), 22 OVERLAP. Both dissolved to OVERLAP at n=70 => sub-resolution
  wiggles, textbook noise confirmation. Quote n=70 per protocol.
- Suspect flags noted, nothing excluded: n35 mixed-L9 enc suspect-base:run2
  (overlap), n70 mixed-L0 enc suspect-opt:run9 (overlap). No re-run-until-green.
- cmp.py prints only the 3 pinned corpora (hardcoded list); ownedheavy
  verdicts via owncmp.py which imports cmp.py's separated/band/q/suspect_run
  unchanged (same rule, same math). All 4 verdict files reproduce
  byte-identically from committed TSVs on the local box.

## 3. headline tables (full: cmp*.txt)

n=70 pinned (base/mixed enc + text-L5):
  text-L5 enc: base 9.18 (8.72-9.22) opt 9.20 (9.11-9.21) +0.2% OVERLAP
  mixed-L5 enc: base 13.02 (12.71-13.08) opt 12.93 (12.83-12.99) -0.7% OVERLAP
  mixed-L0 enc: base 43.91 (43.12-44.00) opt 45.00 (43.58-45.14) +2.5% OVERLAP
n=70 ownedheavy enc:
  L1: base 16.87 (16.28-16.90) opt 102.33 (101.95-102.88) +506.5% SEPARATED
  L5: base 17.17 (16.52-17.19) opt 113.79 (113.48-114.37) +562.7% SEPARATED
  L9: base 17.18 (17.14-17.19) opt 113.87 (113.58-114.58) +562.9% SEPARATED

## 4. files (tmp/verify-p9-air/p9-w7/)

- LANE-P9-W7.md (this), w7_enc.patch, PROVENANCE.txt, owncmp.py
- build-base.log, build-w7.log
- cmp.txt (n35 pinned) + cmp-ownedheavy-n35.txt (appendix)
- cmp-n70.txt + cmp-ownedheavy-n70.txt (quoted verdicts)
- gated-ab/{GATE.log,bbase,bnew/run1-5.tsv+log} (n35)
- gated-ab-n70/{GATE.log,bbase,bnew/run1-10.tsv+log} (n70)

## 5. APPLIED-HINTS

- none (own gated runs + source reads only).
