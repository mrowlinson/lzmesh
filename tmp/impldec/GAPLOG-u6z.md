# GAPLOG-u6z — CONSUME-Q8 + R19-EXACT-REDRIVE + VERDICT (FINAL)

Base: impldec/lzmesh_dec.c LIVE (1879 lines / 68842 B, mtime 12:54) +
GAPLOG-u6y (HONEST PARTIAL) + Q8-ANSWERS (P1) + COMPVERIFY-R20/R19 +
SPECFINAL-v2 §§1.6,3.10,4.4 (S5.13 ABSENT in v2 body — S5 ends S5.9).
Wall: sibling ONLY; no LZMESH/, no evidence, no other lanes, no commits.
Work: u6z_work/ (own redrives built from LIVE file + u6y recon copy;
frozen port_cli enc-ONLY input minting per u6y precedent; zero port-dec,
zero oracle contact).

## FLUSH1 — task-1 CONSUME (u6y mechanism vs Q8: NO CONTRADICTION)

Rerun (LIVE build redrive_live + redrive_recon, -Wall -Wextra clean):
- R20-frozen @70000: 12/12 natives + 0/9 replicas + 26/29 twins
  (div u=2,3,4) — EXACT u6y match, full-file live==recon identical.
- R20-frozen @cap31: 0/9 + 25/29 (div u=2,3,4,18) — EXACT R20-port.
- CC-legal @70000: 6/6 replicas byte-exact + 29/29 agree (accept
  u=2,3 inexact-identical + u=4 exact; 1B-out==OL-out every pair) —
  EXACT u6y match, live==recon identical.
- Q8 bytes 4/4 BYTE-IDENTICAL to vec (v001/v013/v010/v019 e05):
  oracle natives == port natives (S1.6 first-hand); Q8 forges ==
  R20 frozen-count forges (counts 3/3/5/0 frozen).
- u=18 twin1B: @cap31 ACCEPT 31B byte-ident port_v057.out; @70000
  REFUSE. Port-twin-ACC = ds-cap prefix artifact. Lane@70000 ==
  oracle (both-refuse) on u=18. Q8 §e flag EXPLAINED (cap artifact,
  full-decode verdict agrees; CLI cap semantics out of scope).

Consumption verdict:
(a) Frozen refuses: lane == oracle (30/30) == port-M36. Three-way
agree. Mechanism lane-owned (C16 ss_byte bounds + C19-exact off-by-4,
HUNK-A never runs per u6y trace); oracle side = form gate (Q8 §c).
(b) CC accepts: native-class (grammar-legal, counts match form). Q8
probed ZERO CC shapes (all Q8 forges frozen-count, byte-proven) → no
Q8 leg contradicts CC-accept. OPEN GAP: CC-vs-oracle leg untested
(predict oracle refuses per form gate → accept-direction divergence,
P0-opposite; needs queryprobe follow-up, out of u6z wall).
(c) M35-T5 12/12: oracle leg refuted-testable (Q8 §d); port leg
compatible-if-CC (task-2 proves CC accepts both trees); bases
unrecoverable → exact re-measure impossible, analogs only.
(d) P0 DEAD (Q8 §c: oracle-accepted-but-M36-refused set EMPTY).
NO contradiction anywhere. S3.10 MUST-accept (AMENDLOG-R8 fold)
oracle-refuted for frozen-count; CC leg owed (same gap as (b)).

## FLUSH2 — task-2 R19-EXACT-REDRIVE (R19-question ANSWERED: COMPATIBLE)

Source proof: round19/b2_census.py L51-52 replicas new_lenc=lenc+4;
L68-69 twins OL lenc=7 / 1B lenc=3. R19 forges were COUNT-CONSISTENT.
(R20 rebuild_with_len froze footer = the drift. No reading beyond
R19-record + allowed sets.)

Rebuild (r19_rebuild.py, exact transcription + frozen enc e05
input-only): natives 6/6 PIN-OK first-hand (sizes 31/32/36/37/33/31,
len lanes, lenc/litc, bo==fo, ds==n, modes0 — enc parity with R19
M35 record); 73 vectors (6 nat + 6 CC-rep + 6 FZ-rep + 26 CC-twins
+ 26 FZ-twins + 3 floors); XCHECK R19-FLIP-CC == u6y-c001
BYTE-IDENTICAL (independent forge implementations agree).

Redrive (live M36 + recon M35, @70000, full-file IDENTICAL):
- CC set: 6/6 replicas byte-exact + 13/13 twins agree, accept-pairs
  EXACTLY u=18/19/20 (45B, u=20==D1-exact) + 10 both-refuse — R19
  §3 record reproduced EXACTLY, on BOTH trees (incl M36!).
- Frozen mirror: 0/6 replicas + 10/13 twins (diverge exactly
  u=18/19/20 = the CC accept values) — R20 signature, BOTH trees.
- Floors u=255/256/300: refuse x3 (structural, both trees).
- R19 natives: 6/6 byte-exact both trees.

R19-question: count-consistent → COMPATIBLE. R19 6/6+13/13 accepts
reproduce on M36-live today; zero M35→M36 delta on all 73 R19
vectors. R19 record stands (CC method); R20 "REFUTE" = forge-method
drift (missing lenc+=4), NOT a u6x regression. F2 mc-window
(u=18/19/20 accept both forms, outputs differ) also reproduced —
M33-inherited leniency, unchanged by u6x.

## FLUSH3 — task-3 full proof + VERDICT: NO-DEFECT

Proof (all on LIVE build redrive_live unless noted):
- R19 set: 73 vectors — CC 6/6 + 13/13 (u=18/19/20, 45B) on BOTH
  trees; frozen 0/6 + 10/13 (div u=18/19/20) BOTH; live==recon
  full-file identical; floors 3/3 refuse; natives 6/6 exact.
- R10-47: 47/47 ret==rawlen bad=0 (proof_z.py = proof_y.py + 1-line
  OUT redirect, diff-verified).
- REV-8: 8/8 refuse live + 8/8 refuse recon (sha-verified recon
  bins; proof_y leg 0/0 vacuous — round9 .bins cleaned, carried).
- o79: 6/6 identical-to-F10b. MUT-SPOT: 43/43 accept.
- m24 pins: CARRIED second-hand R20 §1 (m24 19/0, m26 24/0, m30
  21/0 + veto 18/0, m31 19/0+20/0+17/0, unit 933/0 EXACT baseline,
  first-hand M36-port). Rerun needs port repo (out of wall).
- Freeze: live 68842 B / 1879 lines / mtime 12:54, cmp-identical
  to u6y dec_m36.c. ZERO edits.
- Compile: -fsyntax-only clean + full -O2 -Wall -Wextra builds
  clean, zero warnings, both trees.

## VERDICT — NO-DEFECT (u6z FINAL; no code change — none applicable)

Forge-drift confirmed THREE ways: (1) R20-frozen refuses on BOTH
trees (C16/C19-structural, zero gate involvement per u6y trace);
(2) Q8 oracle refuses frozen 30/30, lane==oracle==port; (3) R19-CC
accepts reproduce EXACTLY on BOTH trees incl M36-live. P0 DEAD
(Q8 §c). Zero M35→M36 delta on 83 R20 + 64 CC + 73 R19 vectors.
Forcing frozen-accepts would need fetch/replay/C19 surgery
(write-forbidden + fail-open risk + oracle-divergent). M37 VACATED.
P1-close via R12.

Owed: (i) CC-vs-oracle leg untested (queryprobe follow-up; predict
oracle-refuse = accept-direction divergence, P0-opposite);
(ii) R11 battery MUST use count-consistent forges; (iii) m24/unit
rerun needs port repo; (iv) M35-T5 exact re-measure impossible
(bases rm'd); (v) REPEAT-len over-long inexpressible (carried u6y);
(vi) S5.13 absent in SPECFINAL-v2 (S5 ends S5.9) — no dependency.
Proof kept: u6z_work/{*.py,redrive_z.c,dec_m35recon_z.c,MANIFEST*.txt,
vec,vec-cc,vec-rev8,vec-r19,out/*}. No commits.
