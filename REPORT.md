# stateleak — R5-1 cross-call/post-failure state leakage, R5-2 bound-retry exact-fit boundary

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/stateleak/wt/r`, branch
  `lanes/stateleak` off `0b8511dd7`. Scratch/TMPDIR:
  `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/stateleak/tmp-api-tmp/` only
  (harness `work/src/harness.c`, corpus `work/cells/`, evidence `work/ev/`).
- Verdict: **Item 1 CLEAN** (0 hash mismatches vs fresh-process baselines over
  every briefed sequence), **Item 2 CLEAN** (cap=plen/plen+1: rc==plen and
  bytes == uncapped on 86/86 guard-page cases; 0 signals in 172 cases; the
  producing wrapper leg differs at exact fit — bound-retry-copy over the
  identical inner route — same hash, documented fine). No codec fix shipped;
  gates below all green on the unchanged tree.

## Item 1 (R5-1) — state leakage: CLEAN, 0 mismatches

Method: one C harness (`work/src/harness.c`, SHA-256 of encode output per
cell/level) linked against tip `port/src/lzmesh_enc.c`+`lzmesh_dec.c`.
Baselines: fresh process per cell x level (48 encodes). Sequences compared
hash-for-hash against those baselines. Corpus classes verified per cell
with `LZMESH_R11_TIME=1` R11CLS prints (fresh process per cell/level).

Corpus (24 cells; cls = geometry2 route class at e05/e09):

| cell | bytes | cls e05 | cls e09 |
|---|---|---|---|
| far32-lag6m | 33554432 | 8 | 8 |
| far17-lag5m | 17825792 | 8 | 8 |
| far20-lag3m | 20971520 | 8 | 8 |
| far24-lag11m | 25165824 | 8 | 8 |
| pool16m-256k16 | 16777216 | 7 | 9 |
| pool4m-64k32 | 4194304 | 0 | 9 |
| pool8m-4k64 | 8388608 | 7 | 9 |
| per64k-16m | 16777216 | 2 | 2 |
| per1m-16m-noisy | 16777216 | 2 | 2 |
| runs8m | 8388608 | 5 | 5 |
| text1m | 1048576 | 0 | 0 |
| rand1m | 1048576 | 0 | 0 |
| zeros4m | 4194304 | 0 | 1 |
| dense4m | 4194304 | 0 | 0 |
| mixed16m | 16777216 | 7 | 9 |
| text64k | 65536 | 0 | 0 |
| rand100 | 100 | 0 | 0 |
| text16k | 16384 | 0 | 0 |
| per251-8m | 8388608 | 1 | 1 |
| words4m | 4194304 | 0 | 9 |
| far9m-lag4m | 9437184 | 8 | 8 |
| rand8m | 8388608 | 0 | 0 |
| sparse32m | 33554432 | 2 | 2 |
| far24-cand10 | 25165824 | 8 | 8 |

Adaptive-prime engagement (instrumented scratch build, `LEG fxlarge84/10`
lines at bound cap; prime8 < 16MiB cap proves the far_lag-adaptive value
was used, not the 16MiB cap):

| cell | farlag | prime8 |
|---|---|---|
| far32-lag6m | 6291456 (6MiB) | 10485760 (10MiB) |
| far17-lag5m | 5242880 (5MiB) | 9437184 (9MiB) |
| far20-lag3m | 3145728 (3MiB) | 8388608 (8MiB floor) |
| far24-lag11m | 11534336 (11MiB) | 15728640 (15MiB) |
| far24-cand10 | 6291456 (6MiB) | 10485760 (10MiB) |

`far9m-lag4m` (<16MiB, cls=8) prints no fxlarge line: whole route, as
coded. `far24-cand10` (copies flipped every 256B, intended cls=10
candidate) measured cls=8 at both levels — recorded as measured, cls=10
coverage is therefore absent from this corpus (brief-required classes
cls8/cls9/small are all present).

Sequences (all in one process unless noted; mismatch = (len,sha256) != fresh):

| subtest | sequence | compares | mismatches |
|---|---|---|---|
| A seq-fwd | 24 cells in listed order, e05+e09 each, one process | 48 | **0** |
| B seq-rev | same 48 encodes in reverse cell order, one process | 48 | **0** |
| C fail-then-full | per cell/level: encode at cap=plen-1, then Y=`far32-lag6m` encode, then X at full cap | 48 afterfail | **0** |
| D prime-then-all | Y=`far32-lag6m` (e05+e09) first, then all 24 cells e05+e09 | 48 | **0** |
| E interleave | 2 threads: thread1 drives two streaming ctxs alternately chunk-by-chunk (A: far17 W=1MiB feed=65549 e09; B: far17 W=256KiB feed=4099 e09), thread2 streams C (mixed16m W=4MiB feed=99991 e05); main thread runs 3 rounds of MT buffer encodes (pool16m e09, per64k e05, text1m e09, far17 e05) concurrently, +1 post-stream encode | 3 stream + 13 buffer | **0** |

Subtest C cap=plen-1 outcomes (before the full-cap re-encode): 43x ret 0,
5x smaller-success (all decode the smaller form; full-cap re-encode after
fail+prime still matches fresh, above):

| cell | level | rc at plen-1 | cap |
|---|---|---|---|
| pool16m-256k16 | 0xE05 | FAILSMALL | cap=4220540 |
| text1m | 0xE05 | FAILSMALL | cap=218230 |
| dense4m | 0xE05 | FAILSMALL | cap=1240538 |
| dense4m | 0xE09 | FAILSMALL | cap=1365056 |
| far9m-lag4m | 0xE05 | FAILSMALL | cap=9405241 |

Fresh-process baseline hashes (len, sha256) — the reference every sequence
above matched byte-for-byte:

| cell | level | len | sha256 |
|---|---|---|---|
| dense4m | 0xE05 | 1240539 | `3ec5c4ef36bc449da76d8bf1c58368aba828bce1895a5cf49c7d3a89fb8aa764` |
| dense4m | 0xE09 | 1365057 | `4e7427ce502013f1f95b05cb6cbe61ce680e5cc5d235b2c3c6c62e2ca5dba34d` |
| far17-lag5m | 0xE05 | 17760901 | `0ae23ee557b227a3270219968c0bc83c2f93e36b4bfcbaa746d230f3363dbfc1` |
| far17-lag5m | 0xE09 | 17760901 | `0ae23ee557b227a3270219968c0bc83c2f93e36b4bfcbaa746d230f3363dbfc1` |
| far20-lag3m | 0xE05 | 20906482 | `a7c7b5e71681ffa236ad9adf1c541fcf0c6dc228ea636182d22e0db1b6202651` |
| far20-lag3m | 0xE09 | 20906482 | `a7c7b5e71681ffa236ad9adf1c541fcf0c6dc228ea636182d22e0db1b6202651` |
| far24-cand10 | 0xE05 | 25101676 | `543dd270bb428ebd7e47cbcf7961d2ea9b955160bfeda583704594507eb4c8de` |
| far24-cand10 | 0xE09 | 25101676 | `543dd270bb428ebd7e47cbcf7961d2ea9b955160bfeda583704594507eb4c8de` |
| far24-lag11m | 0xE05 | 25165830 | `b6c300dec2c37b7a2b875d4fb81d80cfe9414720022f798e7d8df67714d6bb8b` |
| far24-lag11m | 0xE09 | 25165830 | `b6c300dec2c37b7a2b875d4fb81d80cfe9414720022f798e7d8df67714d6bb8b` |
| far32-lag6m | 0xE05 | 33489514 | `8bce7e28d0980d2a0c81b26c64f934d9eed0403bfdbddeca7032e22f709bb8f3` |
| far32-lag6m | 0xE09 | 33489514 | `8bce7e28d0980d2a0c81b26c64f934d9eed0403bfdbddeca7032e22f709bb8f3` |
| far9m-lag4m | 0xE05 | 9405242 | `957e1dd9103a616255c42f8f86f73ddc565fafa2bcc5f4b10dfc10dec0fc6925` |
| far9m-lag4m | 0xE09 | 9405242 | `957e1dd9103a616255c42f8f86f73ddc565fafa2bcc5f4b10dfc10dec0fc6925` |
| mixed16m | 0xE05 | 5107397 | `784e44dfcb323b4172b4c381f09c42f2fef8b84e63691ac2786202cb4c49abea` |
| mixed16m | 0xE09 | 5098801 | `376deaeae59393eef96d4d96d55e09d2649bb66682174d8b0eb2132d170c1925` |
| per1m-16m-noisy | 0xE05 | 1048920 | `9c69651a34f7dfd9acfb7c48a39886a1159f5de7f2613c508bf8eed9d300d8f9` |
| per1m-16m-noisy | 0xE09 | 1048920 | `9c69651a34f7dfd9acfb7c48a39886a1159f5de7f2613c508bf8eed9d300d8f9` |
| per251-8m | 0xE05 | 284 | `aa21c1a763e9fe3750959335369b0549e4e1771c2fa767b01bb6b373b9fd6bdd` |
| per251-8m | 0xE09 | 284 | `aa21c1a763e9fe3750959335369b0549e4e1771c2fa767b01bb6b373b9fd6bdd` |
| per64k-16m | 0xE05 | 65587 | `48a38998b106842666edb7a8883056831a070135e9fd65eb45b71e929c9ce9ee` |
| per64k-16m | 0xE09 | 65587 | `48a38998b106842666edb7a8883056831a070135e9fd65eb45b71e929c9ce9ee` |
| pool16m-256k16 | 0xE05 | 4220541 | `83e9e88c7c82360a7fa539712e4eac4798d1a864bf19bcde48be661ad971d139` |
| pool16m-256k16 | 0xE09 | 4248918 | `d3f19ee76bed382892c178dec6de86c5b9fb1a7decd6de996aedb71567d2dec0` |
| pool4m-64k32 | 0xE05 | 1790669 | `7cf4979a3adf736a4b4f16c1bf22f0f05c474004038db272cc8420a254a35035` |
| pool4m-64k32 | 0xE09 | 1731935 | `d53f86aba59f6d67ef7a057859740ec3ecf20b2911f343d433b75642531ae865` |
| pool8m-4k64 | 0xE05 | 274173 | `d4948bca73ff8cfd0191cf160271dc4a249556af41fcf8b83684fc4405b50382` |
| pool8m-4k64 | 0xE09 | 274173 | `d4948bca73ff8cfd0191cf160271dc4a249556af41fcf8b83684fc4405b50382` |
| rand100 | 0xE05 | 106 | `1d4f131533b77575d48e60bcf407e1eb70a0318eb0ab8b738fc284847c0ae728` |
| rand100 | 0xE09 | 106 | `1d4f131533b77575d48e60bcf407e1eb70a0318eb0ab8b738fc284847c0ae728` |
| rand1m | 0xE05 | 1048582 | `b0e7dc74ad31dec1d14d78ddd0b029c3f3dc2444ac144ff99e357365418cded3` |
| rand1m | 0xE09 | 1048582 | `b0e7dc74ad31dec1d14d78ddd0b029c3f3dc2444ac144ff99e357365418cded3` |
| rand8m | 0xE05 | 8388614 | `722c6454ccec2de579fda7485dc6c6ccc9a16e4183738bd42a079f3ee120cfcc` |
| rand8m | 0xE09 | 8388614 | `722c6454ccec2de579fda7485dc6c6ccc9a16e4183738bd42a079f3ee120cfcc` |
| runs8m | 0xE05 | 95051 | `437a458506bd4030507d1d32d8a7a91dceb875a21a0765d41ae962f1ef77149c` |
| runs8m | 0xE09 | 95051 | `437a458506bd4030507d1d32d8a7a91dceb875a21a0765d41ae962f1ef77149c` |
| sparse32m | 0xE05 | 16373 | `d0c50dd30b0b7d7e396dfc2c24d96843c259de55a50c70e5cad588a259675f32` |
| sparse32m | 0xE09 | 16373 | `d0c50dd30b0b7d7e396dfc2c24d96843c259de55a50c70e5cad588a259675f32` |
| text16k | 0xE05 | 3765 | `1c37d01b7af549f96a1b4453515364ee97ef40bfb485141ecbb9326190f43792` |
| text16k | 0xE09 | 3757 | `d2fb5e120314b01c85ae20e7d99af506c2c6817d2733f540a1a22c04eca66816` |
| text1m | 0xE05 | 218231 | `198f8cc4c8ed2589c919225425bf9ca85dff369fac3749d315d350443c26eb85` |
| text1m | 0xE09 | 217604 | `3bef8f08e00b170b314a7fb793f785e9c9d784cbe1c9ba8a45c2767fcf8684df` |
| text64k | 0xE05 | 14018 | `92c8f241c57aa94c419990dcb3152d611ad5f9576de696268d7521a4c92a302e` |
| text64k | 0xE09 | 14018 | `92c8f241c57aa94c419990dcb3152d611ad5f9576de696268d7521a4c92a302e` |
| words4m | 0xE05 | 17969 | `03d54ab15c701ce6c697f76988b20398340fb982f5392edc1aa0846b91073e49` |
| words4m | 0xE09 | 18513 | `16edb76b685f346b552bd0834e8ca7bb143d1012aaafc6cb99d54a5cabed3a9d` |
| zeros4m | 0xE05 | 27 | `7a872b84e4a031a3066ac91273c74740313eadb252fdad40120a377f40a4cca3` |
| zeros4m | 0xE09 | 27 | `7a872b84e4a031a3066ac91273c74740313eadb252fdad40120a377f40a4cca3` |

No hidden cross-call state observed on any briefed sequence: order
(fwd/rev), post-failure reuse, adaptive-prime priming (Y->X), and
concurrent streaming-ctx + MT buffer interleave are all byte-identical
to fresh-process encodes.

## Item 2 (R5-2) — exact-fit boundary: CLEAN, 86/86 at cap>=plen

Cell set: parity2's 43 fresh viol cells regenerated in-scratch at this tip
(315 files from `FRESHHOLD-MANIFEST.tsv` source columns truncated to
manifest sizes; `batch_driver dual --full` vs live Apple: 1260 cells,
viols **43** — e09 37, e05 5, e00 1, breaks 0, same count and level split
as parity2's bed). Harness pattern per parity2 B5: fork-child encodes into
a dst flush against a PROT_NONE guard page, dst pre-filled 0xA5 sentinel.
Caps per cell: {Apple_len (alen), plen-1, plen, plen+1} = 172 cases
(parity2's 129 reproduced plus the plen+1 leg). Assertions: no signal
(no write at/past cap), sentinel intact in [rc,cap), success decodes to
src, and at cap>=plen rc==plen with bytes == uncapped (bound-cap) encode.

| cap | cases | signals | rc==plen & hash==uncapped | sent=1 | dec=1 on success |
|---|---|---|---|---|---|
| alen | 43 | 0 | n/a (42 rc=0, 1 smaller-success) | 43/43 | 1/1 |
| plen-1 | 43 | 0 | n/a (42 rc=0, 1 smaller-success) | 43/43 | 1/1 |
| plen | 43 | 0 | **43/43** | 43/43 | 43/43 |
| plen+1 | 43 | 0 | **43/43** | 43/43 | 43/43 |

The single tight-cap success at alen and plen-1 is the same cell both
times, matching parity2's lone exception:

| cell | level | cap | rc | note |
|---|---|---|---|---|
| fresh-archive-jsoup-custom-016 | 0xE05 | alen=552515 | 551982 | smaller inner leg, decodes exact |
| fresh-archive-jsoup-custom-016 | 0xE05 | plen-1=552529 | 551982 | same leg; sentinel [551982,cap) intact |

Leg accounting (instrumented scratch build `work/srcinst/lzmesh_enc_leg.c`,
diff `work/ev/leg_src.diff`; identical bound-cap hashes stock-vs-legged
43/43, so instrumentation is byte-neutral). Wrapper =
`lzmesh_encode_dispatch` R3-3 bound-retry decision; inner = dispatch_inner
route. Uncapped (bound cap) inner routes over the 43 cells:
whole-route 39, chunked-route 4.

| cap | producing wrapper leg | inner route of producing encode | vs uncapped |
|---|---|---|---|
| bound (uncapped) | direct-inner 43/43 | whole 39 / chunked 4 | — |
| plen | bound-retry-copy 43/43 | whole-route or chunked-route (retry's bound inner) | inner route identical to uncapped 43/43; wrapper differs, hash identical => fine (documented) |
| plen+1 | bound-retry-copy 43/43 | same as plen | same as plen |
| plen-1 | bound-retry-kept-inner 43/43 (42x inner=0, 1x jsoup inner=551982) | tight inner declined or smaller fallback | canonical wt=plen does not fit; inner result kept per R3-3 contract |
| alen | bound-retry-kept-inner 43/43 (wt=plen > alen on all 43) | same as plen-1 | same |

jsoup leg trace (tip plen=552530; note parity2's ban-build tight leg was
also 551982, so the inner smaller form is unchanged — at this tip the
bound canonical form is 552530 and cap=plen returns exactly it via retry):

```
cap=plen-1: LEG whole-route cap=552529 -> LEG whole-route cap=955399 (bound retry)
            LEG bound-retry-kept-inner wt=552530 cap=552529 inner=551982
cap=plen  : LEG whole-route cap=552530 -> LEG whole-route cap=955399 (bound retry)
            LEG bound-retry-copy wt=552530 cap=552530 inner0=552530
```

No cap-invariance break: differing hash at cap=plen vs uncapped occurs
0/43 cells. The wrapper leg at exact fit is the bound-retry copy leg; its
inner encode runs at bound_tmp, i.e. the identical encode that produces
the uncapped bytes (route-identical 43/43, hash-identical 86/86).

## Gates (unchanged tree; no fix needed)

| gate | result |
|---|---|
| census2 (141 files x 4 levels, dual --full, tip build) | 564 cells, viols **0**, breaks 0; plen identical to finalcensus2 snapshot on 560/560 shared keys (0 diffs) |
| make test (BUILDDIR scratch) | **ROOT-TEST-GREEN** rc=0 |
| ASan+UBSan spot (detect_leaks=0) | harness interleave rc=0 (16/16 lines hash-identical to stock run); exactfit subset (5 cells x 4 caps incl. jsoup + 33MB claude-logs) rc=0, 20/20 sig=none, plen/plen+1 match=1 |

## Commits

- This REPORT.md (only change; no codec edit — both items measured CLEAN).

Reproduction (scratch `.../stateleak/tmp-api-tmp/work/`):
`src/gen_corpus.py` + `src/gen_far.py` (cells), `src/harness.c` (modes
fresh/freshstream/seq/failthen/prime/interleave/exactfit/encfile),
`src/run_item1.py` -> `ev/item1-{fresh,seq-fwd,seq-rev,failthen,prime,interleave}.tsv`,
`src/regen_fresh.py` -> `freshcells/` + `fresh-manifest.tsv`, evidence
`batch_driver` dual (`ev/fresh-dual.tsv`) -> `ev/viol43.tsv` ->
`ev/item2-exactfit.tsv`; leg build `src/make_leg.py` ->
`srcinst/lzmesh_enc_leg.c` (`ev/leg_src.diff`), `ev/item2-exactfit-leg.tsv`,
`ev/item2-leg-bound.txt`; gates `ev/census2-dual.tsv`, ASan `ev/asan-*.tsv`.

STATELEAKDONE item1=clean-0-mismatches-48x4+interleave item2=guard172-signals0-plen86/86-match-leg=retry-copy-same-inner census2=564-viol0 maketest=GREEN asan=clean nofix
