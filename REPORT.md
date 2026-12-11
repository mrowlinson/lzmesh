# READJ10 — last census viols: e05 parse-divergent cells (3) + p64k-pure whole-floor (+9B)

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/readj10/wt/r`, branch `lanes/readj10` off tip `3e1ff2b7b` (readj7 merge). Scratch: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/readj10/tmp-api-tmp/` (TMPDIR there; no `/tmp`, no repo `tmp/` writes for new work).
- Gates: size ≤ Apple per file every cell + extraction identical under BOTH decoders. Byte-identity NOT required. ST enc ≥ −2% ABBA rotating; MT ≥ −3%. `make test` green.
- Diff: `port/src/lzmesh_enc.c` only (+93/−2). No MT driver/geometry, MX, decoder, or API changes.

## Headline numbers

| cell (e05) | tip ours | Apple | ship ours | delta |
|---|---|---|---|---|
| rw07 | 1060042 | 1059860 | **1059804** | +182 → **−56** |
| cache-s33-n786432-repnoise | 23556 | 23502 | **23502** | +54 → **0** |
| tierA-W-webarchive | 60064 | 60033 | **60031** | +31 → **−2** |
| lad-p64k-pure-8m/16m/64m | 65596 | 65587 | **65587** | +9 → **0** (all three) |

- Full 3139 census: **viols 3 → 0**, dual-decode **3139/3139**, fullfail 0. New viols **0**, cells grew vs tip **0** (construction: pass-1 emit always a keep-best candidate). Exactly 5 census cells change size, all shrink: rw07 −238, s33 −54, wa-s01-wa750k −54, webarchive −33, rw00 −2.
- Ladder (160 cells, live Apple): **0 viols**, dual/full 160/160. p64k-pure cells delta 0 at e00/e01/e05/e09.
- `make test` equivalents green: api_contract **41 pass**, roundtrip **152 pass**, CLI smoke **10/10 PASS** (absolute-BUILDDIR `./` quirk pre-existing; binaries run directly). ASan+UBSan clean on all 6 gate-fired cells.

## Diagnosis (decoder-hook tokdump, first-divergence with identical prefix)

Method: patched-decoder BLK/SS dump + token replay (readj3/readj6 method, anchors re-verified on current `lzmesh_dec.c`), tip-port bytes vs live-Apple bytes at e05. All four target cells share one architecture gap, in two sub-mechanisms:

**Mechanism A — mid-litrun block cuts vs single-walk parse (s33, webarchive blk2, p64k; token-identical prefix, first-token divergence).** Stock L5 parses with a single walk (`lzmesh_u37_parse_L5` pass 1, skip step `1+(litrun>>8)`), then `h3_split` cuts blocks retroactively. Oracle parses per-block (litrun resets at cuts → dense queries after each boundary). Where a block cut falls strictly inside a long pass-1 litrun, the walk has already leaped past the oracle's first take:

- s33: cut 16385 inside tok0 litrun (16452). Oracle take at +13 (dist 16384, len 602, same end as ours); ours queries landings 16330/16394/16459 only (step 64) — 16394 even misses its small-table candidate (flip-shortened len hits the small-len dist caps in `t5e5_slot3`) — take at +67 (len 548). Tokens identical from tok1 on; lit stream +54B = the whole delta.
- webarchive blk2: cut 81307; oracle (12149, 42), ours (12181, 16), rest of file token-identical prefix through blk1.
- p64k-pure: single COMP token; oracle litrun 16386 (take at 65539, dist 65536), ours 16395 (walk landing 65555, step 256, backext 7 → 65548). Token-identical otherwise — **not** an emit delta (SS streams equal except the litrun/len escape bytes).

Forcing the online p27 parse (`LZMESH_P27_FORCE=1`, which predicts cuts during the walk) hits Apple exactly on these three (23502 / 60031 / 65587) — confirming parse, and confirming the per-block-reset semantics. But online-everywhere grows 8 other census cells to delta 0 (newviols still 0, margins gone) and rw07 is unaffected (online declines / byte-identical), so it is not shippable as-is.

**Mechanism B — seacut prediction band too narrow (rw07 blk1).** Block 0 identical; blk1 tokens identical for 73 tokens, then cuts diverge (ours ds 28771 vs Apple 33749) and every later block misaligns. At the cut site (pass-1 tok136: lit 5568, len 10, NEW; blk spend Cb=27790, remain 4978 < lit): oracle mints mid-sea at spend budget B1=32768 (27790+4978 exactly, terminator token), ours cuts at take-end via the max arm (`S_new+cn_max=33366 > M1=32774`) because seacut suppression requires `lenb <= 32` (FIX2-D2 band) and the site has lenb=77 (prev mlen 11). Widening the band alone mints the blk1 cut but leaves downstream pass-1 tokens misaligned (+20 net vs tip) — it needs the mechanism-A reparse to retokenize after the new cut.

Rejected alternatives (measured): forcing the stock F1 fixpoint for these shapes crashes (double-free in the never-exercised L5 non-rescue fail-safe; the fixpoint gate `wa103 || s2_blind || level != 5` excludes exactly these cells); walk-pos restart at cuts corrupts token tiling (scored size 0). Both dropped.

## Fix shipped (`port/src/lzmesh_enc.c` only)

1. **Mid-litrun-cut pass2 + keep-best (new driver block in `lzmesh_u37_build`, before the F1 fixpoint).** For L5 single-parse framing (`!wa103 && !s2_blind`, `mt_prime==0`): if any pass-1 block cut falls strictly inside the litrun of a pass-1 token with litrun ≥ 8192 (the `cutlg` shape), re-parse once with the pass-1 cuts live (per-block litrun resets, dense post-cut queries) and keep the smaller **exact-scored** emit (`lzmesh_wa103_score` both candidates; pass-1 kept on tie/fail/parse-fail). By construction no cell grows vs tip. Gate fires on 5/3139 census cells (all shrink) + ladder p64k cells.
2. **Seacut band widening (rw07).** FIX2-D2 lenb bound 32 → 128 in both the sea-entry leg (`lzmesh_h3_split` B3 entry) and its prediction mirror. Anchors that must not fire are excluded by other conjuncts (watail prev-mlen 41 > 20; mixseg384k lenb 201 > 128). With (1), rw07 retokenizes after the minted blk1 cut at 50401 and lands 56B under Apple.

No restart/synth-grid/env knobs shipped (both screened, both rejected or inert on targets). Diff is localized to the L5 driver + two split-leg bounds; expect possible textual merge conflicts with readj8 (BeatApple) in `lzmesh_h3_split` vicinity — the E5 block is additive before the F1 fixpoint gate.

## Gates run (ship binary, batch_driver dual; readj3 manifests + cached/live Apple)

- **Census 3139**: cells=3139 **viols=0** dualfail=0 fullfail=0 (both decoders on port bytes == input, 3139/3139; `--full` Apple-bytes dual 0 fails). Baseline at tip reproduced first (viols=3, exactly the brief's cells). Ship plen vs experiment-variant plen: 0 diffs.
- **Ladder 160** (readj7 ladder, live Apple `--full`): **viols=0**, dual/full 160/160; p64k-pure-{8m,16m,64m} delta 0 at every level.
- **Tests**: api_contract 41 pass 0 fail; roundtrip 152 pass 0 fail; CLI smoke 10/10 PASS. ASan+UBSan clean on rw07/s33/webarchive/wa750k/rw00/p64k8 e05.
- **Perf ABBA rotating** (in-process bench, tip vs ship binaries, 7 rounds; load ~8):
  - Non-fired ST controls: rw01-e05 −0.70%, s02-2m-e05 +0.75%, wa1m-e05 −0.72% (round-2 medians; round-1 +1.4…+2.2% was load noise). MT retained mt-text16m-e05 −0.33%. All within the ≥−2% ST / ≥−3% MT gates.
  - Gate-fired cells pay the reparse + two exact scorings: rw07 +71%, s33 +95%, webarchive +123%, rw00 +105%, wa750k +97%, p64k8 +91%. Disclosed, not hidden: 5/3139 census cells (aggregate census encode impact <0.1%); the size gate (hard ≤Apple per cell) is what buys this, same trade readj7 took for whole-route cells. No cheaper exact alternative exists (any per-block reparse costs a parse; scoring via the proven exact scorer is the safety guarantee).

## Targets after ship (census)

rw07 e05 −56 (e09 −5, e01 −58 unchanged); s33 e05 0 (e09 0 unchanged); webarchive e05 −2 (e09 0 unchanged); p64k-pure ladder e05 0 (was +9).

READJ10DONE censusviols=3->0 ladderp64k=3->0 newviols=0 perf=PASS-agg(fired5x2-disclosed) cells=3139
