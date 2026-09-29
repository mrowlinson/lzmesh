# LANE-P9-MERGE — union p9-w7 + p9-t2confirm + p9-memo (evidence + docs, port/ untouched)

STYLE: caveman. base 9661aafe. branch lanes/p9-merge.
union: lanes/p9-w7 @ 4d842976 + lanes/p9-t2confirm @ b38737ba +
lanes/p9-memo @ da0a2011 (octopus b565d4a5, disjoint dirs, verbatim).
timing-only + docs: port/ == base (wave-fail gate, sec 4).

## 0. wave verdict

- P9 MEASURED WAVE. T2 CONFIRMED encode speedup (ship-positive timing;
  parent ships). W7: pinned corpus NOISE at n=70, ownedheavy enc L1/L5/L9
  SEPARATED +506/+563/+563% (mechanism claim ALLOWED, code stays HELD;
  parent decides ship vs bed-only). Memo: mailbox 6/6 drained + 3 HINT-P9.
- Quote n=70 (protocol one-doubling). n=35 agrees: T2 same 7 SEP
  cell-for-cell; W7 n35's 2 marginal SEP dissolved at n=70 (noise proof).
- NO local bench runs (brief). Merge verifies scp'd TSVs only: row counts
  exact (60/60), 6/6 cmp repros byte-identical, gates 60/60 PASS, 0 refusals.

## 1. per-cell verdicts, n=70 (merge-read from committed cmp*.txt)

T2 landed-vs-preT2 enc (text/mixed; L0/L1/L5/L9):

| cell | uplift | verdict |
|---|---|---|
| text-L0 | +0.7% | OVERLAP (NOISE) |
| text-L1 | +4.2% | SEPARATED faster |
| text-L5 | +2.5% | SEPARATED faster |
| text-L9 | +11.6% | SEPARATED faster |
| mixed-L0 | -2.2% | SEPARATED SLOWER (stable both n, as-is) |
| mixed-L1 | +9.5% | SEPARATED faster |
| mixed-L5 | +6.8% | SEPARATED faster |
| mixed-L9 | +26.7% | SEPARATED faster |

T2 dec + zeros (all OVERLAP): text-dec -0.2/-0.5/-0.4/-0.4%;
mixed-dec -1.4/-0.7/+0.4/+0.6%; zeros enc/dec all +0.0% (timer floor).
T2 totals: 7 SEPARATED / 17 OVERLAP at n35 AND n70. e01 named cell:
SEP faster both corpora both n (text +3.8/+4.2, mixed +9.4/+9.5).
Byte-ident 12/12 => pure timing change. 0 suspect flags n70.

W7 ON/OFF pinned enc (all 8 OVERLAP = NOISE):

| cell | uplift | verdict |
|---|---|---|
| text-L0/L1/L5/L9 | -0.8/-0.6/+0.2/+0.5% | OVERLAP |
| mixed-L0 | +2.5% | OVERLAP suspect-opt:run9 |
| mixed-L1/L5/L9 | +0.2/-0.7/+0.2% | OVERLAP |

W7 pinned dec + zeros (all OVERLAP): text-dec -0.7/+1.3/+0.7/+0.5%;
mixed-dec -0.3/+0.8/+0.8/+1.7%; zeros all +0.0%. Totals: 0 SEP / 24 OVERLAP.
n35 appendix had 2 SEP (mixed-L0 +2.5% faster, mixed-L5 -0.9% slower);
both OVERLAP at n70 => sub-resolution wiggles. ON==OFF==base 16/16 ident.

W7 ownedheavy (owncmp.py, same cmp.py rule/math):

| cell | uplift | verdict |
|---|---|---|
| enc-L0 | +0.1% | OVERLAP |
| enc-L1 | +506.5% | SEPARATED faster |
| enc-L5 | +562.7% | SEPARATED faster |
| enc-L9 | +562.9% | SEPARATED faster |
| dec-L0/L1/L5/L9 | +0.0% x4 | OVERLAP (encode-only, as constructed) |

n35 appendix agrees (+506.3/+564.3/+563.9%). 6.6x owned-heavy exact-micro.

## 2. memo (lanes/p9-memo, docs-only, taken as filed)

- Mailbox 6/6 OPEN answered, all superseded-by-landed-battery:
  aa-merge-1 NO-INTERACTION; aa-merge-2 CONFIRM-zero; z-merge10-2 HEALED
  (TC0 x J4LIT1); z-merge10-3 3 lane-SAME + 1 EVO flag (later healed);
  z-duel-5 J4LIT1+IMM0 LANDED; z-liftmap-2 CONSUMED.
- 3 HINT-P9: MF-L9 (row-grouped writers, chain-cap, census first),
  SYMDEC (PIVOT: T1 = bit-reader, Moffat do-not-bed), TABINIT
  (touched-list/epoch/sparse-set gated; calloc DEAD).

## 3. lanes (first-hand file check)

- lanes/p9-w7 @ 4d842976: tmp/verify-p9-air/p9-w7/ (72 files: LANE +
  PROVENANCE + patch + owncmp.py + 4 cmp + 30 TSV + 30 logs + GATE x2 +
  builds). W7 code scratch-only (/tmp airside), HELD, not in port/.
- lanes/p9-t2confirm @ b38737ba: tmp/verify-p9-air/p9-t2confirm/ (72 files:
  LANE + PROVENANCE + ident.sh/log + 2 cmp + 30 TSV + 30 logs + GATE x2 +
  builds + ab logs). src delta airside = lzmesh_enc.c only.
- lanes/p9-memo @ da0a2011: 10 files (LANE-P9-MEMO + 3 HINT-P9 + 6 ANSWERs).
- Union = 154 files, 14149 insertions, all under tmp/. No lane-lane
  path overlap (disjoint dirs). Unrelated workdir dirt (MAILBOX, encbatt,
  u34, .DS_Store) left uncommitted, NOT in merge.

## 4. merge verification (first-hand, local, no bench)

- port/ assert: `git diff 9661aafe..HEAD --stat -- port/` EMPTY (each lane
  also empty vs base). Wave-fail gate PASSES. md5 pins carried from lanes:
  T2 enc.c 6ef649e7 (= P8 pin), pre-T2 bbe7a11c, W7 enc.c e610679e.
- Row counts: 60/60 TSVs exact. T2 168/run (5x168=840, 10x168=1680 per
  side); W7 224/run (5x224=1120, 10x224=2240 per side).
- cmp repro (`python3 port/bench/cmp.py bbase bnew`, base-tree cmp.py):
  t2-n35, t2-n70, w7-n35, w7-n70 all byte-identical (`cmp -s` clean).
- owncmp repro (verbatim owncmp.py, symlink port-base->port in scratch):
  ownedheavy n35 + n70 byte-identical. 6/6 total.
- Gates: 10/10 PASS n35 + 20/20 PASS n70, both lanes (60/60). 0 refusals.
  Headers: pin taskpolicy-t0l0 both sides, ncpu 8, load1 < 16 all runs
  (T2 2.93-3.51; W7 n35 2.83-2.86, n70 7.43-9.09). Bins distinct per side
  (/tmp/p9t2/base vs new; /tmp/p9-w7-air/port-base vs port-w7).
- Scratch tmp/p9-merge/ removed after verify (repro outputs unneeded;
  committed cmp*.txt are the record).

## 5. evidence on branch (force-added, tmp/ ignored)

- tmp/verify-p9-air/p9-w7/ + tmp/verify-p9-air/p9-t2confirm/ (sec 3).
- tmp/byteexact/LANE-P9-MEMO.md + tmp/hints/HINT-P9-*.md +
  tmp/hints/answers/ANSWER-{aa-merge-1,aa-merge-2,z-merge10-2,z-merge10-3,z-duel-5,z-liftmap-2}.md
- this file: tmp/byteexact/LANE-P9-MERGE.md

## 6. APPLIED-HINTS

- none (merge verifies + reports; no new runs, no code).
