# CCFIX1 — wa_tiled_cuts spendfix-adoption overflow fix

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/ccfix1/wt/r`, branch `lanes/ccfix1` off tip `95f2faf53`. Scratch: only `lane-scratch/ccfix1/tmp-api-tmp/ccfix1work/` (TMPDIR there; no `/tmp`, no repo `tmp/`).
- Diff: `port/src/lzmesh_enc.c` only, 2 hunks (adoption clamp/decline at line 32902, reader guard at line 25312). No parse changes beyond clamp semantics.

## Finding

`wa_tiled_cuts`/`wa_tiled_fire` are `_Thread_local size_t[8192]` (`lzmesh_enc.c:18376`). The spendfix adoption copied `sp_nc` entries uncapped:

```c
wa_tiled_ncut = sp_nc;
memcpy(wa_tiled_cuts, sp_cuts, sp_nc * sizeof *sp_cuts);   /* pre-fix */
```

`wa_tiled_fire` follows `wa_tiled_cuts` in TLS, so `sp_nc > 8192` corrupts adjacent TLS. The adjacent fire fill already clamped `qfi < 8192`; the cuts memcpy did not.

## 1. Reachability — verdict: no:bound (no trigger constructed; bound proven for default dispatch)

Bound chain from code:

1. Hard cap: `lzmesh_spendfix` allocates `cap = size/16384 + 16` (`:29278`); every append in `lzmesh_spend_cuts` (`:29120`) returns `(size_t)-1` when `nc >= cap` (`:29149`, `:29164`, `:29228`), and spendfix only returns a converged `nc` from a successful call. So `sp_nc <= size/16384 + 16` for the `size` argument of that call.
2. Consequence: `sp_nc <= 8192` is guaranteed whenever `size <= 133,971,967` (quotient 8176 + 16 = 8192).
3. Default chunked dispatch: chunked geometry clamps chunk to `LZMESH_MT_CHUNK_MAX = 4MiB` (`:77`), and the spendfix `size` argument is chunk-relative (prime excluded). Per-call bound: `sp_nc <= 4194304/16384 + 16 = 272`.
4. Whole-stream path (size > 133,971,967) is reachable only via env-forced whole (`LZMESH_MT_DISABLE=1`, forced `LZMESH_MT_CHUNK`), or geometry whole-routing (periodic / long-period / long-repeat detectors return `n`), and additionally requires level 5, `!conv`, and exact spendfix convergence including raw-flag stability. The cap alone does not exclude `sp_nc > 8192` in that residual window; this is closed by the fix regardless (decline, below).

Measurements (instrumented scratch build logging every spendfix iteration `nc` and every converged adoption; logging removed before commit):

- Battery tiers (webarchive + webarchive-raw + large + full, seeds 0–15 as applicable): 792 cells scanned, spendfix converged on 3 cells only — `s01/s02/s06-wril370` (310,664 B), all `nc=5`. `max_sp_nc = 5`, `max_iter_nc = 5`.
- Adversarial generators (desert-repeat structured+random, seacut-dense lit/structured alternation, il370 clones scaled ×20/×200, desert+alpha16, desert+alpha64): spendfix entered on desert shapes but never converged at scale (raw-flag oscillation / projection bail at iteration 3). Iteration `nc` measured: 244 @ 16MiB, 539 @ 32MiB, 2,151 @ 146,800,640 B — spacing ≈62–69kB/cut, matching the blk≥2 budget clamp `BCLAMP=62448`. Extrapolated iteration count >8192 needs ≳530MiB whole-stream, plus exact convergence incl. flags, which was never observed.
- Mixed/textlike/random/alpha16/alpha64 stationary classes (4–8MiB): spendfix never entered (F1 converges).

Verdict: no triggering input constructed despite the adversarial search; `sp_nc <= 8192` is proven under default dispatch (chunk bound 272, and ≤133,971,967B whole). The env-forced whole-stream residual above that is theoretical only — the fix makes it safe by construction.

## 2. Fix

Adoption site (`:32902`): adopt only when `sp_nc <= 8192` (assignment + memcpy + fire fill unchanged inside the guard). On overflow, `h3n = 0` declines the forced-split adoption and falls through to the existing stock `lzmesh_h3_split` on the same spendfix takes — byte-identical for every `<=8192` outcome.

Defense-in-depth (`:25312`): `lzmesh_wa_forced_split` returns 0 (decline to stock split) if `wa_tiled_ncut > 8192`, so no reader can walk past the TLS lists even if a future writer breaks the invariant.

Decline-branch exercise (scratch-only simulation, threshold lowered to 4 so the real `nc=5` fired cells take the decline path): all 3 fired cells encode + roundtrip correctly via stock split (sizes 240,433 / 240,063 / 240,399 vs tip 241,302 / 241,106 / 241,455). Proves the decline path is decode-sound.

### Mirror audit — every `wa_tiled_cuts`/`wa_tiled_fire` write in the file

| Site | Kind | Guard |
|---|---|---|
| `:19081`, `:20179`, `:20322`, `:20347` | parse appends | `wa_tiled_ncut < 8192` each ✓ |
| `:29343` (spendfix internal probe) | memcpy adopt | clamped at `:29342` (`nc < 8192 ? nc : 8192`) ✓ |
| `:29335`, `:29348` | save/restore snapshot | size = entry `wa_tiled_ncut` snapshot (invariant ≤8192) ✓ |
| `:32059`, `:32257` | memmove inserts | `if (wa_tiled_ncut >= 8192) break` before insert ✓ |
| `:32241`, `:32279` restore pair | memcpy restore `tncut_bak` | snapshot of `wa_tiled_ncut` ✓ |
| `:33015`→`:33044` | S2 adoption memcpy | requires `nc2 <= 8192` ✓ |
| `:33031`, `:33049` | save/restore | explicit `saven2 <= 8192` malloc guard, else zeroed ✓ |
| `:32902` (was 32890) | spendfix adoption memcpy | **was unguarded — FIXED (clamp/decline)** |
| `:25312` | `wa_forced_split` reader | **added >8192 decline guard** |

Invariant after fix: every writer sets `wa_tiled_ncut <= 8192`, so the snapshot save/restore sites (which copy `wa_tiled_ncut` entries) are safe by induction from the TLS zero initial value.

## 3. Gates (all vs tip 95f2faf53 unless noted)

- Byte-identity: **632 cells, 0 diffs** (tip CLI vs fixed CLI). Corpus: webarchive seeds 0–7 × {e05,e01}, webarchive-raw seeds 0–3 × e05, large seeds 3/9 × {e05,e09,e00}, full seeds 3/9 × e05, custom mixed/textlike/random/alpha16 seed3/9 @4MiB+8MiB × e05. Includes the spendfix-fired cells `s01/s02-wril370` e05.
- `make test`: ROOT-TEST-GREEN (api_contract 41/0, roundtrip 152/0, CLI smoke e00/e01/e05/e09 + determinism + garbage + empty all PASS).
- ASan+UBSan (`-fsanitize=address,undefined -fno-sanitize-recover=all`, fixed build): clean (rc=0, no reports, roundtrip OK) on `s01/s02/s06-wril370` e05, desertrep-16MiB e05 (spendfix-entered), desert-a64-32MiB e05.
- Dual-decode spot (fixed enc → Apple dec = input; Apple enc → fixed dec = input; fixed roundtrip): OK on all 6 spot cells (`s01/s02-wril370`, mixed seed3/9 @4MiB+8MiB, e05).
- Size ≤ Apple spot (e05): pass on fired + 4MiB cells (`s01-wril370` 241,302≤241,332; `s02` 241,106≤241,140; mixed-s3-4m 736,931≤737,925; mixed-s9-4m 1,229,217≤1,229,314). Two 8MiB mixed cells exceed Apple (+21,508B/+0.91%, +83,583B/+3.50%) but are byte-identical to tip — pre-existing tip delta, fix introduces 0B.
- Perf ABBA (best of 4 interleaved, non-fired cells): mixed-8MiB-s3 e05 tip 0.065s vs fix 0.067s (medians equal 0.068s, ratio 1.033); alpha16-8MiB tip 0.128s vs fix 0.127s (ratio 0.994). Within noise; non-fired cells unchanged by construction (guard not taken).

CCFIX1DONE reachable=no:bound maxspnc=5 fixed=2 byteident=632
