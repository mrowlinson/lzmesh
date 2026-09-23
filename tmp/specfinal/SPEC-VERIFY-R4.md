# SPEC-VERIFY-R4 — v7 audit (S5.6 band CONFIRMED promotion)

Date: 2026-09-18. Lane: spec auditor. No base search, no main LZMESH, no evidence, no .c. No commits.
Reads (4, lane-legal): SPECFINAL-v7.md head (L1-120) + S5.6 zone (L580-699) + tail (L1240-1291);
DEF2-CERT-R4.md full; U34-Q36-LOG.md full; MAILBOX.md tail (L5220-5236).

## §1 v7 spot-verify (head / S5.6 / tail)

HEAD (v7-L1-11): title SPECFINAL-v7; Version line "v7 = v6 + S5.6 band-rule PROBABLE->CONFIRMED
(Q36 lane-verdict; body otherwise verbatim)"; date 2026-09-18; changelog "S5.6 band promotion only";
"v7 scope: see DEF2-CERT-R4". Matches CERT-R4 H1/H2/H3 claims. PASS.

S5.6 ZONE: L615 "Transition band [CONFIRMED — pool rule ADOPTED per Q36]" (CERT H4 cite v7-L615 EXACT).
L623-637 "Band CONFIRMED (NOT SELECT...)" block: Q36 record (bar ≥18/20 both arms; clean 20/20 tc7+nff≤1
dc0; smear 19/19 in-scope dc0; 40/40 self rt-ok; 120/120 cross EQ; 0 splits); v6-G2 corner-cell FILLED
(19 tc7+nff1 + E5-6788 nff0); v6-G3 289+39=328 scale note non-gating; 12 crux + 20 Q36 = 32 cleans;
gate STANDS framing-side-only (decoder-grade owed Q36 §5c). CERT H5 cite v7-L623/637 EXACT.
L661-665 "band-pool-rule ADOPTED-CONFIRMED per Q36 (Q35 hunt + Q36 20/20+19/19; twin R2 dual-source...)";
tension + R37-FLIP lines present unchanged. CERT H6 cite v7-L661/665 EXACT. Pool record (289/289),
rows (a)/(b), locus rule, (10,k) extension, Evidence ledger present per cert "NOT touched" claim
(spot: L594-614 + L638-655 intact, no stray edits in zone). PASS.

TAIL (v7-L1240-1291): file ends L1291 = CERT-R4 certified length 1291 EXACT. §G-3/§G-4 appendix intact.
PASS.

v6-side of diff NOT verifiable in-lane (v6 forbidden); v7-side line cites all exact, header arithmetic
plausible (+15 net over 6 touch points). No v7-substance fault found in spots.

## §2 Q36 cite-check (v7 + CERT-R4 §3 vs U34-Q36-LOG)

| Claim | v7/CERT text | Q36 log | Result |
|---|---|---|---|
| Verdict + bar | BAND-CONFIRMED, bar ≥18/20 both arms | §0 identical | MATCH |
| Clean arm | 20/20 tc7+nff≤1 dc0 | §2 20/20 PASS-clean, all dc0 | MATCH |
| Smear | 19/19 in-scope dc0 (20/20 class) | §3 20/20 class; E3-7037 dc1 dist OUT; 19/19 in-scope; §4 | MATCH |
| Self / cross / splits | 40/40 rt-ok; 120/120 EQ; 0 splits | §0/§4 identical (0 refuses, 0 DIFF) | MATCH |
| Corner fill | 19 nff1 + E5-6788 nff0 | §2 rows: 19×nff1(q1) + E5-6788 nff0(q0) | MATCH |
| 289+39=328 | pool 289 + Q36 39 in-scope | 289 per S5.6 pool record; 39=20+19 from §2/§3 | MATCH (arith) |
| 32 cleans | 12 crux + 20 Q36 | 20 Q36 per §2; 12 crux internal to S5.6/Q28 record (out-of-lane, consistent) | MATCH* |
| Decoder owed §5c | gate STANDS framing-side-only | §5(c) decoder grade OWED; §6-G2 | MATCH |
| Q35 hunt credit | §3 20 in-scope + §2 smear list + RNG-verbatim Q34/Q28 | §1 design identical (E3-6825 excluded; stratified 10+10) | MATCH |
| Caveats carried | len wobble / dist audit / decoder owed | §5(a)(b)(c) identical | MATCH |

*MATCH* = Q36-side (20) verified; Q28-side (12) outside lane, no contradiction.
CERT-R4 §3 smear/dist handling (E3-7037 dc=1 modes=514 OUT) matches log §3 EXACT. PASS.

## §3 CERT-R4 certifies-v7 check

Certifies SPECFINAL-v7.md (1291 lines): tail confirms L1291 end. All six v7-side line cites
(H1 L1; H2 L3-6; H3 L8-11; H4 L615; H5 L623-637; H6 L661-665) verified EXACT in-lane.
Grade framing correct: CONFIRMED ≠ SELECT, gate STANDS, decoder-grade owed next-verdict;
v6-G2/G3 vs Q36-§5c-G2 disambiguation present and correct per log §5(c)/§6.

FLAW (minor, cert-text only): §2 header says "5 hunks" but enumerates H1–H6 = SIX hunks.
Substance (enumerated hunks + cites) fully verified; only the count label is wrong.
Recommend: correct "5 hunks" → "6 hunks" (or fold H1 into H2) in a CERT-R4 erratum line;
no v7 change needed.

Timing notes (no fault): cert §5 read mailbox ends-L5233/R148; Q36 read ends-L5230/R147;
this audit reads ends-L5236/R149-filed. Mailbox advanced normally between lanes.

## §4 Verdict

v7: PASS — v7-side of claimed delta fully verified (head/S5.6/tail spots + all Q36 cites match log).
CERT-R4: PASS-SUBSTANCE with ONE MINOR TEXT FLAW (hunk-count label 5 vs 6 enumerated).
No v7 edit owed. Gaps carried (unchanged): decoder-grade of 20 cleans (next-verdict);
smear-pool dist-exclusion + bar arithmetic; spec-leg formal grade barred from self-grade.

Writes: 1 (this file). SPEC-VERIFY-R4-CLOSED.
