# Q10-REQUEST — COMP-framed oracle encode legs (pack4)

Owner: enc-pack4. Date: 2026-09-17. No commits.
Context: Q9 ALL 24 encodes container-RAW (masking rule: n<=51
RAW-store @e01 all content; level-independence proven only
at n=11). Precedence AMBIGUOUS-standing; pads unpinned;
byte-HUF container-claims refuted; Test4 rescoped to
container layer (GAPLOG-pack4 Task 3). This request files
COMP-framed legs forcing the oracle past RAW-store.
Budget: 30 encodes + len[44] x2 provisions. Cap: 60.
HEADROOM: 30.

Mode-tag code: 0=RAW, 1=REPEAT, 2=spec-HUF (token layer).
Container code: RAW (tag 00, outlen n+6) vs COMP (tag 01).
All vectors alg 0xE01 (canonical full level) unless the
runner spends headroom on a level probe. Q9 already shows
alleq RAW at n<=11, so the alleq flip N* satisfies N*>11;
leg (d) pins its exact value.

## Leg (d) — alleq RAW->COMP boundary hunt (17 encodes)

Input class: alleq runs, value 0x41 'A', n in
{12,14,16,18,20,22,24,26,28,30,32,40,48,56,64} (d01..d15),
+ symbol controls 0x00 x{16,48} (d16,d17).

Why it forces emission: alleq content has minimum
token-layer cost (REPEAT under both readings); COMP framing
cost is fixed, so COMP must eventually beat RAW n+6 as n
grows. The first COMP vector reveals REPEAT token bytes +
measures minimum COMP size Cmin. If Cmin > 16, no n<=10
input can ever go COMP -> precedence A-vs-B is then PROVEN
moot at the container layer (see VERDICT).

Predictions: Reading A and B IDENTICAL (n>=12, alleq=1 ->
token REPEAT(1) both). Container: RAW below N*, COMP at and
above N*; N* value = the data wanted. Symbol controls must
match their 0x41 twins in kind (else suite fault).

Oracle returns per vector: container kind + FULL output
bytes + (if COMP) token mode tags. No provisions.

Budget leg (d): 17 encodes.

## Leg (e) — T5-shape at scale (6 encodes)

Input class: n=51 u=44 Q9 shapes concatenated k times
(same multiset scaled; u fixed at 44):
- e1: b1 x2 (n=102). Bytes: Q9-b1 51B twice.
- e2: b1 x4 (n=204).
- e3: b1 x10 (n=510). Canonical H1 profile at scale: seven
  symbols x20, thirty-seven symbols x10.
- e4: b3 x10 (n=510). Skewed profile: one symbol x80,
  forty-three symbols x10.
- e5: e3 multiset, repeats-first layout (all 01..07 copies
  x10 first, then all 01..2C copies x10).
- e6: e3 bytes fully reversed (arrangement variant).
Exact bytes derivable from Q9-ANSWERS b1/b3 hex; runner
reproduces by concatenation (no new seed needed).

Why it forces HUF emission: u fixed while n scales ->
HUF table cost ~O(u) fixed, payload ~n*H; COMP = table +
payload beats RAW n+6 once n large enough. e4 skew lowers
H -> earlier flip + rollback-gate margin data (bits vs 8n
at two H values). e5/e6 test order-dependence of residue.

Predictions: A/B IDENTICAL (n>10, alleq=0 -> token
spec-HUF(2) both). Container: expect e1 possibly RAW
(boundary data either way), e2..e6 COMP. Rollback iff
bits>=8n (margin = the data wanted). Pads carry residue
iff rollback-taken.

Oracle returns per vector: container kind, token mode tag,
HUF bit-cost (or rollback taken/not), FULL output bytes
incl Q00/R02 pads, + len[44] provisions for e3 (canonical)
and e4 (skewed second profile; maxlen<=10, Kraft==0x10000).

Budget leg (e): 6 encodes + len[44] x2 provisions.

## Leg (f) — periodic low-entropy at scale (4 encodes)

Input class: periodic / two-run structures, n=512:
- f1: 'AB' x256 (41 42 repeated).
- f2: 'ABCD' x128.
- f3: bytes 00..0F x32 (16-cycle).
- f4: 'A' x256 + 'B' x256 (two runs).

Why it forces emission: match/literal structure at scale
-> COMP economical regardless of HUF table; reveals
multi-token framing + tok modes at scale (tok-RAW vs HUF
regions within one block).

Predictions: A/B IDENTICAL (n>10, alleq=0): container COMP
all four; token-mode mix per oracle = the data wanted.

Oracle returns per vector: container kind, token mode
tags, rollback flag, FULL output bytes incl pads.

Budget leg (f): 4 encodes.

## Leg (g) — high-entropy control, expect RAW (3 encodes)

Input class: incompressible content at scale:
- g1: bytes 00..FF x2 (n=512).
- g2: bytes 00..FF x8 (n=2048).
- g3: 512 LCG bytes (x_{n+1} = (1103515245 x_n + 12345)
  mod 2^31, seed x_0 = 1, output byte = bits 23..16).

Why included (NEGATIVE control -- does NOT force HUF):
incompressible content must stay RAW at any n IF framing
is size-driven. A COMP here would FALSIFY size-driven
selection and force a framing-rule rethink. Bounds the
"larger n forces COMP" claim from legs (d)-(f).

Predictions: A/B IDENTICAL: container RAW (tag 00, outlen
n+6, verbatim + END, rt-ok) all three.

Oracle returns per vector: container kind + FULL bytes
(sha12 + outlen suffice if verbatim RAW; full hex on any
COMP surprise).

Budget leg (g): 3 encodes.

## Budget rollup

| leg | encodes | provisions |
|-----|---------|------------|
| (d) alleq boundary | 17 | 0 |
| (e) T5 at scale | 6 | len[44] x2 |
| (f) periodic scale | 4 | 0 |
| (g) entropy control | 3 | 0 |
| TOTAL | 30 | -- |
| CAP | 60 | HEADROOM 30 |

Headroom reserved for: linear refine around N* (leg d
follow-up), b2/b4-analog length vectors if e3/e4
ambiguous, level probe at first-COMP vector, re-runs on
suite fault.

## VERDICT owed on answers

- (d) => flip point N* + first-COMP alleq golden (REPEAT
  token bytes) + Cmin. If Cmin > 16: precedence PROVEN
  moot at container layer (keep oracle order as-is = A,
  add comment; token-layer A-vs-B needs oracle-internal
  mode tags -- optional, byte-ident needs nothing).
- (e) => H1 golden len[44] (e3 + e4 cross-check) + H2
  stale-window map (first COMP pad bytes) + rollback
  margins + T5-at-scale COUNT-REPLAY golden.
- (f) => tok-mode-at-scale data (multi-token framing).
- (g) => size-driven framing CONFIRMED (RAW x3) or
  FALSIFIED (any COMP -> re-scope framing rule).
