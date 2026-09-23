# GAPLOG-u10 — L0 run-shape COMP extender (E-B2-general remainder)

Owner: enc-u10. Scope: `lzmesh_enc.c` u10 L0 section + want_comp/seam
dispatch + this log. No other files. No commits.
Sources read: SPECFINAL-v2.md (S1-S7 + App A-E), AMENDLOG.md,
APPENDIX-E-AMEND2.md, `portrepo/include/lzmesh.h`,
`portrepo/DECISIONS.md` (MERGE-M1..M8), `implenc/lzmesh_enc.c`
(full, 1402 lines), GAPLOG-u9/u11, COMP-VERIFY.md, OPEN-FIXES.md
(E-B2 item). No search. No port src. No evidence.
Prior u10 attempt storm-killed pre-flush (no GAPLOG-u10.md found);
fresh start, u9/u11 landed work kept as-is.

## Task 1 — reads + v2 rules (FLUSHED)

- Target: E-B2-general remainder = 16 e00 L0 runs + 4 non-run
  compressible (COMP-VERIFY §5, OPEN-FIXES #3). Non-runs need
  scheduler + R-100 general fo + R-002 F5 + Huffman packer (out
  of scope); L0 run shape is the implementable class.
- S5.7c L0 row: no match finding, tc1 dc0 litc==dec.
- S3.13 canonical: E00 'A'22 COMP (tok 0xC0). 0xC0 = lit3/sel0/
  len0 (rep0, len_short 0 -> mc0 -> ml2 per Q6/Q16).
- L0 run-n derivation (all-equal byte B, level 0, single block):
  lit[B]/cn/REPEAT (all-equal any n, S5.5 order), tok[0xC0]/c1/
  REPEAT, len escape c1-REPEAT (extra=n-4<=254) or c5-RAW
  (n>=259), dist/c0/RAW (S2.6). Footer counts tok1/lenB/litN/
  dist0; modes pack (1,m,1,0).
- extra=n-4 FORCED by end gates: consumed lits = 1+lit_run must
  equal litc=n (C18 exact, Q14) with lit_run=3+extra (Q5 lit
  escape); rep0 ml2 then overhangs by exactly 2 -> truncate to
  ds (Q14 match-over rule, S4.4 any-amount). C13: d=1<=w=n.
  C9/C10/C11/C12 all hold (1,1or5,n,0 <= ds; dist0<=tok1).
- Decision boundary (S5.3, no size compare): TIER-1 D=n>fo,
  TIER-2 outpos=fo+10<=n via existing lzmesh_u7_comp_keep
  (litc=n first=1 passes Q18). Falls out: n>=22 keep (fo12),
  n<=21 RAW — same 21/22 gate as u9 (P-E7), consistent with
  S3.13 E00-'A'22-COMP pin. E00-flip 120/121 = non-run family
  (scheduler work, not runs) — no conflict.
- Geometry mirrors u9: bo=9+1+1+lenB=fo, need=fo+10+1, payload
  fetch order lit,tok,len (U9-R1 CONFIRMED per MERGE-M7),
  footer LE (U9-R2), D=ds single-block (U9-R3). Shared
  assumptions, no new ones except U10-CNT below.
- U10-CNT (new, spec-forced): footer counts u16 -> litc=n caps
  L0 run COMP at n<=65535; larger runs stay RAW (S5.9.a valid
  non-parity). No budget-split (follows u9 precedent; multi-
  block L0 + non-run L0 = follow-up).
- L1/L5/L9 run path untouched (u9/u11 bytes frozen).

## Task 2 — L0 run COMP implement (FLUSHED)

- want_comp: `level==0` no longer blanket-0; L0 run branch =
  is_run + l0_layout + comp_keep(D=n, fo, fo+10, n, ds=n, bo,
  litc=n, first=1). Levels 1/5/9 path byte-identical (same
  calls, same args).
- Encode seam: want_comp!=0 -> level==0 ? l0_emit : run_emit.
  u9 call site preserved verbatim for non-L0.
- New u10 section: l0_layout (lenB/modes/bo/fo; rejects
  size<10 + size>65535 U10-CNT) + l0_emit (Q1 header +
  fetch-order payload + Q2 footer counts 1/lenB/n/0 + END,
  cap-checked, 0 iff short, never partial). tok via
  u4_token(3,0,0)=0xC0; len via len_escape_write(n-4);
  layout-invariant + comp_gates_ok belt-and-braces.
- Fwd decls added by u9 decls (C11). Doc comments on seam +
  want_comp updated (L0 live, U10-CNT noted).

## Task 3 — RAW fallthrough + fail-closed (FLUSHED)

- Kept RAW: non-runs all levels; runs n<=21 all levels
  (TIER-2 veto); L0 runs n>65535 (U10-CNT); n<=1/NULL/>MAX
  (existing guards); invalid levels (entry dispatch
  untouched). u1 RAW bytes untouched.
- Fail-closed: layout NULL/size guards; emit dst-NULL,
  layout, cap, gates, invariant, escape-len checks each
  return 0 emitting nothing; no statics, no scratch use,
  alias-safe (scan before writes).

## Task 4 — self-check COMP bytes + rate (FLUSHED)

- Throwaway probe (heredoc to /tmp, binary /tmp, both
  deleted; zero warnings): 159 checks, 0 fails.
- COMP-byte proof: L0 run22 'A' -> 23B `01 16 00 00 00 0c
  00 0c 00 41 c0 12 49 00 01 00 01 00 16 00 00 00 ff`
  (tok 0xC0 per S3.13, extra 18, litc 22, modes 0x49).
  run258 -> 23B extra 254; run259 -> 27B `ff ff 00 00 00`
  (Q5 254/255 step exact); run300/5000/65535 -> 27B modes
  0x09; 0x00/0xFF runs clean.
- E1 coherence parsed on every COMP emit: ds/bo/fo/need,
  tok 0xC0, extra==n-4, 1+lit_run==ds with ml2 overhang,
  footer 1/lenB/n/0, modes, END, TIER-1 + TIER-2.
- Boundary: run21/10/9/1 RAW all levels; non-run RAW;
  L0 run65536 RAW (U10-CNT); API edges frozen (enc0 ff,
  enc1 7B, invalid 0, bare 0, cap22->0 cap23->23,
  determinism + NULL==explicit).
- u9/u11 frozen: L1/L5/L9 run22 byte-identical to u11
  0x07 shape; all 36 non-L0 corpus COMPs re-verified.
- Mixed corpus (19 sizes x 4 levels + 8 seq): COMP_L0_new
  11 (all L0 runs 22..65535), COMP_old 36, RAW 33.
  Pre-u10 L0 COMP was 0 -> delta +11 cells on this
  corpus; maps to COMP-VERIFY's 16 e00-run residual
  (sizes >=22 now emit; <=21 stay RAW by gate).
- C7 caveat stands: probe = same-reading coherence, not
  oracle identity. Merge oracle cells decide (U9-R2/R3 +
  U10 extra/litc pin).

## Task 5 — compile (FLUSHED)

- `cc -std=c11 -Wall -Wextra -fsyntax-only` PASS exit 0
  zero warnings. `-c -o /dev/null` PASS exit 0 zero
  warnings. Probe link build also zero warnings. No
  scratch left, no commits.

## Remaining gaps + merge notes

- E-B2-general narrows to 4 non-run compressible cells
  (scheduler + R-100 general fo + R-002 F5 + Huffman
  lane/bit packer). L0-run + L1/L5/L9-run COMP now live.
- U10-CNT (n<=65535 u16 litc): spec-forced; Apple L0
  behavior above (multi-block/split) unprobed — RAW is
  valid non-parity interim.
- No L0 budget-split (u9 precedent); E00-flip 120/121 =
  non-run family, scheduler work.
- MERGE WARNING (extends u9): landing L0 COMP flips L0
  run cells from ENC_DIFF to port-roundtrip-0 until
  decode fetch lands (decoder fail-closed MERGE-M4).
  Expect unit roundtrip FAILs to grow one-sided + more
  XFAIL->PASS flips on L0 run vectors.
- VERDICT: L0 run-shape COMP emission LIVE + wired +
  self-proven. Byte-identity NOT claimed (U9-R2/R3 +
  U10 pin need merge oracle cells).
