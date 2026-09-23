# GAPLOG-u2 — dec-u2-RETRY2 (COMP check chain C7..C21 + order/precedence)

Owner: u2. Sources: SPECFINAL.md S2/S3/S4/S6/S7 + App A P-D3 + App C
+ App D, lzmesh.h, DECISIONS.md, skeleton, GAPLOG-u1. No other reads.

## Implemented (TODO-u2 slot only; u1/u3 untouched)
- Reject path: 0-only (S4.5). Predicates return LZ_U2_OK(0) /
  LZ_U2_REJECT(1); end checks return failing gate code 17..21
  (diagnostic, all map to decoder ret 0).
- Header gates (run BEFORE any replay of the block; only these leave
  dst untouched per App C): block_len fo+10 (C7 support);
  modes_ok (reserved 3-7 reject S7.2, hi-bits>=12 ignored, count0-RAW
  S2.6); ib_ok 1..23 (S3.3/S7.1, over-long ACCEPT by omission);
  region_ok strict > (S3.3.b, equality rejects); starts_ok all-8 <=
  payload incl unused lanes (S3.3.d); bitmap_ok nonzero (S3.8);
  meta_val_ok <=7 (S3.8); maxlen_ok 10/5 (S3.7); kraft1024_ok ==1024
  both levels + kraft16_ok ==0x10000 table form (S3.7/S3.8).
- Replay gates: first_lit_ok (S4.1.b first-block lit0 rejects);
  c16_ok + c14_ok order-point forwards (fail -> reject before copy /
  before C13); lit_room_ok mid-loop C18-tight BEFORE lit copy (no
  speculative bytes, R-014); c13_ok post-literal strict d==0||d>w
  with w cumulative across blocks (S4.2/S4.3/S6.3); match_take
  term-clamp MATCH overhang to ds any amount (S4.4); end_checks
  C17..C21 numeric order after full replay (S4.3).
- E1-model order contract documented in code for u3's loop; C15 has
  no predicate (collapses into C18 per S4.3).
- Non-static lz_u2_* by design: intra-TU API for u3 (same file),
  avoids unused-static -Wall warnings while u3 pending.

## Gaps / ambiguities (implementer choice + needed vector)
- G1 C8..C12 numbering: spec pins C6/C7 + C13..C21 only; C8..C12
  meanings inferred (modes / count0 / lane / Kraft / bitmap). Need
  battery gate-name pin; rename if mismatched.
- G2 C7 split (extends u1-G4): u2 provides extent fo+10 only;
  enforcement stays in u1 walk + S4.8 ignore-post-END. Need C7-tail
  forge + over-read probe.
- G3 m1..m4 -> substream map: cnt[0..3] align with pack order;
  fetch order (S3.1 lits/toks/lens/dists) vs footer order (S2.5
  toks/lens/lits/dists) differ. u3 must map. Need modes-[1,1,1,0]
  assignment vector (fresh-22 pair S3.13).
- G4 end-check relative order open (R-116): numeric C17..C21 chosen.
  Need dual-fault order vectors.
- G5 C18 scope: end form lit_used!=lit_count + mid-loop room-tight
  before copy. Lit-underuse routing + C15-collapse shape unprobed.
  Need LIT-overhang vs leftover matrix.
- G6 C21 = wblk!=ds after replay (short-remainder in practice; over-ds
  unreachable via MATCH clamp + C18-tight LIT). Need remainder vector.
- G7 C14-vs-match-C16 order unresolved (R-015): E1 (C14 first) chosen.
  Gate on dst-prefix vectors, not order asserts.
- G8 Kraft dual forms (1024 level-sum vs 0x10000 fixed-point): both
  predicates provided; accumulation point is u3's. Need Kraft-over
  2nd-header vector (S3.6).
- G9 meta max 7 (S3.8) vs meta maxlen 5 (S3.7) tension: separate
  predicates (value cap vs table cap). Need ruling vector.
- G10 decoder min-len2 (S3.9.b/S7.3): no predicate; decoder accepts
  per no-floor rule. Need len<2 decode vector.
- G11 token sel 5..7 legality: unspecified; no reject (only rep3
  accept pinned P-D9). Need sel5/6/7 forge.
- G12 starts/region/ib field widths unpinned: u32 assumed. Need
  lane-header layout pin (S3.3/App D silent).
- G13 first-block lit0: "lit" read as first token's lit field. Need
  lit0-first-block vector (S4.1.b).
- G14 C13 w cumulative across blocks (S4.2 cross-block window):
  assumed; single-block identical. Need cross-block d>wblk-but-<wtot
  vector.
- G15 no runtime order enforcement: contract is comments + greppable
  predicates; u3 integration must follow E1 order. Need integration
  review once u3 lands.

## Compile
- cc -std=c11 -Wall -Wextra -c tmp/impldec/lzmesh_dec.c
  -I tmp/portrepo/include: OK, zero warnings (this run). .o removed.
