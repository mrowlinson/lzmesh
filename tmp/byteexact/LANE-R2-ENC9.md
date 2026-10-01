# LANE-R2-ENC9 (A4 DRAIN-FUSE: parse call-free except cold tail; duel-shave staged)

lane: r2-enc9 | base: lanes/lane-4 @401b06b2 (tip verified, drift reported §6)
branch: lanes/r2-enc9 | box: LOCAL only (counts/census/beds/bytes; NO timing)
TARGET: flagship enc L9/L5 (-66%~-79%) via MSH-shape volume rebuild.
style: terse, numbers-first. sizes/pins unchanged.

## 0. HEADLINE

- A4 DRAIN-FUSE: FILED to tmp/gate-queue/r2-enc9/ (Air timing + oracle gates
  owned by gate lane). Pure force-inline, 1 file +26/-9, zero behavior
  change by construction. Local: FULL/HOLD/FRESH 18800 cells DIV=0,
  smoke-12/12, units 1076/1076 PASS x {default,scalar}, build warn=0.
- Mechanism (nm+otool, linked -O2): u37_parse direct bl 22->1 (cold
  mf_head_eq tail only); 0 new outline syms, 6 gone; __text +11336B (+5.7%).
- Duel-fuse as first scoped is MOOT (compiler already inlined u37_best +
  all duel/score/win fns — measured, not assumed). A1 consumed: rep-win
  short-circuit prize VOID (<=0.72%); L9 score legs 0/0 noted-not-deleted
  (env path); compare-shave staged with Q=4 key + Q2 drill.

## 1. What was built (port/src/lzmesh_enc.c +26/-9, blob dff2f37b)

8 annotations to `static inline __attribute__((always_inline))`, no logic
touch: p3_scalar_on (x3 in parse via extend) / yf_svisg_on fwd+def (x2 via
slot_best YF gate) / i4_flush (x5 via k2_drain loop) / i5_tr_parse+i5_tr
(x6, executed per store; cold fprintf stays outline) / i5_span (x7,
de-outlined after catchup fuse; sole caller) / i5_catchup (x2 + x1 in
t4_drain) / t4_drain (x3: L9 peek/skip/take drains). Audit: no recursion,
no address-taking, all static single-TU, #ifdef shapes intact (scalar
path verified by rebuild). Transitive closure already inline below the
roots (span/s2_mx_link/i4_windows/g6_store/u2 had no outline syms).

## 2. Mechanism (own nm/otool on linked port_cli, no reference contact)

- Base parse census (direct bl): i5_tr x6 / i4_flush x5 / t4_drain x3 /
  p3_scalar_on x3 / yf_svisg_on x2 / i5_catchup x2 / mf_head_eq x1 = 22.
  (External stubs separate: getenv x75/atoi x42/atol x24 cold arms from
  already-inlined gates + fprintf x28 trace + calloc/free/realloc init/OOM.)
- After A4: direct bl = 1 (mf_head_eq cold tail). Static syms: 0 new, 6
  gone (i4_flush/i5_catchup/i5_tr/p3_scalar_on/t4_drain/yf_svisg_on).
  Mid-step catch: catchup fuse de-outlined i5_span x7 (compiler budget);
  fixed by fusing span too (span outline 0 after).
- __text 199868->211204 (+11336B +5.7%; v1 without span was +11672:
  fusing span REMOVED its outline+call overhead, -336B). P29-scale (+16KB
  precedent); L0 layout watch carried to gate ask.
- MSH delta taken (HINT-P23-DIRTY-SEARCH V2/V4): hot legs call-free +
  tag-gate probes (P29) + now drain/store-gate fusion; MSH 0-calls shape
  holds on every executed parse path.

## 3. Byte prescreen (LOCAL; gate lane re-gates on Air vs oracle)

Script tmp/r2enc9/prescreen_full.py (reuses battery.py corpus_for_seed;
variant-vs-base rc+bytes over FULL/HOLD/FRESH inputs, 8 jobs):
- FULL(17/0) 12784: DIV=0 (116s) | HOLD(4/17) 3008: DIV=0 | FRESH(4/21)
  3008: DIV=0. Total 18800 cells, variant==base ==> oracle NEW=0/FIXED=0
  trivially. Summaries + (empty) div.tsv in tmp/r2enc9/pre-{full,hold,fresh}/.
- smoke-12/12 base-ident (3 corpus x 4 sels, rc+bytes) | e09 text RT-OK.
- units default: 1076 PASS 0 FAIL (3 xfail=2 pre-existing, fail=0).
  units scalar (clean rebuild -DLZMESH_SCALAR=1): 1076 PASS 0 FAIL —
  9 CLI-edge skips closed by building scalar port_cli (m19 16/16).
  Tree restored to default A4 after (rebuild cmp-identical to filed cli).
- builds rc=0 warn=0 (default; scalar rebuild warn-clean too).

## 4. Mailbox (Q/A 1/2 + carry; NEEDS honored)

- Q1 (duel-leg prize census) -> A1 CONSUMED (§5). Q2 (shave-key drill:
  strict-h positions + hash-win len/dist joint + m=58059) OPEN at file
  time (routed on arrival; non-blocking — A4 stands alone).
- A1 verdicts banked: hash@+1 wins 12.9-16.5% of duels, rep legs
  <=0.72%, stays 83-86%; blowout (margin>4) 59-71% of hash wins;
  +1 hash queries never skip (pre-probed), +2 probe skips iff +1 wins
  (exact), L9 peek-stores outcome-gated; L9 u3_score legs 0/0 all bands
  (P22 reconfirmed); L9 +2 predicate = j3_p2_win shared (M4 gates).
- N1 honored (FULL gate: local DIV=0 + gate-queue filing for Air FULL);
  N2 honored (no PMU/timing here; Air medians adjudicate).
- Re-checked answers/ through finalize (Q/A 1/2 closed, 2nd non-blocking).

## 5. Kills + close-pointers (first-hand + A1 triangulation)

- KILLED (prize): rep-win query short-circuit — rep legs win <=0.72% of
  duels (A1), so skipping the +1 hash query on rep wins saves ~0.5% of
  queries. NOT built. Hash query is 100%-of-duels volume but stays need
  it (83-86%) — no skip, only cheaper math.
- NOTED-NOT-DELETED: L9 u3_score rep/hash legs 0/0 all bands — env-path
  (m4_on default), not structural death; P30 chain-delete standard
  (structural + FULL verify-0) not met. Do not delete without that bar.
- STAGED (next step): exact-decision compare-shave keyed at Q=4 quantum
  (one length-byte; covers 59-71% of hash wins per A1 margins) with
  rest-duel fallback + strict-h cover (Q2 positions) + m=58059
  boundary-shape safety. Design + FULL gate required; no heuristic.
- Do-NOTs respected (all bedded dead, never re-bedded): PEEK/SPAN/
  LAZYPRE store diets (P25-P28); runskip T-ladder to T4096; 7B-only
  narrow-peek; g6big/skipback; chain beds (deleted); guard removal;
  flood trims; input-gated carve-outs over killed predicates.

## 6. Base + drift note

Base lanes/lane-4 @401b06b2 verified (worktree HEAD == 401b06b2ee6b0bcc,
enc.md5 ea439a15, enc-sha16 17b62bddeb301b56 = P30 ship). MAIN checkout
drift (left untouched per brief; worktree cut from COMMIT): staged
deletions of P21/P22/P25-P30 evidence + staged port/ REGRESSION
(enc.c 3555d5b1->6530066f reverses P29 A1+A2+A3 + P30 chain-delete;
README folded back to P23 numbers md5 437e7f7d). Parent: main needs
`git reset` triage at land (out of lane scope).

## 7. Files (this branch; local-only, never push)

- port/src/lzmesh_enc.c (+26/-9, enc-sha16 da20715725bf1283).
- tmp/byteexact/LANE-R2-ENC9.md (this file).
- tmp/r2enc9/prescreen_full.py + pre-{full,hold,fresh}/{summary.json,div.tsv}
  (binaries base_cli/a4_cli/*.o NOT committed — gate rebuilds from source).
- tmp/gate-queue/r2-enc9/VARIANT-A4.md (gate ask + hashes + recipe).
- Mailbox Q1/Q2 + PARTIAL-r2-enc9 live in main tmp/ (parent force-adds).

## 8. Repro (local)

base: `git show HEAD:port/src/lzmesh_enc.c` (= P30 ship). variant: this
branch tip. `make -C port port_cli` (warn=0) then
`python3 tmp/r2enc9/prescreen_full.py --base <base_cli> --new <a4_cli>
--seeds 17 --seed-offset 0 --selectors e00,e01,e05,e09 --jobs 8
--out /tmp/pre` ==> cells 12784 div 0. nm/otool recipe in §2 (linked
port_cli keeps static syms; parse range by label bounds).

## 9. APPLIED-HINTS

- HINT-P23-DIRTY-SEARCH V2/V4 (MSH call-free legs + disjoint bands).
- HINT-P22-PMU (call/branch/load whales; lazy 1/5 uops).
- HINT-P30-CHAINADJUD sec2 (boundary matrix; shave must respect it).
- ANSWER-r2enc9-1 (duel census/margins/short-circuit; §4-5).
- LANE-P29-MF + LANE-P30-CHAIN (A1+A2+A3 + chain-delete priors; P29 nm
  method reused) + LANE-P26/27/28-PARENTs (kill register).
