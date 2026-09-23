# GAPF3 — finder-micromodel census+trace battery (P2 GAP-13-F3)

Style: terse fragments. Wall: names-only from GAPTABLE.md (CR bodies forbidden,
never opened). All numbers below = own black-box measurement vs Apple host codec
+ lldb on Apple TEXT (pc/regs/own-scratch only, no __const dumps, no disasm kept).

Host: macOS 27.0 26A428. Oracle: dlopen("/usr/lib/libcompression.dylib")
(cache-resolved; no on-disk file, shasum N/A — recorded in W0 log).
Selectors: 0xE00/0xE01/0xE05/0xE09 (+0xE08/0xE03/0xE04 anomaly probes).
Method: paired differential (TAKE vs KILLED control), Δenc = gain iff found+took.
Every cell: enc_len + block walk (own parser) + decode + MOK (memcmp).

## Wave map (110 cells, gap-table order)

- WA finder-census-core (22): head-miss x seeds(8) / lottery large-N(4) /
  short-query<=16(6) / N>64(2) / dist-values(2)
- WB skip-cap-guard (14): Q1-skip traps(6) / cap-model+band fits(6) / guard-3 site(2,lldb)
- WC rare-trig-idx (18): T4-rare(4) / B-trigger(4) / index-deriv(3) / D-A sites(3) /
  L8 retest(2) / d64-gap1(2)
- WD select-grids (20): selection(4) / FRSF+FRSF4(5) / DSYML 55/63/71(5) /
  BNDPO L3/L4(2) / H1@L8(2) / L3 needle(2)
- WE parse-evict-tie (16): E01 parse-body(3,1 lldb) / L5-take/decoy(4) /
  mod-pattern(3) / eviction fit(2) / HUFFMAN-mode matrix(2) / tie-full(2)
- WF scan-lazy-grids (20): L9-scan-T4(3) / lazy-internals(2,lldb) / U4-otherP(2,lldb) /
  D00(2) / octet backfill(2) / Q1a/Q1b/Q2/COLD grids(6) / take-trigger+multi(3)

Per wave: WAVE_X_PRED.md committed BEFORE run; WAVE_X_LOG.md flushed after.
Per item: CLOSED/OPEN + evidence line. Final: GAPF3.md.

## Operational glossary (names-only → own definitions)

head-miss: match at stream head missed? TAKE-vs-KILL Δ at head pos.
lottery: take-rate over N random trials → exact odds.
short-query: take vs query/match len 1..16.
N>64: >64 identical candidates, which taken (kill-one-out).
dist-values: take/no-take + gain vs distance D.
Q1-skip: parse advance after no-match (comb inputs, size steps).
cap-model: enc-size bands vs input size (budget bands).
guard-3: 3rd distinct output-write site (lldb watchpoint census, 03§7.5 method).
T4-rare: rare short-take event census at scale.
B-trigger: block-split trigger near budget boundary.
index-deriv: bitstream/footer geometry vs counts fit.
D-A-sites: distance-take census + lldb pc sample at distance write.
L8-anomaly: selector 0xE08 (and 0xE02..0xE0F) accept/reject + ratio.
d64-gap1: match at d=64 with 1B gap, take?
selection: 2-candidate choice via kill-one-out.
FRSF/FRSF4: forced-raw threshold grids (incompressible↔compressible boundary).
DSYML: alphabet-size edges 55/63/71 + widths + level matrix.
BNDPO: boundary-position needles at L3/L4 (0xE03/0xE04).
H1@L8: HUFFMAN header presence at small counts (S5.5 t3 count<=10→RAW check).
L3-economics: 0xE03 ratio vs E01/E05.
E01-parse: L1 parse behavior + own-scratch words at +0x30 (E01) / +0xC0 (E00).
L5-take/decoy: L5 take vs near-match decoy.
mod-pattern: periodic patterns, periods 3/4/8/16/64.
eviction: re-query after K distinct hashes (gap-vs-table fit).
HUFFMAN-matrix: substream modes × levels.
tie-full: exact-tie choice via kill-one-out.
L9-scan-T4: L9 +1 full-search discriminator.
lazy-internals: lldb lazy-chooser state capture (pc/regs only).
L9-dynamic: L9 size-vs-total steps.
U4-otherP: lldb other-position probe (pc/regs only).
D00: d=0/empty-edge probes.
octet: 8B-word boundary cells (finder hashes 8B words, 02-S3.9.c).
Q1a/Q1b/Q2/COLD: query grids + fresh-process (cold) runs.
take-trigger: minimal take L per level; multi-candidate takes.
