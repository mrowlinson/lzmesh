# PARSEGAP — 23 held-out whole-stream parse micro-gaps: 23 -> 15 (8 fixed, 15 evidenced NO-GO)

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/parsegap/wt/r`, branch
  `lanes/parsegap` off `56753fef4`. Scratch: `.../parsegap/tmp-api-tmp/work/`
  (bed `corpus23/`, `manifest23.tsv`, streams/tokens, drivers).
- Harness: evidence `batch_driver` (`perfharness1-src/batch_driver.c`) built
  from WT sources, `dual --full` vs live Apple libcompression.
- Token tooling: scratch `tokdump` = forced-generic copy of `lzmesh_dec.c`
  (fast/eq replay legs disabled; decode output verified byte-identical per
  stream) dumping `BLK/TOK blk,ti,pos,lit,len,dist,sel`. Block framing by
  Python parser over container (RAW ds / COMP ds,bo,fo + footer
  modes,cnt[tok,len,lit,dist]).

## Result (numbers first)

- Bed rebuilt from heldout-REPORT system paths (22 files, 23 pinned cells):
  pre-fix plen/alen reproduce the heldout table **exactly** on all 23 cells,
  breaks 0. Post-fix: **viols 23 -> 15, new viols 0** (8 cells fixed below).
- Gates on final tree (`cd1f52b85`): census2 **564 cells viols 0**
  (plen diffs vs tip: 2 cells, both shrink, all <= Apple); `make test`
  **ROOT-TEST-GREEN**; ASan+UBSan bed-23 clean, plen identical.
- Perf: interleaved ABBA census2 `port_enc` (6 rounds/side): tip median
  8.081s vs final 8.188s = **+1.3%** (gate <=2%). Periodic ABBA at parity
  (span gate excludes >=2MiB tiles by construction; 1MiB+64MiB pair
  medians 52.2ms vs 52.3ms).

## Per-cell divergence table (token-diff first divergence, pre-fix streams)

Class key: SCHED block-cut/split (tokens identical to a block boundary,
cut position differs); SPAN span-insert cap; LAZY port defers 1 lit (or
steps 1 into match) and takes longer, Apple takes immediately; EXTRA port
takes longer/farther match Apple skips or takes shorter/nearer; TIE same
lit/len, dist differs; LEN2 len-2 REP take timing.

| cell | lvl | delta | first divergence (port vs Apple) | class | disposition |
|---|---|---|---|---|---|
| archive-WhichPoints--Archive.zip | e05 | +1645 | identical to idx653; blk0 cut 37800 vs 40512 | SCHED | FIXED kbzip |
| archive-Archive1.zip | e05 | +273 | pos322927 lit39315 vs 39319 len2 REP0 (take 4B early) | LEN2 | FIXED kbzip |
| font-SFCompact.ttf | e09 | +240 | pos11686 lit2 len3 d4 REP vs lit1 len4 d1 run | LAZY | OPEN C-LAZY |
| image-_default_preroll...png | e09 | +140 | pos155746 len5 d70 vs len7 d7600 (brute best len7) | EXTRA(missed) | OPEN C-OCC |
| macho-curl | e01 | +127 | pos254580 len67 d2308 vs len35 d101 (both brute-valid) | SPAN | FIXED span |
| font-Monaco.ttf | e09 | +57 | pos22377 lit1 len5 d20134 vs lit3 len2 REP (sole len5 skipped by Apple) | EXTRA | OPEN C-EXTRA |
| font-SFNSItalic.ttf | e09 | +39 | pos1647 lit1 len9 d258 vs len5 d227 | LAZY | OPEN C-LAZY |
| font-SFCompactItalic.ttf | e09 | +31 | pos64951 len7 d4096 vs len5 d156 | EXTRA | OPEN C-EXTRA |
| archive-WhichPoints--Archive.zip | e00 | +22 | blk4 ds19775 vs 29425 (tok-identical prefix) | SCHED-e00 | OPEN NO-GO |
| archive-part3_compress.zip | e05 | +22 | identical to idx35; blk0 cut 13721 vs 16604 | SCHED | FIXED small-kb |
| doc-test_file_eintr.py | e09 | +8 | pos1021 len4 d2 vs len3 d24 | EXTRA | OPEN C-EXTRA |
| font-Apple Braille Pinpoint 8 Dot.ttf | e09 | +6 | pos29842 lit1 len8 vs len5 (brute len28 missed by both) | LAZY | FIXED small-kb |
| font-NewYork.ttf | e09 | +4 | pos6649 lit1 len5 d300 vs len4 d6078 | LAZY | OPEN C-LAZY |
| font-SFNSMonoItalic.ttf | e09 | +4 | pos34194 lit5 len12 vs lit4 len13, same dist6745 | LAZY | OPEN C-LAZY |
| macho-networkQuality | e09 | +3 | pos44175 lit1 len5 d7441 vs lit2 len4 d50 | EXTRA | OPEN C-EXTRA |
| macho-pax | e09 | +2 | pos17860 lit1 len7 d120 vs len3 d15 | LAZY | OPEN C-LAZY |
| macho-trimforce | e01 | +2 | pos72477 len67 d2308 vs len35 d101 (curl pattern, span-invariant) | EXTRA | FIXED small-kb |
| doc-audiotests.py | e09 | +2 | pos583 len3 d3 vs d354 (sole candidates) | TIE | OPEN C-TIE |
| archive-part1_core.zip | e05 | +2 | pos16853 lit3534 len20 vs lit3533 len21, same d20379 | LAZY | FIXED small-kb |
| font-Apple Braille Pinpoint 6 Dot.ttf | e09 | +2 | pos104670 lit1 len8 vs len5 | LAZY | FIXED small-kb |
| font-SFNSMono.ttf | e09 | +2 | pos45592 lit1 len5 d10948 vs len3 d615 | EXTRA | OPEN C-EXTRA |
| macho-ul | e09 | +1 | pos22420 lit1 len7 d12 vs len3 d7 | LAZY | OPEN C-LAZY |
| doc-test_pkgutil.py | e09 | +1 | pos161 len6 d7 vs d18 | TIE | OPEN C-TIE |

Modes match at every first-divergence block; schedules (ds) diverge only
from the first token/cut divergence onward. Level matrix (port sizes at
e00/e01/e05/e09 vs Apple same-level): keep-best across levels fixes 9/23
cells by size alone (WhichPoints e05/e00, Archive1, curl, part3, part1,
trimforce, Braille8, Braille6); the 14 remaining e09 cells are min-at-e09
(already port's smallest level) — no cross-level candidate passes.

## Fixes shipped (port/src/lzmesh_enc.c only, 4 commits)

1. `62de0d8fe` **Route-gated loose span (curl-e01).** In
   `lzmesh_encode_whole`: TLS `lzmesh_span_loose=1` for the stock leg only
   when bare==1, !in_chunked, n<2MiB, !lzmesh_mt_periodic. Loose variant
   changed only curl on the bed (226894->226546<=226767); census2 plen
   diffs 0. Periodic protection: >=2MiB excludes the cls=2 64MiB tile
   routes (which call the memo leg directly, never this TLS — capgate
   precedent); ABBA pair (per64k-1MiB gated-on + per64k-64MiB gated-off)
   medians at parity. Ungated loose = 2.4-3.4x periodic (E09CAPGATE).
2. `c8f0b86c1` + `cd1f52b85` **Small-input keep-best [20KiB,256KiB).**
   Bare 1/5/9, non-periodic: other COMP levels' stock whole encodes,
   strictly-smaller wins (E05SCHED/POOLFRAGXL pattern). Fixes part3
   (e09 cand 20341), part1 (20064), Braille8/6 (e01 cand 14406/14386),
   trimforce (e09 cand 8944). All shape detectors read 0 on these files
   (probe_det), so the size band is the gate. Floor fitted by perf:
   4KiB floor cost +194% on the <256KiB census subset (+14% total ABBA,
   FAIL); 20KiB floor (bed evidence starts 21527B; census gen rows top
   at 16385B) brings census total to +1.3% with bed fixes retained.
   Scratch query bumped to max-of-levels bounds in-band (strict-mode
   identity: ramapi t_strict_undersized failed without it, green with).
3. `13a14a324` **e05 near-raw keep-best [256KiB,2MiB), plen>85%n.**
   e09 candidate only. Fixes WhichPoints e05 (1239809<=1240992) and
   Archive1 e05 (847880<=847953). Blanket <2MiB keep-best measured
   +2.9% census ABBA (FAIL); ratio gate ABBA at parity (v5 vs kbzip
   medians 9.555s vs 9.544s), census plen diffs 0 vs prior config
   (fires only on random-class cells whose candidate never wins).

## Gates (final tree)

- Heldout bed (pinned 23, `--full`): **viols 23 -> 15**, breaks 0, changed
  cells exactly the 8 fixed (listed above), 0 new viols.
- Census2 (adapted run_census2.py, ROOT->scratch, inputs reused):
  **564 cells, viols 0, dual/full clean**; plen diffs vs tip 56753fef4:
  **2 cells** — vec-aae01big-s18n65536 e05 37933->33090, e09 37876->33090
  (both <= Apple by >=4963B); grew 0.
- `make test`: **ROOT-TEST-GREEN** (BUILDDIR in scratch; includes
  ramapi strict-identity + shape pins).
- ASan+UBSan (`batch_driver` bed-23 `--full`): rc=0, 0 sanitizer reports,
  plen identical to O2 build.
- Perf: ABBA above (+1.3% <= 2% gate). Bench corpus unaffected in size
  (keep-best only shrinks); no bench rerun (gate is census legs per brief).

## Residual open cells (15) — NO-GO evidence per cluster

- **C-LAZY (6): SFCompact, SFNSItalic, NewYork, SFNSMonoItalic, pax, ul.**
  Port's +1 peek finds a longer match and defers; Apple takes cur. Sb-duel
  margin variants (t4_sb_win -4 -> -12/-16, both twins via single helper):
  **0 cells fixed, every e09 cell worse** (SFNSItalic +39 -> +1458/+1951).
  The duel constant is measured-exact on prior s-beds (T4: 397/397
  agree-chals, 1254/1254 agree-directs); divergence is challenger
  *presence* (peek-slot occupant after the pre-store), not the duel.
  No gated-safe constant fix exists. NO-GO.
- **C-EXTRA (5): Monaco, SFCompactItalic, eintr, networkQuality, SFNSMono**
  (+ preroll C-OCC below). Port's slot-best picks the longest candidate
  across h-slots; Apple picks a shorter/nearer one (or skips a far len5).
  Direct-leg h1 diff-key guard extension (alphaE09 span piece applied to
  `lzmesh_i5_direct` fast+tail h1 stores): **0 fixed, 9 cells worsened**
  (SFCompact +240 -> +1170). Occupant-selection rule correction needs
  per-site store-log traces + FULL-bed validation (alpha-lane method);
  no variant probed here is gated-safe. NO-GO.
- **C-TIE (2): audiotests, pkgutil.** Same lit/len, dist differs — pure
  store-history occupant divergence (h3 slot). P23-MIRROR dropped the
  direct3/flood gates (comment in source); recovering them from git
  history (ee4c38fff) with FULL-bed proof is a separate lane. NO-GO here.
- **C-OCC (1): preroll.** Port misses the brute-best len7@d7600 (takes
  len5@d70): candidate evicted/not retained in port's finder. Same
  store-history family as C-TIE. NO-GO here.
- **C-SCHED-e00 (1): WhichPoints e00 +22.** u36m block-split divergence
  (blk4 19775 vs 29425). e00 keep-best *would* fix size-wise (1239809)
  but is measured NO-GO: breaks `make test` pin (comp-roundtrip Le00
  n=264 outlen 23 vs want 27) and rewrites 45 census e00 cells' bytes
  (selector semantics; POOLFRAGXL bare0-exclusion precedent). Parse-rule
  fix in the u36m cut eval not evidenced (single cell, +22B). NO-GO.

Root-cause honesty: the 15 residuals are the alphaE09-report residual
family — sites where port's flood/direct-leg stores retain different
occupants than Apple's, flipping a handful of lazy/candidate decisions
per file (+1..+240B). They are not routing, span-cap (22/23 rejected in
heldout lane; curl confirmed+fixed here), MT, or table-selection defects:
modes match, prefix tokens match to the first divergence, and cross-level
keep-best has no passing candidate (min-at-level). Closing them needs
gate-recovery for the dropped P23-MIRROR store gates validated on a
FULL bed — scoped as follow-up, not guess-shipped here.

## Files changed

- `port/src/lzmesh_enc.c` only:
  `62de0d8fe` span gate, `c8f0b86c1` small keep-best + query bump,
  `13a14a324` e05 near-raw keep-best, `cd1f52b85` 20KiB floor.
- No decoder/API/test/pin changes. Scratch harness/results under
  `.../parsegap/tmp-api-tmp/work/` (`corpus23/`, `tokdump*`, `firstdiff.py`,
  `parse_blocks.py`, `results`: repro23/v6_23/v7_23, census_*, ABBA logs).

PARSEGAPDONE viols=23->15 fixes=span+smallkb+kbzip gates=census2-0/maketest/ASan/perf+1.3%
