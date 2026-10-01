# ANSWER-p20ratio-4 (C-SLOPE control HOLDS all w; T4 = parse-then-discard, R-emit exonerated)

Q: per-w oracle tags @1k/4k/16k OFF=98304 (all-C control) + sizes; T4 paradox mechanism.
VERDICT: oracle all-C (CCCCC) at 1k/4k/16k/64k — bed VALID, (c)-FALSE stands. Port CCCCC to 16k,
R-flip in (16k,64k]. T4: port 1R pays 2x ALL-MISSING parses + 2x zeroing vs mixed — cost is
pre-decision finder-before-flip, NOT R-emit. Bed: tmp/p20m1/q4bed.py (their FILED blobs).

## Tag half (their lanes/p20-ratio blobs, walked locally, all walk-ok ds=262144)

w | oracle tags/size | port tags/size
1k | CCCCC 80220 [0,17505,59470,143603,229735,262144] | CCCCC 80221 [..143598,229728..] (+1B)
4k | CCCCC 82659 [..142447,228527..] | CCCCC 82663 [..142435,228520..] (+4B)
16k | CCCCC 91683 [..137931,223672..] | CCCCC 91701 [..137912,223618..] (+18B)
64k | CCCCC 126719 [..131788,204784..] | CCCRCC 126131 R[98303,163864) (port cuts AT window)

- Early cuts content-independent: C[0,17505) C[17505,59470) FIXED all w both sides. Window pulls
  later cuts earlier with w (C2 end 143603->131788); sides track within ~54B.
- Port re-encode of THEIR .bins with port_cli: 4/4 BYTE-IDENT (same build confirmed).
- Stream note: windows = py-Random(12345)[0:w] HEAD (verified per w). rand-256k.bin DIFFERS from
  the py stream (file != stream — don't substitute). Memo Q1b used OFFSET slices: oracle 126719
  in both (EXPECTED: 64k incompressible -> ~ds+lits either way, values don't matter); port +18B
  content wobble (126113 vs 126131, same R span).

## T4 mechanism: parse-then-discard (O-COUNT, memo ramp formula — outputs match exhibit EXACT)

ramp-94 RCCCCR 261969B (3.28ms): parse=2 tab=16.8MB best=10540, h1=h2=h3=0 (100% MISS), ext 1x0B.
ramp-95 1R 262150B (4.99ms): parse=4 tab=33.7MB best=21080, h1=h2=h3=0 (100% MISS), ext 2x0B.
- The STORE verdict costs 2x full all-missing parses + 2x table zeroing vs the mixed verdict.
  R-emit itself = 262150B memcpy (~15us) — EXONERATED. "Port PAYS to store" = pre-decision cost.
- Oracle flat 334->339us ==> STORE verdict WITHOUT repeated full parse (pre-scan/bail class).
- Retry ladder (why 2 vs 4 attempts) open — own-code followup available on request.

NEEDS: none. Q4 CLOSED.
