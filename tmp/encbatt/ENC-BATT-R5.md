# ENC-BATT-R5 — L0 multi-block HUF (u36m) + sched past 65535 (T5 close) (EXEC)

Date: 2026-09-18. Lane: ENC-BATT (execution). Confinement: LZMESH-cleanroom
only; zero main-LZMESH contact. No commits. Builds on ENC-BATT-R4 (77 seeds,
47,740 cells, 4,403 ENC_DIFF, zero every other bucket).

STATUS: COMPLETE. Fixes landed + unit green + full 77-seed battery re-run
done (§6 counts final).

## 1. RESULT (headline)

- **47,740 cells, 4,213 ENC_DIFF (R4: 4,403; -190, FIXED 190 /
  REGRESSED 0)**; every other bucket still ZERO. Pass 91.17% (R4: 90.78%).
- Per-selector: e00 582->392 (-190) | e01 1822->1822 (0) |
  e05 996->996 (0) | e09 1003->1003 (0). EXACT accounting (§6).
- FIX-D/D2 close L0 multi-block HUF modulo A4 table-ties (fixed 138:
  period 68 + alphabet 62 + textlike 8; sparse multis 0/77 — all A4
  fo-ties with IDENTICAL C/R structure, §6 sample).
- FIX-E CLOSES R2-T5 (u16 past 65535): all 52 run cells fixed.
- e00 residual 392 = multi 162 (sparse 77 + textlike 69 + alphabet 15
  + period 1) + small 230 (textlike 168 + sparse 44 + alphabet 17 +
  period 1) — 100% R4-A4 class (structure matches, tables differ).
- NEW OPEN ITEM R5-A5 (E-B6 degenerate meta): port declines
  exactly-uniform freqs (k64-cyclic oCOMP/pRAW); off-corpus (random
  draws vary; corpus p64-uniform period multis probe IDENT) — zero
  battery cells affected, next-round port-coverage item.

## 2. FIXES LANDED (in-tree, uncommitted)

### FIX-D: u36m L0 multi-block HUF (multi-block close)

R5-probed oracle model (L0 non-run, n>16393):
- Schedule = u20 budget caps on the SHARED walker (16385/32768/62448-
  repeat + TEST2 absorb<9 at every stop; S2 verified: n=111609 absorb
  C62456, n=111610 split C62448+R9; S3+ same rule assumed).
- Block0 is BYTE-IDENTICAL to single-block encode of the head
  (b0==single(head) on n=17000/20000/50000, alpha).
- Later COMP blocks = single shape with no-pre-emit len (rest n-3 vs
  n-4; exactly 1 byte differs vs single, b1/s1 ds=615: off 11
  0x64 vs 0x63) — u17 analog.
- Per-block COMP iff layout + rollback + header-gates + per-block
  TIER-1 (ds>fo); NO local TIER-2 (alpha tail-33 COMP with blklen
  42>33; sparse-33 RAW via TIER-1 — the "cutoff 32/33" EMERGES from
  TIER-1, no threshold constant).
- Global keep = TIER-2 on pre-ff total (sum blklen, END excluded) <= n
  (D-sweep pin: rnd-head+alpha-tail t=46 single, t=47 multi, pre-ff
  outpos 16432 vs n; pure size-compare REFUTED at t=46).
- Mixed content splits per-block (C+R / R+C / C+R+C all probed);
  all-random collapses to single RAW via global TIER-2.
Port: `lzmesh_u36m_block` (probe: 0 RAW / 1 HUF / 2 RUN) +
`lzmesh_u36m_want` (sched walk + global TIER-2) + `lzmesh_u36m_emit`
(validate + write passes, shared u35 lane packer). `u35_layout` /
`u35_emit_inner` generalized to (ncap, later, noend) inners; u35/u36
single paths bit-identical (wrappers pass old params).

### FIX-D2: run-shaped blocks in mixed input

Oracle emits the RUN shape (u10 first / u17 later) for all-equal
blocks inside mixed input (run-head+alpha-tail -> C16385/16+C-tail;
alpha-head+run-tail, run-middle, run-tail-9/13 all probed). Port
`u36m_block` checks is_run first (kind 2); emit writes the run shape
inline. G/H/G2-G5 probes -> all IDENTICAL.

### FIX-E: u20 schedule past 65535 (R2-T5 close)

Oracle runs past 65535 continue the budget schedule (n=65536/66000/
70000/100000 -> C16385/C32768/C-rest; n=114688 4th block after
C62448; 200k/300k repeat 62448). `lzmesh_u20_sched` (ds[3], capped
65535) REPLACED by `lzmesh_u20_nblocks` (loop caps) + positional
`lzmesh_u20_block` (O(1) prefix sums, any k); u16 want/emit loops
already k-generic, no change. Public `nblocks`/`blocksize` kept.
Runs n=65535..300000 sweep -> all IDENTICAL.

### Stale-test updates (all oracle-confirmed IDENT before flipping)

- test_m19_m12: L0 n=65536/100000 RAW -> 79B multi-COMP pins
  (DS/EX vectors; T5 close).
- `make unit` green (exit 0; all suites fail=0; XFAILs only).

### Files changed

- `tmp/portrepo/src/lzmesh_enc.c`: u20 walker rewrite (~70 lines);
  u35 layout/emit inners (~30); u36m want/emit/run-shape (~200);
  want/emit L0 wiring + seam comments (~20).
- `tmp/portrepo/tests/unit/test_m19_m12.c`: T5 pins flipped to COMP.

## 3. VERIFICATION BEFORE BATTERY

- Build warning-free (cc -O2 -Wall -Wextra).
- Multi sweep (alpha k=2..256 Incl boundaries 16393/16394/49161/49162/
  111609/111610/174057/174058/262144; sparse; random; runs to 300000;
  mixed A-H/D46/D47; periodics p2..32): 86/108 IDENT; all 22 DIFFs
  diagnosed (A4-ties + k64-cyclic E-B6-decline, both residual, §5).
- FIX-D2 mixed-run probes (G/H/G2-G5): 6/6 IDENT.
- Corpus-exact multi sample (gen_input analogs): 37/48; alphabet/
  period/random/run 24/24 IDENT.
- R4 min repros kept: e00-min IDENT (single path untouched); D46/D47
  boundary IDENT (global TIER-2 exact).

## 4. FIX-VS-SPEC LEDGER (R4 grades + R5 findings)

| Item | R4 grade | R5 disposition |
| R3-A1 (L1 P0-insert model) | SPEC-GAP, P0 OPEN | still open (spec lane); no port change |
| R4-A3-L1 (L1+ B-TAB emission) | SPEC, open | still open; u35 keeps declining |
| R4-A4 (Huffman limit rule) | OPEN, unfitted | still open; now ALSO covers sparse/textlike multi fo-ties (§5) |
| R2-T5 (u16 past 65535) | documented limit | CLOSED by FIX-E (this round) |
| L0 multi-block HUF (n>16393) | open next-leg | CLOSED by FIX-D/D2 modulo A4-ties (this round) |
| R5-A5 (E-B6 degenerate meta) | NEW (found R5) | OPEN port-coverage; off-corpus (cyclic-uniform only), §5 |
| R2 L3-L9 / e01-e09 general COMP | architectural | untouched |

## 5. RESIDUAL NOTES (open investigation)

- R4-A4 now spans single AND multi: sparse multis fo±1-30, textlike
  ±1-3B, same-length ties. Same unfitted limit rule; multi adds no new
  mechanism (structure C/R pattern matches; only tables differ).
- R5-A5 (E-B6 degenerate meta): exactly-uniform freqs (k64 CYCLIC)
  -> port `lengths()` nz<2 decline (oCOMP/pRAW), oracle COMP. Corpus
  alphabet uses RANDOM draws (freqs vary, meta non-singleton) and
  corpus periods p64-random-unit probe IDENT, so ZERO battery cells
  affected; next-round port-coverage item (needs degenerate-meta wire
  shape study via hufx.py).
- R4-A4 + R5-A5 + R3-A1 + e01/e05/e09 general COMP = next legs (R6).

## 6. RE-RUN RESULTS (R4-equivalent full battery, post-fix)

Command (same 10-shard layout as R2/R3/R4):
`battery.py --oracle ./oracle_probe --port ./port_cli --out
results/encbatt-r5/shard<off> --tier full --seeds <n> --seed-offset <off>
--selectors e00,e01,e05,e09`
(launched 2026-09-18T05:52:42Z; 10 parallel shards via xargs -P10;
wall 14m51s; macOS has no setsid — foreground xargs, idempotent
per-shard runner /tmp/encbatt_shard.sh.)

- **47,740 cells, 4,213 ENC_DIFF (-190 vs R4)**; every other bucket
  still ZERO (DEC_DIFF/ENC_ZERO_ASYM/DEC_ZERO_ASYM/CROSS_FAIL/
  ROUNDTRIP_FAIL/ORACLE_BAD/NONDET/CRASH/TIMEOUT all 0).
- Per-selector: e00 582->392 (-190) | e01/e05/e09 unchanged.
  Pass 91.17% (R4: 90.78%).
- Flip-analysis vs R4 fail-set: FIXED 190 (all e00 n>16393: alphabet
  62 + period 68 + run 52 + textlike 8); REGRESSED 0 (no R4-identical
  cell flipped).
- Repro re-runs: e00-min IDENT (44B, kept); e05/e09-min IDENT (kept);
  e01-min still oCOMP/pRAW (by design, R3-A1); s17 e01 IDENT (T4 kept).
- e00 residual 392 = multi 162 (sparse 77 + textlike 69 + alphabet 15
  + period 1) + T5 runs 0 (52/52 closed) + small 230 (textlike 168 +
  sparse 44 + alphabet 17 + period 1, R4-A4 intact).
- Residual-multi structure audit (6 sampled cells): C/R block pattern
  IDENTICAL oracle-vs-port in all 6 (incl 6-block 262144-sparse);
  only per-block fo/tables differ (textlike often same-length pure
  tie-breaks) — no structural gap hiding behind A4.
- `make unit` green (exit 0; all suites fail=0; XFAILs only);
  build warning-free.

## 7. REMAINING CLASSES + NEXT LEGS (rev R4 §7)

- R4-A4 limit rule (single 230 + multi sparse/textlike; §5).
- R5-A5 degenerate meta (off-corpus; wire-shape study).
- R3-A1 P0-hunt (spec lane); R2 L3-L9; e01/e05/e09 general COMP.

## 8. ARTIFACTS

- Report: this file. Tooling (tmp/encbatt): mb5_probe.py,
  mb5b/c/d/e/f/g_probe.py (schedule/shape/gate pins), mb5v/w/x_probe.py
  (verify + corpus-exact sample).
- Battery: `tmp/portrepo/results/encbatt-r5/` (10 shards + logs; done).
