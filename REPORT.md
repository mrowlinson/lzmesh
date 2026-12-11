# PREVDISP report — prev[] cyclic windowing via two-body parse dispatch

Branch `lanes/prevdisp` on tip `7a3c7521b`. One file changed:
`port/src/lzmesh_enc.c` (+2573/−6). No toks/parse-decision/emit/
decoder/API changes. `test_parse_bound.c` net-zero (call sites
touched mid-lane, reverted when stock signatures were restored).

## Design (landed formulation)

Dispatch ONCE per build in `lzmesh_u37_build` by span
`size+mt_prime`: masked iff `level==1 && span > 2^24` positions.
Stock path: span-sized `prev[]`, stock `lzmesh_u37_parse` and
every stock helper **verbatim** (signatures and bodies identical
to tip; diff removes only the 3 parse call lines → `parse_fn(...)`
indirect through a `lzmesh_parse_fn` pointer chosen once, plus the
alloc line). Masked path: ring of `2^23` entries (32MiB),
`lzmesh_u37_parse_w` — a clone of stock parse whose prev-touching
callees are clones (`best_w`, `s2_mx_best_w`, `r6_l1_mx_r0_w`,
`mx_peek_first_w`, `h1_store_visit_w`, `h1_catchup_w`,
`lzmesh_h1_l1_nowin_w`, link_w/link_ng_w, `i5_catchup_w`,
`t4_drain_w`), all appended at EOF so stock layout is untouched.
MT chunks (chunk+prime ≤ 8MiB by geometry) never dispatch masked.

Masked semantics (Option-A): writers store absolute preds
(`prev[ins&mask]=head[s]`, `head[s]=ins`, stock values). Walk
steps read `prev[qq&mask]` only while `pos−qq ≤ CAP` (peek:
`pos2−q2 ≤ CAP`, break-before-read); past the window the chain
ends after qq itself is processed (like exhaustion).
Slot-identity equivalence: at every walk site (s2/r0 challenger
peeks, peek_first) all linked positions are `< query pos` —
prime inserts `pp<prime≤pos`, store-visit links `pos` before
queries at `>pos`, catchup spans are `[lo,end)` with
`end≤pos` at the next query — so `qq+CAP` linked would require
`qq+CAP<pos`, i.e. `pos−qq>CAP`. Age test ⟺ entry stored by qq;
older candidates rejected, never mislinked.

### Formulations measured (brief: measure both)

| formulation | census maskedXL | dense64 e01 ST |
|---|---|---|
| epoch+offset pack (32b: epoch‖off−1) | 60/60 identical | +9.6% (sets9, load 23–25); +2.4% (sets5, load ~12) |
| **absolute + age-reject (landed)** | **60/60 identical** | **−2.36% (sets9)** |

Epoch variant rejected on perf (encode/decode per link/step).
Also measured dead ends on the threaded-pmask V1: stock text16
+2.5% even with all dispatch branches compiled out (param
threading/layout, not branches) → V3 two-body form. always_inline
masked walks: +13..15% dense64 (icache) — outlined clones kept.

## Gates

(a) Byte-identical vs tip `7a3c7521b` (census_driver both sides,
`cmp`): **2684 codec cells identical, 0 divergences** —
smallA 2068/2068, bigreal 303/303 codec (307 total; 4 cells are
`RESUME.md` missing in WT — both sides refuse rc=2, harness
artifact), densebound 79/79, p27 36/36, maskedXL 60/60
(20MiB+64MiB × 10 kinds × e01/e05/e09 whole, MT off — incl.
sparse, which diverged +81B under RAM7 plain-masked CAP23),
mtXL 108/108 (16MiB+ε/32MiB × workers{1,2,4} × e01/e05/e09),
stress64 30/30 (64MiB × {sparse,dense,words,per1000,mixed} ×
seeds{1,2,3} × e01/e05). Masked-body cells: 90 whole-stream
e01-class cells at 20–64MiB, all identical.

(b) Perf, CPU-time ABBA vs tip (time delta %, neg = faster;
box load 13–25 during runs, other lanes active):

| cell | path | sets×reps | delta |
|---|---|---|---|
| text16 e01 | stock (span=2^24) | 11×7 | **+0.24%** (−0.65% sets7 earlier window) |
| dense16 e01 | stock | 9×7 | **−1.47%** (−0.60% sets7) |
| text64 e01 | masked | 7×5 | **+1.77%** |
| dense64 e01 | masked | 9×5 | **−2.36%** |

Stock gate ≤+1%: pass (zero-cost claim holds; one sets5 window
read +2.24% on text16 — small-sample outlier, superseded by
sets11 +0.24%). Masked gate ≤+2% at 64MiB e01: pass both
corpora (RAM7 variants lost +2.2..+6.2% at 16MiB masked; here
16MiB stays stock and 64MiB masked wins/loses ≤1.8%).

(c) HWM (tracked-allocator audit build, requested bytes,
whole-stream MT off, 64MiB e01): prev site (s4_alloc32:
prev+head) 269,484,096B → 34,603,072B; **prev resident
256MiB → 32MiB** (≤32MiB target met). Peak live: text
403.99→179.99MiB, dense 435.77→211.77MiB (Δ=−224.0MiB both,
exactly the prev delta; output sizes identical).

(d) `make test` ROOT-TEST-GREEN (port unit incl.
test_parse_bound + CLI smoke) on final tree. ASan+UBSan:
maskedXL 60/60 byte-identical under sanitizer build, spot
cells (sparse64/dense64 whole e01, mixed32 MT4 e01) rc=0,
empty sanitizer log.

## Risks / notes for merger

- Semantics rest on the linked<query-pos invariant above;
  census+stress (2684 cells) are the empirical cover. Epoch
  variant (proof-carrying without the invariant) exists in
  lane history measurements but fails perf gate (b).
- Masked divergence vs tip remains possible on adversarial
  inputs where the winning L1 candidate sits >2^23 positions
  back (chain truncated at window). None observed in
  2684 cells incl. sparse/deep corpora at 64MiB; RAM7's
  sparse hunt cells are identical here.
- Stock-path codegen: stock function bodies/signatures are
  verbatim tip; only build's alloc+dispatch and the parse_fn
  indirect call differ. ABBA stock deltas ≈0% (above) are the
  layout evidence.

PREVDONE verdict=landed prev64=32MiB perfStock=+0.24% perfMasked=+1.77% byteident=2684
