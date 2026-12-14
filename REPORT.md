# parity2 — B1 claim denominators, B2 ours-only tuples off-test, B5 bound-retry failure side

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/parity2/wt/r`, branch
  `lanes/parity2` off `ccf08c78d`. Scratch/TMPDIR:
  `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/parity2/tmp-api-tmp/` only.
- Method: `batch_driver dual --full` (evidence `perfharness1-src`) vs live
  Apple libcompression, corpora regenerated in-scratch from
  `FRESHHOLD-MANIFEST.tsv` / `HOLDOUT2-MANIFEST.tsv` source columns
  (truncated to manifest sizes), census2 from
  `parent-verify/finalcensus2` manifest+inputs (read-only), heldout22
  rebuilt from holdout-REPORT system paths (22 files named in the
  parsegap residual table). Tip re-measurement differs from lane-tip
  counts by one fixed cell on fresh (44->43) and heldout (15->14).

## Item 1 (B1) — denominators + claim restatement: DONE (`63b7f80c5`)

Distinct files among viol cells, per-cell and per-file rates, worst
absolute (+B) and worst relative (+%) excess, dual `--full` at tip
`ccf08c78d`, breaks 0 on every bed:

| bed | files | cells | viol cells | per-cell | distinct viol files | per-file | worst abs | worst rel |
|---|---|---|---|---|---|---|---|---|
| census2 | 141 | 564 | 0 | 0% | 0 | 0% | — | — |
| holdout2 | 312 | 1248 | 30 | 2.40% | 28 | 9.0% | +9,512 B (gemma-4-006 e09, +0.233%) | +0.284% (sqlite-app-004 e09, +236 B) |
| freshhold fresh | 315 | 1260 | 43 | 3.41% | 43 | 13.7% | +15,571 B (command-r-006 e09) | +0.478% (same cell) |
| heldout pinned-22 | 22 | 88 | 14 | 15.9% | 14 | 63.6% | +240 B (SFCompact e09) | +0.253% (eintr e09, +8 B) |

By level: holdout2 e09 27, e05 1, e00 2, e01 0; fresh e09 37, e05 5,
e00 1, e01 0; heldout e09 13, e00 1. Briefed lane-tip sets for
cross-check: holdout2 30 cells/28 distinct of 312 files (matches),
fresh 44 cells/44 distinct (freshhold residual table tags all distinct;
one cell fixed since), heldout 15 cells/15 distinct (parsegap OPEN
list, each file once; one cell fixed since). The heldout22 bed is
viol-selected (files chosen because they violated at an earlier tip),
so its per-cell/per-file rates are pinned-residual figures, not
population rates — docs say so.

Docs restated (adopting the holdout2 lane's REPORT-only draft,
updated to current-tip numbers): `port/README.md` intro claim +
Correctness gates (absolute census2 claim scoped, statistical
holdout table with both denominators + worst B/%),
`port/RELEASE-CHECKLIST.md` gates 4-5, `port/CHANGELOG.md`
[Unreleased] claim-restatement note. The absolute "never exceeds"
form now appears only scoped to census2.

## Item 2 (B2) — ours-only tuples off-test: DONE, adopted disabled-by-default (`639cb8977`)

Inventory (holdout2 Item 3): tuples (lit,tok,len,dist) `0002`,
`0100`, `2201` — 5 blocks, all e01, in fresh cells
dragnet_HTML.tar-013 e01 (0100 x2, 0002 x1), rules-shot1-048 e01
(0100 x1), ctest-019 e01 (2201 x1); absent from all 3992 Apple
streams sampled there. Re-verified at tip by footer scan: exactly
those 5 blocks (off-build scan, 1260 fresh cells).

Fix: `lzmesh_ban_ours_only_tuple()` in `port/src/lzmesh_enc.c`
downgrades one lane to RAW (dist, tok, len, dist order) until the
tuple is allowed (terminus 0000; 2201 -> 2200, which Apple emits in
the ctest stream itself). Wired at the shared Huffman selection
core (`lzmesh_huf_select_core`) and the two no-Huffman mode
finalisations (u37 build + twin leg). Compile-time flag
`LZMESH_BAN_OURS_ONLY_TUPLES`, default 1 (disabled-by-default =
tuples off); `=0` restores tip emission for A/B. Pin:
`port/tests/unit/test_tuple_ban.c` (24 checks: footer walk over
6 shapes x 4 levels, no banned tuple + exact roundtrip; note the
synthetic shapes do not themselves trigger the tuples even with
the ban off — the bed footer-scan below is the triggering
evidence, the test pins the invariant).

Measured delta, ban vs tip (dual `--full`, all beds; viols and
breaks unchanged everywhere, new viols 0):

| bed | cells | changed cells | total delta | viols tip->ban |
|---|---|---|---|---|
| census2 | 564 | 0 | 0 B | 0 -> 0 |
| fresh | 1260 | 2 | +4 B (dragnet e01 +3 B, rules-shot1 e01 +1 B; ctest e01 +0 B) | 43 -> 43 |
| holdout2 | 1248 | 0 | 0 B | 30 -> 30 |
| heldout22 | 88 | 0 | 0 B | 14 -> 14 |

Total delta +4 B (<= handful) => adopted default-on per brief gate;
census2 viols=0 holds. Footer scan (encode-only walker,
`tuple_scan`) over all four beds with ban on: **0 banned blocks in
3160 cells** (off-build: the same 5). Residual scope note: tuples
`0002`/`2201` need Huffman lanes, which only the patched core
legs emit; `0100` is in principle reachable from unpatched
specialised trivial-mode legs on shapes outside these beds — the
3160-cell scan is the evidence bound, and any future bed footer
scan showing a banned tuple from another leg takes the same
one-line downgrade there.

## Item 3 (B5) — bound-retry failure side: DONE, clean, documented (`13b46e456`)

Harness (scratch `b5.c`): for each of the 43 fresh viol cells
(regenerated in-scratch from `FRESHHOLD-MANIFEST.tsv`; ban-build
plen/alen), fork-child encodes with dst ending exactly at a
PROT_NONE guard page, dst pre-filled 0xA5 sentinel, at
cap in {Apple_len, plen-1, plen}; Apple control at cap=Apple_len
in parent. 129 cases, **0 signals** (nothing written at/past cap):

| cap | ours | detail |
|---|---|---|
| Apple_len | 42 ret 0, 1 success | Apple succeeds 43/43 at this cap (control); ours fails cleanly 42/43 (plen > alen there), jsoup-custom-016 e05 succeeds smaller (ret 551,982 < alen 552,515, decodes exact) |
| plen-1 | 42 ret 0, 1 success | same jsoup cell (ret 551,982); all other cells fail cleanly |
| plen (control) | 43 ret == plen | all decode exact |

Residue: on all 84 ret-0 cases dst is byte-identical to the
sentinel fill (no partial writes within cap on these cells); on
the jsoup successes sentinel in [ret, cap) is intact (533/547 B).
The header's general "do not read dst after a 0 return" rule
(below-8MiB paths may leave partial writes) still stands and is
not narrowed by this measurement.

Timing (64 MiB census cells, median-of-5, bound cap vs plen-1):
per1m e09 76.6 ms -> 209.2 ms (**2.73x**), per64k e09 37.1 -> 122.9 ms
(**3.31x**), per1m e05 76.3 -> 368.3 ms (**4.83x**). Fail-path leg
accounting: direct leg(s) + bounded tmp retry (+ keep-best
candidate in band) = up to 4 whole encodes; e09 ratios sit inside
that, e05 per1m exceeds a strict 4-leg ratio by ~0.8x — recorded
as an open residual, no retry-policy change shipped (restructuring
the retry risks the exact-capacity and size gates it exists for).
No unbounded loop: all fail-cap encodes terminate in one bounded
pass set.

Docs: "fails where Apple succeeds at cap=Apple_len" stated in
`port/include/lzmesh.h` encode contract and `port/docs/API.md`
Capacity section, with the 42/43 + guard/residue + timing numbers.
Pin: `port/tests/unit/test_capfail_guard.c` (12 checks: plen-1
guard-page encodes, no past-cap write, success decodes, sentinel
past ret intact).

## Gates (final tree `13b46e456` + this REPORT)

- census2: 564 cells, viols **0**, breaks 0 (ban build, dual --full).
- Beds not worse: fresh 43=43, holdout2 30=30, heldout 14=14 viols;
  new viols 0; breaks 0 everywhere.
- `make test` (BUILDDIR scratch): **ROOT-TEST-GREEN** rc=0,
  incl. new `test_tuple_ban` (24/24) and `test_capfail_guard` (12/12).
- ASan+UBSan spot (`detect_leaks=0`): capfail test 12/12 clean;
  tuple scan on tuple cells (12) + heldout22 (88) clean, 0 banned.

## Commits

- `63b7f80c5` B1 docs restatement (README/RELEASE-CHECKLIST/CHANGELOG).
- `639cb8977` B2 tuple suppression default-on + test pin.
- `13b46e456` B5 failure-side docs (header/API) + guard test.
- This REPORT.md.

Reproduction (scratch `.../parity2/tmp-api-tmp/work/`):
`assemble.py` (corpora+manifests), `batch_tip`/`batch_ban`
(evidence batch_driver + tip/ban enc), `results-*-{tip,ban}.tsv`,
`tuple_scan{,_ban,_off}`, `footers.py`, `b5.c` (guard matrix +
time64), `b5-results.txt`, `b5-cells.tsv`.

PARITY2DONE b1=both-denominators-docs-committed b2=tuples-off-default delta=+4B census2=0 b5=guard129-faults0-fails-at-applelen-documented maketest=GREEN asan=clean
