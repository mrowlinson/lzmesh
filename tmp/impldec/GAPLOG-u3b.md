# GAPLOG-u3b — dec-u3-RACER-B (lanes/suffix + Huffman + match copy + COMP wire)

Owner: u3b. Sources: SPECFINAL.md S1-S7 + App A-E, lzmesh.h, DECISIONS.md,
lzmesh_dec.c (u1/u2 sections), GAPLOG-u1, GAPLOG-u2. No other reads.
RACE: TODO-u3 marker PRESENT on read -> implemented (this file logs it).

## Implemented (TODO-u3 slot + lzmesh_decode COMP branch only; u1/u2 untouched)
- Footer parse: five u16 LE modes,tok,len,lit,dist (S2.5); header gates
  via u2 (modes_ok: reserved 3-7 reject, count0-RAW, hi-bits ignored).
- REPEAT-lit ceiling: lit mode REPEAT + count>62880 rejects (S4.2 exact
  boundary 62880 ACCEPT / 62881 REJECT).
- Recents: init {1,1,1,1} in lzmesh_decode, MTF push per match token,
  threaded across blocks; RAW path leaves untouched (carry + save/restore
  S3.12 trivially satisfied).
- Distance: lz_u3_dist = (8<<sb)+low3+8*suffix-7 in u32, (8<<sb)==0 for
  sb>=29 via unsigned wrap (S3.11/S6.3). Non-static (u2 precedent): no
  caller until suffix fetch lands.
- Match copy: bytewise-forward loop, overlap- and d==1-correct (S4.4);
  dual-path split deferred as PERF-only.
- E1 replay loop in u2 order: first_lit -> lit-len C16 -> lit-copy
  (C18-tight pre-check, no speculative bytes) -> C14 -> C13 strict on
  w_tot+wblk -> match-len C16 -> match-copy via match_take term-clamp ->
  end checks C17..C21; sel parsed (lit<<6)|(sel<<3)|len (S3.9).
- COMP wire in lzmesh_decode: C2-C6 framing gates (mirror of sizer),
  block truncation -> 0, recents threaded, is_first_block = (pos==0),
  silent cap-prefix (return dst_capacity, end checks skipped, S4.5),
  reject -> 0. RAW/END/cap-stop paths byte-untouched.
- Fail-closed: every GAP-blocked stage returns reject, never a guess.

## Choices (implementer decision + needed vector)
- G-u3-1 MTF update = push resolved d to front every match token. Need
  rep-token recents trace (REP-coded rotation vs push).
- G-u3-2 cnt/mode pack order == footer order (tok,len,lit,dist); ss index
  same. Alt: fetch order (lit,tok,len,dist). Need modes-[1,1,1,0]
  assignment vector (fresh-22 pair S3.13; extends u2-G3).
- G-u3-3 sel3 (rep3 dead-but-legal P-D9) resolves recent[3]. Need rep3
  forge with distinct recents.
- G-u3-4 sel 5..7 reject (fail closed; spec silent, u2-G11). Need
  sel5/6/7 forge for accept-vs-reject ruling.
- G-u3-5 lit-stream overrun (run past lit count) routed to C18-class
  reject. Need LIT-overhang vs leftover matrix (extends u2-G5).
- G-u3-6 T62912/T62913 token ceiling (S4.2 F1 model) NOT implemented:
  scope ambiguous (tok count vs byte model). Need T-cap boundary vector.
- G-u3-7 scratch param still ignored (RAW needs none; COMP fetch GAP'd).
  Allocation strategy (malloc-per-call vs caller buffer use) deferred to
  fetch implementation. No new includes added (wall: TODO-u3 + stub only).
- G-u3-8 COMP truncation requires full blk bytes before decode (prefix
  can't beat truncation on COMP while fetch blocked). Revisit with fetch.

## Gaps (blocked: fail closed -> COMP always rejects today)
- GAP-u3-F1: substream payload layout in [bo,fo) unpinned (lane header
  widths/positions, ib/region/starts fields, substream boundaries;
  extends u2-G12). Need lane-header layout pin + [bo,fo) dissection.
- GAP-u3-H1: Huffman two-level bit layout (11x3b meta packing, bitmap
  lane0 position, packed-lengths/symbols round-robin order, S3.8) +
  table-build inputs (group->length mapping) unpinned. Need bit-level
  header dissection of one HUFFMAN substream.
- GAP-u3-L1: lit-run extension codec (S3.10 escapes 3/7|0x1f,
  ff+u32 rule, lit_run=lit-1 base, L195/258 step) algorithm unpinned.
  Need lenbytes worked example (token bytes + len bytes -> run).
- GAP-u3-L2: match-len codec (inline len-field base, escape chain,
  min-len2 floor S3.9.b/S7.3 decoder side) unpinned. Need len<2 + escape
  decode vectors.
- GAP-u3-D1: dist-symbol format (sb/low3 packing in dist stream) +
  suffix bit fetch (lane bitpos advance, batch-16 refill interaction
  S3.5/S6.1) unpinned. Consumes lz_u3_dist once known. Need dist-stream
  dissection incl sb0-advance (L0 0B / L1 offset 0) + wrap-concat round 2.
- GAP-u3-R1: R-011 sb0-HUFFMAN + unaligned-sb3 need H1 harness (spec OPEN).

## Compile + smoke (this run)
- cc -std=c11 -Wall -Wextra -c tmp/impldec/lzmesh_dec.c
  -I tmp/portrepo/include -o /dev/null: OK, zero warnings.
- Transient smoke (source+binary removed after run): rawA=1 byte=41
  sizer=1 (S1.7 vector intact), end=0, compZero=0 (fetch fail-closed),
  compBadMode=0 (m1=7 reserved gate), compTrunc=0,
  lz_u3_dist(29,7,0)=0 (S6.3 W29s0l7 d'0 class),
  lz_u3_dist(0,0,1)=9. No commits (lane rule).
