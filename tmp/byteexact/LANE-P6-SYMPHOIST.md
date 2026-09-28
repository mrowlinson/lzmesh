# LANE-P6-SYMPHOIST — W6 decode_sym bounds hoist

STYLE: caveman. base 2eec7385. branch lanes/p6-symphoist.
worktree tmp/wt-p6-symphoist. scratch tmp/p6-symphoist/.
Owns ONLY decode_sym/substream path (port/src/lzmesh_dec.c).

## 0. verdict

- SHIP. gates 7/7: FULL 0 NEW (12784) + hold 0 NEW (3008) +
  fresh EXACT-5 (rows+vectors identical) + unit green BOTH modes
  (exit 0, 0 warnings) + bench n=35 uplift + TSVs/cmp committed +
  this file.
- HEADLINE (dec median vs 2eec7385 baseline binary, n=35):
  L0 text +28.9% (339.7->437.8, bands 280-349 vs 357-457 separated),
  L0 mixed +29.7% (336.9->437.1, 256-351 vs 397-449 separated).
  L1/L5/L9 dec +1..+12 all positive; enc +-3 noise (enc.o identical).
- BONUS: scalar binary ALSO battery-clean (full/hold/fresh
  0/0/EXACT-5) — both modes byte-identical to oracle.
- lanes/lane-4 untouched (all work on lanes/p6-symphoist).

## 1. change (1 file, +100/-50)

- port/src/lzmesh_dec.c only. enc.c untouched (enc.o __text
  bit-identical 49097 words vs basebuild).
- Deleted lz_u6h_peek (sole caller was decode_sym) + lz_u6h_decode_sym.
- New lz_u6h_decode_sym_fast(p, cap_bits, cap_bytes, *bpos, tab,
  maxlen, *sym): cached-cap form. Snapshot per-lane p/cap once per
  substream (p/bs_end invariant; only bitpos advances); fast branch
  skips 3 per-byte guards when byte_off+2 < cap_bytes; slow branch
  is old peek verbatim.
- New lz_u6h_sync_bitpos: cached bitpos written back on success +
  every post-snapshot FAIL exit (lanes always reflect consumed bits).
- Killed per symbol: 2 lane_cap calls (call + 3 compares + sub +
  mul each) + 4 NULL/range re-checks + 2 cond branches. Left: 1
  fast-path check + table + len/p/cap checks (same order/operands).

## 2. equivalence proof (code inspection)

- cap_bits == lane_cap bit-for-bit: same NULL/e<p guards, same
  (e-p)*8 arithmetic. Snapshot AFTER header read_bits (l[0].bitpos).
- peek==0 iff old: p==NULL (old peek NULL leg) or pos>=cap (old
  empty leg; maxlen 5/10 never 0). Old entry checks (tab/sym NULL,
  maxlen range, lane NULL) vacuous at both sites (stack tables,
  &v, 5/10, &lanes->l[li]) — same verdicts on all reachable inputs.
- len/p/cap FAILs same order, same operands. Only collapse:
  bad-bs_end+p!=NULL fails at p instead of cap — FAIL either way.
- No overread: fast branch implies bytes [off,off+2] in-bounds;
  no u32 load (byte loads only, compiler fuses).
- Differential base-vs-opt: 37951 cells (full + truncation sweep
  every 16th byte + tail, 4 files x 4 levels) 0 diffs — run
  scalar-opt vs default-base, so cross-mode + cross-version.
- ASan+UBSan: 37968 cells (full + truncation sweep) clean.

## 3. distributions (measured BEFORE, P3 lesson)

- Probe (pinned corpus + alpha-64k x4 levels, scratch probe_out.txt):
  lane_cap/desym EXACTLY 2.00 on L0 (2.15-2.45 on L1/L5/L9 incl
  unowned read_bits header + suffix_bits); peek fast-eligible 100%
  on valid (slow=0, empty=0, len/p/bound fails 0).
- Volumes: text-L0 262480 syms/decode (99.9% main), mixed-L0
  132096, alpha-64k 50-66k. zeros 0 substreams (unaffected).
- Post-probe (probe2_out.txt): lanecap/sym 2.00->0.00 L0
  (residue = 12 read_bits header caps/substream), ->0.15-0.45
  L1/L5/L9 (residue = unowned suffix_bits). Symbol counts
  identical pre/post (same decode paths taken).

## 4. battery (first-hand, default binary, bases never re-run)

| tier | cells | rows | NEW vs verify-p5 | verdict |
|---|---|---|---|---|
| full | 12784 | 0 | 0 (cmp-identical) | PASS |
| hold | 3008 | 0 | 0 (cmp-identical) | PASS |
| fresh | 3008 | 5 | 0 (rows+vectors diff-r identical) | FAIL=base FAIL |
| full-scalar | 12784 | 0 | 0 (bonus, scalar binary) | PASS |
| hold-scalar | 3008 | 0 | 0 (bonus) | PASS |
| fresh-scalar | 3008 | 5 | 0 rows identical (bonus) | FAIL=base FAIL |

- Bases: tmp/verify-p5/merged-{full,hold,fresh} (main checkout,
  read-only; never re-run).
- Fresh 5 = known ENC_DIFF (s21-alphabet e05/e09, s22-e01,
  s24-e09 x2) — untouched enc path, identical rows+bytes.

## 5. unit + build

- make clean && make unit: default exit 0 + LZMESH_SCALAR=1 exit 0,
  0 warnings both, 43 suites fail=0 (only pre-existing xfails).
- Logs: tmp/p6-symphoist/{unit-default.log,unit-scalar.log}.

## 6. bench (n=35 = 5 runs x -n 7, interleaved, pinned corpus)

- Opt vs 2eec7385 baseline (bench_cmp.txt, TSVs bench/):
  dec L0 text +28.9 / mixed +29.7 (separated bands, loadavg 56);
  dec L1 +0.9/+9.2, L5 +1.5/+5.5, L9 +7.6/+12.0;
  enc L0-L9 +-3 noise overlapping (enc.o identical); zeros ties.
- Per-run: L0-dec opt wins all 5 runs (+21..+36%); enc gap in a
  contaminated run traced to STALE SCALAR objects (make does not
  track flag changes; WT bench linked scalar .o after the scalar
  unit run). Rebuilt clean-default: enc.o identical, gap gone.
  Contaminated TSVs discarded (not committed); scalar-binary
  battery kept as bonus evidence (scalar-battery/).
- Baseline: git-archive 2eec7385 port/ + pinned corpus
  (md5 mixed 2d678b3f text 348be8c7 zeros fcd6bcb5 = P4 pins).

## 7. evidence on branch (force-added, tmp/ ignored)

- tmp/p6-symphoist/bench/{bbase,bnew}/run{1..5}.tsv (10 files)
- tmp/p6-symphoist/{bench_cmp.txt,cmp.py,run_bench.sh}
- tmp/p6-symphoist/{full,hold,fresh}/{summary.json,findings.jsonl}
- tmp/p6-symphoist/scalar-battery/{full,hold,fresh}-scalar/
  {summary.json,findings.jsonl} (bonus)
- tmp/p6-symphoist/{unit-default.log,unit-scalar.log,
  probe_out.txt,probe2_out.txt}
- this file: tmp/byteexact/LANE-P6-SYMPHOIST.md
- NOT committed: basebuild/ (repro), fresh vectors/ (diff-r
  IDENTICAL to verify-p5 base), bench *.log, probe binaries/srcs,
  ASan/diff scripts+outs (kept in worktree scratch for re-verify).
