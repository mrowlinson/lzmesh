# GAPLOG-pack8 — packer PACK8: Q15-CONSUME + T5-COVERAGE + IDENTITY-RESWEEP

Owner: enc-pack8. Scope: consume Q15 goldens (input+output together) via
`lzmesh_encode` (0xE01) + attack T5 RAW-fallback + full resweep + verdict.
No commits. No oracle runs (Q15 filed bytes ONLY).
Wall: sibling ONLY. Reads: Q15-ANSWERS + GAPLOG-pack7 + GAPLOG-pack6f +
SPECFINAL-v2 §5.5/§5.6/§3.12/S3.7/S3.8/S3.3 + lzmesh_enc.c (emission work
allowed, throwaway-first). FORBIDDEN: LZMESH/, evidence, ALL other
lanes/rounds/pins. Encodes spent: 0.

## FLUSH1 — Task-1 CONSUME (4/7 new IDENT on first emit, 0 enc edits)

Runner: `tmp/implenc/tmp/run_pack8_one.c` (throwaway one-shot: argv
name/in_hex/gold_hex, exit 0) + `run_pack8_sweep.py` (throwaway driver,
extracts filed hex from res_q15_{p,q,r,s,t}.json) vs `enc_pack8.o`
(recompiled baseline, `cc -std=c11 -Wall -Wextra -O2` zero warnings enc +
harness). `selftest_pack1=0` all runs.

| vec | n | gold | emit | verdict | note |
|-----|---|------|------|---------|------|
| e5 (Q15-p, C-EXACT) | 510 | 80B COMP | 516B RAW | DIF first=0 (tag) | confound RESOLVED: layout was already exact in pack7; DIF now purely coverage (2-token shape: 44 lits + 2 matches, tc=2) |
| h1 (Q15-q, SHUF7) | 510 | 402B COMP | 516B RAW | DIF first=0 (tag) | HUF-kept (m1=2, litc=510); payload path open (pack7 gap-3); byte-compare now UNBLOCKED, bytes filed |
| r43 (Q15-r, C[0:43]) | 43 | 30B COMP | 30B | IDENT | p=7 SHAPE-P (u12), bo==fo=19 empty-region |
| d8 (Q15-s, 8x63) | 504 | 36B COMP | 36B | IDENT | p=8 SHAPE-P (u12), bo==fo=25 empty-region |
| d9 (Q15-s, 9x56) | 504 | 42B COMP | 42B | IDENT | p=9 SHAPE-P-SUF (u18), bo=26 fo=31 +5B region; sb-boundary structurally CONFIRMED in our emit too |
| t5a (Q15-t, BLOCK51) | 51 | 57B RAW | 57B | IDENT | oracle stores (n+6); we store too |
| t5b (Q15-t, 51x10) | 510 | 84B COMP | 516B RAW | DIF first=0 (tag) | T5-shape class (p=51, 1 match ml459/d51); same fallback as h6 |

Carryovers re-green: d06 23B IDENT, f1 29B IDENT, f2 32B IDENT,
f3 49B IDENT, f4 25B IDENT, h6 84B-vs-516B DIF (unchanged, T5-shape).

Consume verdict: e5-confound CLOSED (input pinned C-exact, DIF is
coverage); h1-inputs CLOSED (emit path open, compare live);
43B+d8/d9+t5a IDENT first-try (4/4); t5b confirms h6 shape class.
Identity after consume: 9/13 IDENT (69%) — r43,d8,d9,t5a,d06,f1-f4.

## FLUSH2 — Task-2 T5-COVERAGE (h6 + t5b IDENT; shape-routing, not cost-rule)

Root-cause verdict: the h6/t5b RAW-fallback was SHAPE ROUTING, not the
S5.5 cost rule. Cost rule already consistent: pack6f proved h6 lit-C=416
>= 408 -> rollback TAKEN -> lit-RAW (m1=0), exactly the golden's
substream mode. Container-RAW (tag 00) was ours: p=51 periodic
single-match shape matched no want arm (u12: p 2..8; u18: p 9..32).

Two-layer block (both in u18 SHAPE-P-SUF):
1. `LZMESH_U18_PMAX 32u` excluded p=51 (period/layout/slots fns all
   PMAX-generic; d=51 -> sb=2/low=2/suf=3, dsym 0x12, lane0 1B 0x07,
   index `01 00 00 08`, tok 0xff, len `2f ff aa010000`, bo=68 fo=73,
   modes 0x0208 — every byte hand-verified vs golden pre-edit).
2. `u18_want` L2397 + `u18_emit` L2434 hardcoded `p < 9 || p > 32`,
   SHADOWING PMAX: define-bump alone still emitted RAW (probe:
   u18p=51 floor=1 long=1 slots=1 layout-ok keep=1 yet want=0).

Throwaway-first proof: `enc_pack8_proto.c` (copied enc + PMAX 56 +
guard fix) -> h6 IDENT, t5b IDENT (2nd-T5 check), full proto sweep
11/13 with zero regressions (only e5 + h1 DIF, both understood).
Landed identical edit in `lzmesh_enc.c` (PMAX 56u keeps sb<=2:
dmax2=56; guards use PMIN/PMAX casts; 6 comment `9..32`->`9..56`):
`cc -std=c11 -Wall -Wextra -O2` zero warnings; landed resweep 11/13.

Held (not T5): e5 (2-token parse: tc=2 litc=44 lc=8 dc=2 m=0100;
needs scheduler/parse, pack6f gap-4) + h1 (HUF payload m1=2; same
gap). Neither is single-period routable (u18_period=0 both).

## FLUSH3 — Task-3 RESWEEP (11/13 IDENT = 84.6%, battery re-green)

Landed `enc_pack8.o` full sweep (Q15 filed + pack7 carryovers):

| vec | gold | emit | verdict | first-dif |
|-----|------|------|---------|-----------|
| d06 | 23B | 23B | IDENT | — |
| f1 | 29B | 29B | IDENT | — |
| f2 | 32B | 32B | IDENT | — |
| f3 | 49B | 49B | IDENT | — |
| f4 | 25B | 25B | IDENT | — |
| e5 (C-exact) | 80B | 516B RAW | DIF | 0 (tag; 2-token parse gap) |
| h1 (SHUF7) | 402B | 516B RAW | DIF | 0 (tag; HUF-payload gap) |
| r43 | 30B | 30B | IDENT | — |
| d8 | 36B | 36B | IDENT | — |
| d9 | 42B | 42B | IDENT | — |
| t5a | 57B RAW | 57B | IDENT | — |
| t5b (2nd T5) | 84B | 84B | IDENT | — |
| h6 (T5) | 84B | 84B | IDENT | — |

Battery re-green: `run_pack8_battery` (pack7 runner rebuilt vs new
object) ALL-OK 14/14 (selftest + 5 counts + S3.3 + empty-region +
dist 7/7 + h6 x5). Enc warning-free; 2 pre-existing throwaway-only
warnings unchanged. Identity 84.6% > 71% target.

## VERDICT-line (pack8)

- Byte-identity: 11/13 (pack7: 5/7). New IDENT: r43, d8, d9, t5a
  (first-try), h6 + t5b (via T5-coverage fix). DIFs: e5 (multi-token
  parse), h1 (HUF payload) — both pack6f gap-4 (parse + payload deal
  + suffix pass), not byte bugs.
- T5 DONE (both vectors IDENT, shape class closed for p<=56 no-H).
- u34-ready? PARTIAL+: every no-H single-token periodic shape to p=56
  byte-ident + battery-green; NOT ready for multi-token/HUF-payload
  paths (e5/h1 held).
- Q16? Only if parent wants e5-parse or h1-payload chased: needs no
  new oracle bytes (inputs filed); next pack is implementation, not
  query. No Q16 needed for identity at this shape tier.
- Runners (throwaway, exit 0): run_pack8_one.c, run_pack8_sweep.py,
  run_pack8_sweep_proto.py, probe_pack8_t5.c, enc_pack8_proto.*,
  run_pack8_battery. Enc edit: u18 PMAX + 2 guards + comments.
  No commits. 0 encodes.

## Gaps (owed, parent-side, ordered)

1. Multi-token parse + payload emission (e5 2-token, h1 HUF: symbol
   order, batch-40 deal, suffix pass, pads, index, footer) — pack6f
   gap-4, still open; only remaining DIF class.
2. u18 generalization risk (new): p 33..56 lit-HUF-vs-RAW unobserved;
   hardcoded lit-RAW correct on h6/t5b (rollback-confirmed) but a
   skewed-freq p33..56 input could flip oracle to m1=2. Needs a
   skewed-T5 probe to close (cheap Q-item if parent wants).
3. Pack2 43B-body source still parent-owed (defined 43B-input golden
   unblocks compare; original body-vector cite open).
4. Q11 BODY -1B erratum restated (pack6f gap-6).

## VERDICT (pack8): Q15 CONSUMED, T5 CLOSED. 11/13 IDENT (84.6%);
battery 14/14; DIFs are parse/payload coverage (e5/h1), not byte
bugs; no new queries needed for this tier.
