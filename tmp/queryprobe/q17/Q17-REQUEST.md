# Q17-REQUEST — u34-held-lift probes: 43B-bounds + CERT/NCAP-scale goldens + 1B-axis2

Owner: queryprobe-runner Q17 (PROBE lane, ORACLE BLACK-BOX).
Rig: oq.py (dlopen Apple libcompression), alg 0xE01 all, rt = roundtrip
decode check. No commits. Contact via lane harness ONLY.
Wall: sibling ONLY. Reads: U34-VERIFY-R1 (CERT-COMP triple->quad +
NCAP 4096->65536 verified; gaps G1-G4) + Q16-REQUEST/ANSWERS/run_q16
(Q16 basis: legs u/v/w done, F3/F4 + tc14 gaps) + MAILBOX tail (#98:
Q15-probe-half NOW-SATISFIABLE; Q11 remainder: generalization-u34 +
u34-bar-gate + U34-G1-G4 + H3 + 43B + u18-skew + BODY + L106-fix).
FORBIDDEN: LZMESH/, tmp/u34/* binaries+source (scales cited ex
VERIFY text only; NO vec/gold reads), all other lanes
(Q7/Q9/Q10/Q13/pack/SPEC). Goal: probe the 3 u34-held items with
in-wall-derivable vectors only; record non-probeable remainder as
gaps. Budget: 26 encodes / cap 30. Headroom 4.

## Held-item mapping (brief "3 held" -> 3 legs)

U34-VERIFY-R1 files no literal "3 held" list; the held/probeable
remainder in-wall is: (H1) 43B-body linkage (Q16 leg-u bounded
n=40..46 only; mailbox still owes 43B) -> leg (x) widens bounds;
(H2) CERT-COMP/NCAP oracle-side goldens (VERIFY G1/G3/G4: summary-only
8/8, 0-byte golds at 5000/65000, zero oracle legs) -> leg (y) files
scale-matched oracle goldens (ANALOGS, not cross-legs: vectors are
C-tiled constructions, never u34 vec reads); (H3) 1B-watch second
axis (Q16 leg-w flipped byte[0] only) -> leg (z) flips last byte +
u-shift flip. u34-bar-gate / H3-body / BODY / L106 / F3/F4 / tc14 /
gap-i-proper: no in-wall definitions -> 0 encodes, gaps with reasons.

## Shared specs (self-contained, ex Q16 basis)

- C (canonical 510B, = Q15 e5 input): `bytes(list(range(1,8))*10
  + list(range(1,0x2D))*10)`. n=510, u=44.
- CT(n) (C-tiled scale vector): `(C * ceil(n/510))[:n]`. n>=88 -> u=44.
- E5 golden cross-check (ex Q16-ANSWERS, in-wall):
  sha256=7294a0f509c2156d098ecd33cc0ac1017eb7b687a0e3709f5831f3e165db7c4d.

## Legs (13 vectors, x2 encodes each = determinism + rerun-hash)

| leg | vec | construction | n | prediction |
|-----|-----|--------------|---|------------|
| (x) | x32,x34,x36,x38 | C[:n] (below Q16 window) | 32..38 | COMP small, u-leg family; hunt 43B |
| (x) | x48,x50 | C[:n] (above Q16 window) | 48,50 | COMP small; hunt 43B |
| (y) | y4096,y4097 | CT(n) (NCAP old-boundary pair) | 4096,4097 | COMP; boundary shape watch |
| (y) | y5000 | CT(n) (G3 scale-5000 analog) | 5000 | COMP; existence pin vs 0-byte gold |
| (y) | y65000 | CT(n) (G3 scale-65000 analog) | 65000 | COMP; existence pin vs 0-byte gold |
| (y) | y65536 | CT(n) (NCAP new-boundary) | 65536 | COMP or split; boundary shape watch |
| (z) | z1 | C with byte[-1] 2C->01 (tail flip, u=44) | 510 | COMP ~80B; delta vs w0 = tail-watch |
| (z) | z2 | C with byte[0] 01->FF (new symbol, u=45) | 510 | COMP; u-shift response watch |

Notes:
- (x): u=7 for x32..x38 (first-block region); x48/x50 u=7 (still in
  [01..07]-rep prefix? C[7*10=70] -> yes, u=7). Combined in-wall
  searched set after Q17: {32,34,36,38} + {40..46} + {48,50}.
  Odd-n outside 40..46 stays unsearched (stated caveat).
- (y): u=44 all. Parse = first-block header via oq.parse_comp +
  total outlen + sha; multi-block outputs noted (len vs blklen),
  NOT walked (single-block parser). rt via verdict cap n+1024.
- (z): z1 keeps u=44 (01 present); z2 u=45. Compare vs Q16 w0/w1
  goldens (in-wall shas) for flip-position/symbol sensitivity.

## Returns (per vector)

n, u, tag, outlen, FULL input hex + FULL output hex TOGETHER (large-n:
construction recipe + full bytes in JSON, sha + head/tail in md),
modes/m1m2m3m4, tc/lc/litc/dc, bo/fo, rt-ok, rerun sha256 (2nd encode
ident), plus leg verdict. (y) adds blklen/end_ok/multiblock note.

## Budget

13 vecs x2 = 26 encodes / 30. Headroom 4 (alt probes spare).
Determinism: every vector encoded twice; mismatch = STOP + report.
