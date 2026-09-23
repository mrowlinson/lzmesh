# GAPLOG-u34 — packer-core HUFFMAN-CORE (u35-lift + u4-audit + u33-verify)

Owner: enc-u34. Scope: general HUF emission beyond u35 L1-only.
Wall: sibling ONLY. Reads: GAPLOG-pack9 + SPECFINAL-v2
§5.5/§5.6/§3.12/S3.7/S3.8/S3.3 + SPECAMEND-R1 (corrected rules
applied) + Q11-ANSWERS (HUF goldens) + lzmesh_enc.c (throwaway-first).
FORBIDDEN: LZMESH/, evidence, ALL other lanes/rounds/pins, oracle-rig
runs (filed bytes ONLY). No commits. Encodes spent: 0.

## FLUSH0 — open (plan + baseline)

Baseline (pack9 13/13 IDENT): u33 SHAPE-E5 (E5 80B) + u35 SHAPE-H1
(h1 402B). u34 task order: (1) U4-AUDIT, (2) U35-LIFT
(B-TAB-decline → meta-degenerate-decline → n≤4096 → L1-only),
(3) U33-VERIFY (L5/L9 + hb-dual analog), (4) VERDICT.

Spec anchors (read, this run): S3.3 L223-244 (lane framing/index),
S3.7 L272-283 (PM + quantum + Kraft-exact, canon LSB-first),
S3.8 L285-302 (2-level headers, meta-degenerate → two 1-bit codes,
Kraft 1024 both levels), S3.12 L367-373 (recents), S5.5 L569-581
(rollback bits>=8n), S5.6 L583-598 (RULE-PAD1 + RULE-PADHI B-TAB +
U3/GATE open: L00-path XOR distc=0 unresolved).
Amends applied: lit_run=lit (total=1+sum lit+sum ml); u32 REST
(value=escape+u32).
Q11 goldens on file: h1/h2 (SHUF7/1234, n510, 402/400B, tc1 lc5),
i1/i2/l1 table-heads + len44 pack6d note (heads: h1/i2 share 13B,
i1/l1 share 15B, k1/k2 c0-heads); j-ladder n255..2040 all HUF;
l2 RAW n+6.

## FLUSH1 — Task-1 U4-AUDIT DONE (exact, true-freq)

Throwaway HUF decoder (hufdec.py, S3.3/S3.8 + u35_emit order,
allow-listed only): 8/8 tc=1 clean lit-HUF goldens decoded
(h1/h2/i1/i2/j1/j3/k3/l1). h1 cross-checks vs GAPLOG-pack9 EXACT:
lanes [54,45,46,45,45,45,45,45], meta [2,0,0,0,0,2,1],
bm 0x3F, used 48, totbits 2927, pads all 0. Re-encode via LANDED
u35: 6/8 IDENT zero-change (h1/i1/i2/j1/k3/l1); h2/j3 want=0
(cert, see FLUSH2). Decoder verified end-to-end by IDENTs.

Tie enumeration (audit_exact, TRUE freqs, maxlen 10, nsym 256):
h1/h2/j1/j3 ndif=18, k3 ndif=24, i1/i2/l1 ndif=0. Class: ONE —
equal-weight sibling groups (h1: 6 syms @f20 vs 12 syms @f10:
120==120; k3: 8 @f14 vs 16 @f7: 112==112). pack1 assigns uniform
len (all-5 / all-6); u4 splits (4/6, 5/7). ALL 8 vectors: both
solvers ok=1, Kraft-exact, EQUAL cost (h1 2790/2790, k3
3024/3024, i1 2684/2684) -> both optimal, multiset differs on
ties. Oracle=pack1 on ties PROVEN (IDENT re-encodes on tie
vectors h1/j1/k3). 18-DIF count reproduced exactly (pack9: 18).
Ruling: u4 tie-break (package-first merge + per-level 2n-2 cap)
is solver deviation — spec-valid PM (S3.7 silent on ties) but
NOT byte-identical. Root delta vs pack1: (a) mid-level cap
truncation (u4 drops at deep levels, pack1 keeps all to final
take), (b) package-vs-singleton tie order (u4 package-first,
pack1 leaflex), (c) final take order. Uniform-tie case (i1/l1
44x11): ndif 0 (agree).
Caller audit: ZERO callers of u4_build / u4_huff_bits /
u4_meta_single_lens in lzmesh_enc.c (defs only). All HUF byte
paths (u33 lit-est, u35) pack1-only already. Shipped impact:
NONE. Rule stands: never u4 for HUF bytes. (Future: port
exact-tie rule into u4_pm_pass or delete dead code — merge call,
not u34.)
Synthetic probe (probe_u4audit V1-V6): V1 h1-meta mfreq==golden
both solvers (ndif 0); uniform/skew/dyadic all ndif 0 — tie
split needs the equal-weight-group structure, noted.

## FLUSH2 — Task-2 lift-0 CERT-COMP DONE (8/8 IDENT, landed)

Finding: landed u35 cert declined h2/j3 (want=0) although oracle
filed tc=1 (zero takes). Mirror-diag: leg1 (no repeated TRIPLE)
fails — h2 has 2 triples, j3 has 32 — leg2 passes. Maxext probe:
ALL 34 triples maxext=3 exactly (zero quads). Theory: no quad
-> max ml<=3 < 4 <= L1 fresh floor (pack9 claim, in-enc) ->
no-take; recents stay {1,1,1,1} (S3.12) so rep leg unchanged.
Fix (throwaway-first): proto no_triple->no_quad (3-line), sweep
8/8 IDENT warning-free; landed IDENTICAL (diff-clean), resweep
8/8 IDENT on landed code, pack1_selftest 0 fails. h2 400B + j3
1449B new IDENTs (j3 = largest filed HUF, n2040).
Soundness debt (Q17-pin requested): floor>=4 rests on pack9
claim; 34 untaken triples consistent but hash-miss alternative
open (S5.7/S5.8 walled). Worst case = valid-but-nonidentical
bytes (single-token HUF always decodes). Q17: VIS-triple probe
(ml=3 at hash-hit head) to pin floor 3-vs-4.

## FLUSH3 — Task-2 lifts 1+2: B-TAB HOLD + META HOLD (uncovered)

Corpus extended: 6 multi-token lit-substreams decoded (h3/i3/i4/
j2/k1/k2, lanes=lit-only since only m1==2; tok/len stored, dc=0)
+ verified pack1(freq)==transmitted EXACT 6/6 (0 DIFs). Totals:
14/14 HUF headers verified, oracle=pack1 on 14 multisets
(skewed i3/i4, small-alpha k1 u8 / k2 u16 included); u4-tie
class confirmed on h3/j2 (ndif 18, equal-weight groups).
B-TAB: index scan ALL 17 COMP goldens — ZERO lanes with L in
{7,9,10} (min nonzero 21B); decoded pads 112/112 lanes P=0;
listedness absent under EVERY lastL interpretation (lane-bytes
min 23; code-lens {3..6}; vals {0,3,4,5,6}). Emit values +
lastL semantics + L00 path ALL unprovable in-wall. HOLD (decline
is safe: fallback handles; lifting unproven risks bytes).
Q17-ask: small-HUF oracle bytes incl. a B-TAB-listed lane +
L00-path discriminator (U3) + lastL definition (parent-side).
META-DEGENERATE: 14/14 metas nz>=2 (min k1 nz=2: {0,3});
E-B6 uncovered. Shape spec'd (S3.8 two 1-bit codes) but dummy
pick (lowest-unused) unpinned — changes 3b of meta field.
HOLD (same safe-decline logic). Q17-ask: degenerate-meta
oracle bytes (pin dummy pick + shape).

## FLUSH4 — Task-2 lift-3 NCAP DONE (4096 -> 65536, landed)

Design: quad cert O(n^2) -> O(n log n) via qsort 4-grams +
adjacent-dup scan (4(n-3)B carve at scratch base, n<=65536 ->
<=256KB << E01 1372044). NULL scratch keeps SAME cap via O(n^2)
(same predicate -> NULL==explicit, S1.6-safe). Stable ABI: old
want/emit names wrap NULL; dispatch (want_comp/encode) calls new
_want/_emit_scratch. u35_cert_scratch_u32 size fn (u4 carve
precedent). Throwaway-first: proto 8/8 IDENT dual-path; landed
diff-identical.
Proofs (landed): 8/8 filed IDENT both paths; 400 fuzz dual-agree
(0 mismatch); 4 big accepts (6024/20000/45000/63000, all >4096)
dual-agree + valid framing + decoder round-trip OK 4/4;
pack1_selftest 0 fails. Speed: 63K cert 5.56s -> 0.02s (272x).
Feasibility note (parent-side): quad-free + compressible inputs
need alpha >= ~200 at 63K (birthday vs entropy frontier:
uniform u100 to ~20K, u150 to ~45K, u200 at 63K ratio 0.964);
incompressible (u255) correctly declines via kept-gate. n>2040
byte-identity vs oracle unproven (no filed goldens) — validity
proven, identity open (Q17-optional: large-HUF oracle bytes).

## FLUSH5 — Task-2 lift-4 L1-only HOLD + Task-3 U33-VERIFY DONE

L1-only HOLD (double-grounded): (1) in-enc floors (u3 L420-431):
L5/L9 fresh=3 rep=2 vs L1 fresh=6 rep=2 — triples take at L5/L9,
quad-cert unsound there. Sound L5/L9 no-take cert needs triple+
rep-2-run + lazy + dual-hash/small-table VIS model (S5.7/S5.8
walled) — infeasible in-wall. (2) ZERO filed L5/L9 goldens (Q11
= L1, proven: L1-only arm IDENTs 8/8) — unprovable even if
built. Inference: L5/L9 single-token no-take class likely tiny
(floors 3/2); real L5/L9 HUF work = multi-token (match parsing,
out of scope). Q17-ask: h1-input oracle bytes at L5/L9 + any
L5/L9 no-take HUF vector. Note: L1 fresh=6 means no-6gram would
suffice L1-fresh (quad-cert conservative) — future work, no
covering demand now.
U33-VERIFY: hb-dual analog vs u12_slots_clean element-by-element
FAITHFUL (bigL {7,5}, dual-hb shape, hb range, L1 h1-only
query+insert, dead-query, insert guards, h3 small-table L!=1,
G6 loadability — all match; sole delta i!=0 -> i>S2 = pack9
e5-PROVEN last-writer fix, reduces to u12 rule at S2=0).
Consts U33_C1/C2/C3 == U2_C1/C2/C3 exact, hash formulas
identical. e5 input reconstructed from GAPLOG-pack9 text
(01..07 x10 ++ 01..2C x10; x-checked d7/ml70, B-extend, t1
lits, d44/ml396): u33 fires L1/5/9, 80B, ALL filed params match
(bo64 fo69 modes0008 tc2 lc8 litc44 dc2 END), L1==L5==L9 bytes.
Oracle-identity at L5/L9 uncovered (Q11 has no e5-class; Q15
walled) -> Q17-ask: e5-input oracle bytes at L5/L9 + non-e5
dense-VIS proof case (match-region inserts assumption).

## VERDICT-line (u34)

- Lifts: CERT-COMP DONE (8/8 IDENT, landed); B-TAB HOLD
  (0/17 listed lanes, 112/112 pads 0); META HOLD (14/14 nz>=2);
  NCAP DONE (64K, O(n log n), landed, 4/4 big validity);
  L1-only HOLD (floors 3/2 + zero goldens).
- U4-audit DONE: one tie class (equal-weight groups), oracle=
  pack1 (IDENT-proven), u4 spec-valid but byte-deviant, zero
  callers, no shipped impact.
- U33-verify DONE: analog faithful, e5 self-consistent
  (filed-param match), L5/L9 oracle-identity open.
- Q17 NEEDED (5 asks): VIS-triple floor pin; B-TAB listed-lane
  bytes + L00 discriminator + lastL def; degenerate-meta bytes;
  L5/L9 h1-class bytes; e5 L5/L9 bytes + dense-VIS case.
  Optional: large-HUF (>2040) oracle bytes.
- Enc-merge-ready? YES for landed parts (CERT-COMP + NCAP):
  warning-free, 8/8 IDENT, fuzz + big + selftest green, stable
  ABI (wrappers), no commits per brief. HOLDS are safe-declines
  (fallback handles); Q17 unblocks them + floor pin.
- Runners (throwaway, tmp/u34/): hufdec.py, idxscan.py,
  certdiag.py, probe_u4audit, audit_exact, reenc, litcheck,
  ncapcheck, bigmak.py, bigcheck, bigndec.py, e5mak.py, e5probe,
  selftest. Enc edits: u35 quad-cert + NCAP/scratch (landed).
  No commits. 0 encodes.
