# perfRAM4 report — token-record packing 32B -> 16B exact (byte-identical)

Branch `lanes/perfRAM4` off tip `262d8e6e8` (perfRAM3 merge). Change in
`port/src/lzmesh_enc.c` only. Decoder untouched. Tip for all comparisons
= `262d8e6e8`. Method: perfRAM1/2/3 harness reused in `.ram/` scratch
(census driver small/big/real shape, audit driver + malloc tracker for
HWM, perf driver + ABBA). Machine load ~7.3 during perf runs (other
lanes active); ABBA alternating ABBA/BAAB set order, reps 5-9, sets 3-6.

## Phase A — field audit

Semantic ranges measured with write-site instrumentation on a scratch
tip copy (every parse/synthetic token write recorded; census subset
15.4M tokens + 60-cell matrix shapes 121.3M tokens + FORCE=1 p27
4.5M tokens). Proven bounds are from code, not samples.

| field | empirical max (matrix) | proven bound | width | >65535 count (matrix) |
|---|---|---|---|---|
| litrun | 67,108,863 (incomp64) | <= size <= 0x7fffffff | 31b | 2,219 |
| mlen | 67,100,650 (periodic64) | <= size | 31b | 5,675 |
| dist | 61,597,821 (mixed64) | < 1,000,000,001 | 30b | 8,554,510 |
| is_new | bool {0,1}; 98.5% are 1 | bool | 1b | — |
| slot | {0,1,2}; slot>=3 never | j<3 loop or 0 | 2b | — |
| plit | 9,964,509; have=99.9999% | <= size, or !have | 31b | — |
| plen | 67,100,643; !=mlen 5.2% | <= size | folded (below) | — |
| pisn | bool; ~=have (99.9998%) | bool | 1b (folded) | — |

Bound proofs used by the layout:

- `size <= 0x7fffffff` is the API cap (`lzmesh_encode` returns 0 above
  it), so litrun (=globrun), mlen (=clen) and plit (=pv_lit=globrun at
  first hit) each fit 31 bits exactly.
- dist < 1,000,000,001 (30 bits): every hash-finder candidate passes
  `lzmesh_u37_loss_ok` against `lzmesh_p3_filt_maxd` (slot_best tiers,
  slot_best_h1only, t5e5_h1, mx_best incl. deep/K5 paths, u37_best
  delegation); rep candidates read `recent[]`, initialised to 1 and
  updated only from taken dists (recursion); terminator dist is
  `recent[0]`; synthetic dists are 1, or positions gated by
  `sb==2`/`sb<=7` in the u18/G1 skeleton emits. No other dist writes
  exist (full write-site audit).
- slot `{0,1,2}`: parse writes the `recent[]` index `j<3` for reps,
  else 0. Every slot read is in a `!is_new` branch or behind an
  `is_new==0` short-circuit, except two debug traces.
- plen is never read as a value: all 11 sites are
  `(plen != mlen)` (6 reads) or `(plen >= 240)` under `plit==3`
  (3 reads inside the cn_max arms). mlen has no post-write mutation
  anywhere (writes only at parse takes and synthetic tk), so
  `plen != mlen` is a write-time class. plit has no post-write
  mutation either; litrun is the only post-split-mutated field
  (split trims `litrun -=`, sea rollback assigns it,
  mt_nonfirst `litrun[0] += 1`).

Site counts (field accesses, tip numbering): litrun 120, mlen 135,
dist 42, is_new 104, slot 20, plit 28, plen 11, pisn 10 = 470
(includes 2 non-token `out[n].dist` in the u2 finder, untouched).
Hot/cold split: parse inner loops only write tokens (3 take blocks
x8 writes + 3 terminators x5) except p23 sea/takeend eval reads
(~100 sites, online parse only); the bulk is post-split —
h3_split 143, p23_takeend_eval 85, build emit 38, spend_cuts 31,
sea_eval 21, probes/h3_multi ~50, wa/synthetic/G1 cold ~30.
Lifetimes (RAM2 slice-4 audit re-verified): every field is live
post-split somewhere — split and spend_cuts read prov of token i+1,
toks0 restores feed re-splits (I1/conversion-invalid), memo
pre/post copies are compared with memcmp and restored with memcpy.
No field can be dropped; the parse-local-side-array idea fails for
toks0 because restores re-run split/sea evals that read
plit/plen/pisn.

## Layout chosen — 16B exact, no escape, no side arrays

Two u64, no padding (memcpy/memcmp over token arrays stay exact):

- w0: litrun[30:0] | mlen[61:31] | slot[63:62]
- w1: dist[29:0] | plit[60:30] | provenc[62:61] | is_new[63]

provenc folds (have, pisn, plen_ne): 0=none, 1=have-only,
2=both&plen==mlen, 3=both&plen!=mlen. The tip `plit==0xFFFFFFFF`
sentinel is provenc==0. plen>=240 is stored in plit bit 30 and read
only when plit==3 (the only read shape); see caveat below.

Total: 31+31+2 + 30+31+2+1 = 128 bits, exact for every legal input
except the one documented alias. All token arrays (toks presize and
grown, toks0, spendfix nx, memo pre/post, post_c, snap w, pin cur,
wa_best, toks_bak, stack tk[]) keep working through the same type,
because every copy/restore/compare site is size-driven
(`n * sizeof *toks`) and writers now initialise both words
(`tk_init` at the 3 take blocks, 3 terminators, synthetic tk and
the f1 leg; terminators previously left plit/plen/pisn unwritten,
now provenc=0 — never read, verified by gates). Accessor inlines
`tk_litrun/tk_mlen/tk_dist/tk_slot/tk_is_new/tk_plit/tk_have/
tk_pisn/tk_plen_ne/tk_plen_ge240` + setters; 468 token access sites
rewritten (444 insertions / 414 deletions, one file), compiler
caught any missed site (fields no longer exist).

8B+escape rejected on bytes x churn: litrun/mlen >65535 occur in the
matrix (2,219 / 5,675 tokens; a single incomp64 token has litrun
67.1M), so escapes fire on the biggest cells; plit+prov+slot+is_new
still need side state (>=4B/token effective), every memcpy/restore
site (~15) must copy side arrays in lockstep, and the h3_split memo
memcmp on the 8B main alone can false-hit when tokens differ only
in overflow values. 16B halves every token array with zero side
state and no copy-site churn.

Caveat (plen>=240 borrow): genuine `plit == 0x40000003` (needs a
>1GiB litrun at first hit) reads back as plit==3 with ge240 set, so
the prospective cn_max arm could price that one token differently.
Unreachable at <=64MiB corpora scale (plit <= 9.96M measured; the
alias needs litrun > 1GiB) and unreachable in the 2GiB-cap shape
unless a >1GiB first-hit litrun lands exactly on 2^30+3. Documented
here and in the struct comment; all gates below pass.

## Gates (final WT binary vs tip 262d8e6e8)

(a) Byte-identity: PASS — census small 2068/2068 + big 120/120 +
real 28/28 = 2216, plus p27 part 48 (whole 36 + FORCE=1 12 over
dense/incomp/periodic/text x 4/16/64MiB), plus 96 boundary-corpora
cells (litrun/mlen 65534..65537/131071..131073/262144, dist
4095/4096/4097, 65535/65536/65537, 1048575/1048576/1048577, each
x e01/e05/e09 + FORCE e05). Total gate cells 2264 (+96 boundary).

(b) MT workers: PASS — 16MiB x {words,dense,mixed,incomp} x
{e01,e05,e09} at workers 1/2/4/8 identical to tip, 48/48.

(c) `make test`: PASS (ROOT-TEST-GREEN). ASan+UBSan subset:
52 cells clean (census kinds at 1MiB x e01/e05/e09, FORCE=1 and
MT_DISABLE dense/mixed 4MiB, boundary files).

(d) Perf (ABBA alternating, load ~7.3; neg time-delta = faster):

| cell | enc time delta | verdict |
|---|---|---|
| dense16 e05 ST (sets5 rerun) | -3.75% | pass |
| dense16 e09 ST | -2.94% | pass |
| text16 e05 ST | -1.51% | pass |
| text16 e09 ST | -2.80% | pass |
| periodic16 e05 ST | +0.15% | pass (>= -2% thr) |
| incomp16 e05 ST | -0.13% | pass |
| text64 e05 MT | +0.05% | pass |
| dense64 e05 MT | -3.35% | pass |
| periodic64 e05 MT | +3.12% first sample, -5.49% (sets6 rerun, sets overlapped) | pass |

Decode untouched (only lzmesh_enc.c changed); decode medians are
noise-level on every cell (dense16 dec read +10.5% on the first
sample, -2.2% on the sets5 rerun). Guardrails ST >=-2%, MT >=-3%,
dec >=-1% throughput: PASS within load noise.

(e) Requested-HWM 60-cell matrix: PASS, 60/60 cells after < before,
0 violations (tracked builds; tip periodic64 whole e05 reproduces
RAM3's 329.5MiB exactly, harness fidelity anchor).

Key 64MiB cells (requested MiB, simultaneous-live peak):

| cell (64MiB e05) | tip | new | delta |
|---|---|---|---|
| periodic whole | 329.5 | 201.3 | -128.3 |
| dense whole | 901.2 | 515.5 | -385.8 |
| text whole | 339.7 | 211.4 | -128.3 |
| incomp whole | 457.9 | 329.7 | -128.3 |
| periodic MT | 177.3 | 143.3 | -34.0 |
| dense MT | 312.2 | 221.1 | -91.1 |
| text MT | 230.5 | 183.1 | -47.5 |
| incomp MT | 214.6 | 172.9 | -41.7 |

Dense whole saves more than the presize halving because grown toks
and toks0 are simultaneously live at the e05 peak (513.0->256.5 and
258.5->129.3MiB); spendfix nx halves the same way (513MiB dense
class). Remaining 64MiB-whole residents: toks presize now
128.3MiB (size/8 entries; RAM3 slice-A tradeoff unchanged), vis
64MiB (bit-pack rejected on perf in RAM3), l5vis 8MiB.

Notes: OOM-only divergences unchanged in kind from RAM2/RAM3
(alloc-size failures decline where the smaller record succeeds;
confined to allocation failure). No API, windowing/S5, parse
decision, or decoder changes — parse decisions and output bytes
identical by construction (accessor values proven equal above) and
by gate. Scratch evidence in `.ram/` (untracked): range sweep,
census/HWM outputs (hwm4-tip, hwm4-new), boundary corpora in
TMPDIR, ABBA logs in session output.

RAM4DONE layout=16B sites=468 byteident=2264 perf=pass hwm64wholeE05=201.3/515.5MiB
