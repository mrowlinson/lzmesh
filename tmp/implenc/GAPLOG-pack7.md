# GAPLOG-pack7 — packer PACK7: FIRST-BYTE-IDENTITY PUSH (emission vs goldens)

Owner: enc-pack7. Scope: emit reconstructible vectors via `lzmesh_encode`
(0xE01) + byte-compare vs FILED Q10/Q11 goldens + P4 battery + verdict.
No commits. No oracle runs (filed-hex compare only).
Wall: sibling ONLY. Reads: GAPLOG-pack6f + SPECFINAL-v2 §5.5/§5.6/§3.12/
S3.7/S3.8/S3.3 + Q11-ANSWERS + Q10-ANSWERS + GAPLOG-pack2 + lzmesh_enc.c
(emission work allowed). FORBIDDEN: LZMESH/, evidence, all other
lanes/rounds/pins. No new encodes spent (0).

## FLUSH1 — Task-1 T5-FULL (DIF: shape uncovered, RAW fallback)

Runner: `tmp/implenc/tmp/run_pack7_sweep.c` + `tmp/pack7_shim/lzmesh.h`
(throwaway, mechanical shim) vs `tmp/enc_pack7.o`, exit 0, compile
`-Wall -Wextra` zero warnings (enc + harness). `selftest_pack1=0`.

Input reconstruction (filed bytes only): h6 lit51 =
`01 01..07 07 08..2c` (Q11 h6 BODY[0..50]) + d51 match replay
`in[i]=in[i-51]` i in 51..509 (pack6f FLUSH2: ml459/d51) = 510B.

Result: emit=516B tag-00 RAW fallback vs golden 84B COMP (Q11 h6
FULL L163). DIF-LEN. DIF bytes=511, first-diff=0 (tag 01 vs 00).
Per-region (golden fo=73): header 5 / body 63 / footer 10 / end 1 —
total: every golden byte differs (RAW carries no COMP structure).
Root cause: h6 shape (51 lits + 1 long match) matches no
`lzmesh_u4_want_comp` shape (run/u12/u18/u19/u21/u23/u27/u29/u30/u32);
falls to u1 RAW (S5.9.a). Solver says rollback-TAKEN (lit-RAW,
pack6f) but container COMP emission for this shape does not exist
(pack6f gap-4: payload emission rides parse — still open).
No Q9-b1-conditional available in-wall (Q9 walled); golden used =
Q11 h6 FULL (cite L163). No enc edit (new shape path = big, risky;
recorded as gap).

## FLUSH2 — Task-2 GOLDEN-SWEEP (5/7 IDENT, 2 DIF-informative)

Same runner. Inputs from filed descriptions only:

| vec | input src (filed) | gold | emit | verdict | first-dif |
|-----|-------------------|------|------|---------|-----------|
| d06 | 22x 0x41 (Q10 leg-d) | 23B | 23B | IDENT | — |
| f1 | ABx256 (Q10 leg-f) | 29B | 29B | IDENT | — |
| f2 | ABCDx128 (Q10) | 32B | 32B | IDENT | — |
| f3 | 00..0Fx32 (Q10) | 49B | 49B | IDENT | — |
| f4 | A256+B256 (Q10) | 25B | 25B | IDENT | — |
| T5-h6 | lit51+d51 replay (Q11+pack6f) | 84B | 516B RAW | DIF | 0 (tag) |
| e5? | [01..07]x10++[01..2c]x10 HYPOTH (Q10 "repeats-first") | 80B | 516B RAW | DIF | 0 (tag) |

h1/h2/i1/i2/l1: NO-INPUT (SHUF/unif seeds filed, input bytes not;
byte-compare impossible in-wall; header-prefix h1 8/8 stands pack6f).
e5?: DIF confounded — input layout is a guess ("repeats-first"
wording underdetermines order) AND shape may be uncovered like h6.
No oracle contact to disambiguate (wall); recorded, not resolved.
Sweep byte-identity: 5/7 vectors IDENT (all RAW/REPEAT-shape goldens).

## FLUSH3 — Task-3 P4-BATTERY (ALL-OK 14/14, validity-not-identity)

Runner: `tmp/implenc/tmp/run_pack7_battery.c` (throwaway, exit 0;
enc object warning-free; 2 unused-var warnings in throwaway only).
Recipes from filed text only (Q10 splits, pack6f FLUSH2 instances).

- selftest_pack1 = 0 (re-green).
- PACK1-COUNT-REPLAY at P4: emit footers match filed counts 5/5
  (d06 0049/1/1/1/0; f1,f2,f3 0208 + filed tc/lc/litc/dc; f4
  0040/2/2/2/0). Footer order modes,tc,lc,litc,dc per Q10 L46-49.
- S3.3: f3 emit region 5B round-trip OK (ib1/isz4/L0=1, re-pack
  index bytes identical); d06/f1/f2/f4 bo==fo empty-region 4/4.
- Dist formula d=(8<<sb)+low+8*suf-7 (pack6f instance): 7/7 filed
  pairs (d=2,4,7,16,44,51,256 from Q10 f-leg/e5/g1 + pack6f h6).
- h6 63B body recompute (independent C path): lit-freq shape OK,
  len-chain mc457/ml459 OK, totals 1+50+459=510=ds OK, d51 OK,
  region head `07 010000` OK (tail 0x08 cut by known Q11 BODY
  -1B erratum, pack6f gap-6 — battery consistent with erratum).
- 63B/43B: 63B = h6 body, covered above. 43B: HELD — source not
  in read-allow (brief cites pack2, string absent from filed
  pack2 text); no 43B vector filed in Q10/Q11.
- Q7 edges: d8/d9 sb-boundary HELD (needs S3.11/Q7 grant, walled
  this round); filed-pair formula validity 7/7 stands in.

## VERDICT-line (pack7)

- Byte-identity: 5/7 emittable vectors IDENT (d06, f1, f2, f3,
  f4 — every covered-shape golden). Biggest diff class =
  shape-coverage fallback: T5-h6 (certain: input exact, shape
  uncovered → RAW 516B vs COMP 84B); e5? confounded (input
  hypothesis + possibly same coverage gap).
- h1/h2/i1/i2/l1 unemittable (input bytes not filed; seeds only).
- Battery: 14/14 validity OK (counts, S3.3 round-trip, dist
  pairs, h6 totals). 43B + d8/d9 edges HELD (out-of-wall).
- u34-ready? PARTIAL: run/periodic/rep-shape emission byte-ident
  and battery-green; NOT ready for T5-shape/HUF-payload paths
  (pack6f gap-4 still open: parse + payload deal + suffix pass).
- Q15-needed? YES, minimal asks: (1) exact e5 input byte order
  (one encode already spent, layout wording ambiguous); (2) input
  bytes for one HUF-kept vector (h1 or i1) to enable byte-compare;
  (3) 43B battery vector source/bytes; (4) d8/d9 dist-boundary
  golden (Q7 edge); (5) 2nd T5-shape vector (pack6f g5, h-shape
  check). Without (1)+(2) identity % cannot move past 5/7.
- Runners (throwaway, exit 0): run_pack7_sweep.c, run_pack7_battery.c,
  pack7_shim/lzmesh.h, enc_pack7.o. No enc edit. No commits. 0 encodes.

## Gaps (owed, parent-side, ordered)

1. T5-shape COMP emission (h6: 51 lits + 1 match; new want/emit
   path) — biggest identity lever, needs parse-level design.
2. e5 input layout confirmation (Q15-1) before any e5 verdict.
3. HUF payload emission (symbol order, batch-40 deal, suffix pass,
   pads, index, footer) — pack6f gap-4, still open.
4. 43B battery vector source (not in wall; brief/parent to cite).
5. Q7 d8/d9 boundary golden (Q15-4; S3.11 grant).
6. h1/i1 input bytes (Q15-2) to byte-compare HUF path when built.
7. Q11 BODY -1B erratum restated (pack6f gap-6; battery confirms).

## VERDICT (pack7): IDENTITY PUSH MEASURED. 5/7 IDENT on emittable
set; battery 14/14; DIFs are coverage gaps (T5-shape), not byte
bugs; Q15 inputs needed to push further.
