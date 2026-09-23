# AUDIT-R33 — R12-close chain audit (COMPVERIFY-R12 + PINSET-R12 + Q10-basis + #49)

Role: auditor. Wall: read_file ONLY six allowed paths. No base search. No .c. No commits.
Date: 2026-09-17.

## Reads + fallbacks used
- COMPVERIFY-R12.md: HIT direct FULL.
- PINSET-R12.md: HIT direct FULL.
- Triage: REFRESH33-NOTES.md ENOENT → REFRESH32-NOTES.md FALLBACK (full, 2 reads). R33-PENDING.
- Verdict: REFRESH24-NOTES.md ENOENT → REFRESH23-NOTES.md FALLBACK (full). R24-PENDING.
- Q10-ANSWERS.md: HIT direct FULL.
- MAILBOX.md tail #49: HIT direct (offset 2100).

## (1) R12 basis — UPHELD (B2-P1-CLOSE justified, frozen-class scoped)
- 30/30 CREDIBLE: legs explicit 6 rep + 12 ol + 10 spot + lit + n44 = 30 EXACT. Oracle-live 30/30 REF == Q8 record 30/30. Port-A/B 30/30 REF x3 sels. Lane + treeB API 30/30 ret0 @big AND @rawlen. Matches PINSET 18 pins / 17 bytes / 30 legs exactly (R01==R05 bytes, distinct legs).
- 0/49 CREDIBLE: 30 census + 7 controls + 9 char + 3 tw18 = 49 EXACT. 0 crash, 0 nondet. Ledger oracle 49 + 4 spot = 53; CLI 322 / API 200 plausible. Controls 7/7 ACC byte-exact all 11 legs; char 9/9 inexact-twin byte-agree; tw18 full-cap 4-way REF.
- Pair-prov CLEAN: A==B cmp-silent, sha 8fcc95b8 == M36 pin 109720B. Fresh make -B rc0 zero warnings byte-identical (deterministic). Src pins 1879/68842B + 5735/206343B exact. Delta ONE comment L1317, same size/lines, code-identical, behavior-neutral (census proves both trees + lane). Smoke pins exact both trees. Corroborates R21 independently (R21 record absent in R12 wall — honest re-proof, not fork).
- Gaps HONEST: (i) 469+8+10+3 wall-blocked carried (884→415, −469 = 47+422 set-exact; REV-8 8/8; ZA 10/10; lineage 31/64/63B); (ii) CC-vs-oracle untested (T1, predict oracle-refuse); (iii) small-cap port-looser INFO lane-owned; (iv) unit needs port repo (933/0 second-hand marked); (v) M35-T5 re-measure impossible (bases rm'd). Zero hidden closes. Gap (i) wall-local only — R21 already closed 490/490 on M36 in triage lane (F5).
- CLOSE JUSTIFIED: P0 EMPTY on all redriven shapes (no oracle-ACC/port-REF pair in 49 + 24 spot + pins). B2-OVERLONG-REFUSE = forge-drift artifact (u6z/Q8); M37 VACATED stands; S3.10 frozen-class refuted stands (30/30 live re-proof). Scope correct: frozen-class only, CC leg explicitly still owed (P0-opposite, never P0). T2 respected (no CC expectations baked). M35-T5 never-pin-accepts holds.

## (2) PINSET-R12 — CREDIBLE (124 real, redrive-today credible, anti-regression covers)
- 124 REAL: 26 refuse (18 census + 8 REV-8) + 96 CC (64 vec-cc = 6 repl + 58 twins [29 pairs: u0-27 + u254] + 32 R19 = 6 repl + 26 twins [13 pairs]) + 2 U18. Every level arithmetic EXACT. Per-pin sha256 (twins sha16 + MANIFEST). Census hex self-contained; U18 hex + sha match R12 spot (37278abf, A28-X2-B1 prefix sha 7fe76d37).
- Redrive-today CREDIBLE: per-block 0-fail both trees (B1 26/26 refuse; B2 replicas byte-exact + 29+13 pairs agree with exact accept sets u2/3/4@31B, u18/19/20@45B; B3 cap31 ACC-ident + cap70000 REF). M36-live cmp-identical 68842B + M35-recon; -Wall -Wextra zero warnings; ret0=REFUSE convention explicit. Score 90/90 = grouped checks; pin-map owed minor (F2).
- Anti-regression COVERS: frozen-refuse boundary + REV-8 standing + CC-accept set (both directions: accept-ening must not move, tightening must not break) + u18 cap-artifact twin. M35-T5 correctly excluded. CC pins lane-behavior only, zero oracle claim (T1-gated hygiene correct). Cross-pins agree (C042==U18, C015==C000, R037==R006, R011==C000 XCHECK).
- Reconstruction HONEST: R07-R16 spot bytes method-rebuilt (q8b verdicts-only; diff-substitution proven 24/24 + 47/47 + 4/4 byte-exact). Disclosed, not native (F3 INFO).

## (3) Triage — R33-PENDING (R32 fallback carries)
- R33 ENOENT. No B2-P1 close fold exists yet. R32 baseline (open 30, 0 P0 + 2 P1, R12-STAGEABLE, weakest→PACK1-COUNT-REPLAY) carries; already A32-UPHELD per #49 (second-hand here, never beyond audit grade).
- Readiness: R12 satisfies R32 staging gate IN FULL — DUT=M36 ✓, u18 RECORD-only ✓ (full-cap agree + cap31 pinned, gate nothing), 30-count enumerated 6+12+10+1+1 ✓ (25+4→30 map owed minor F1), never-pin-accepts ✓, frozen refuse-equality ✓, CC oracle-first ✓ (nothing baked), 0-new + REV-8 + R11-lineage ✓ (0 contradictions). Pair-prov EXCEEDS (re-proven, not merely carried).
- Owed at R33: B2-P1 + u18-P1 close adjudication + count move (open 30→?; ZA-415 remains) + Q10 fold + T5-full remainder + R22-direct. No triage position preempted.

## (4) Verdict — R24-PENDING (R23 fallback carries)
- R24 ENOENT. No G16/percent decision on R12-close exists yet. R23 baseline (10/21 ZERO flips, G16 GO-narrow stageable-no-drop, G8 PRE-EMISSION re-scoped, ~97% HOLD dec98/enc94/ver96/pub55) carries; already A32-UPHELD per #49 (second-hand here).
- Trigger: R23's own bar "movement needs R12 GREEN, not STAGEABLE" NOW MET (R12 green) + Q10 filed (MOOT proven). R24 decides G16 qualifier narrow/drop + percent move. No verdict preempted.

## (5) Q10 + #49 cross-check — SOUND / FAITHFUL
- Q10 NUMBERS VERIFIED: N*=22 EXACT (21 RAW / 22 COMP, 1 refine closed gap); Cmin=23, 23>16 ⇒ MOOT PROVEN (RAW-max-16 < COMP-min-23, no n<=10 COMP). Framing gate ≈ saves>=5 or n>=22 floor (21 saves-4 RAW, 22 saves-5 COMP — crossover n>=18 math EXACT, not pure min-size). d06 golden 23B field-split checks (1+21=22 ✓). Leg counts 17+1+1+4+3=26/60 EXACT. (e) e5-only wall-blocked honest; (f) 4/4 COMP tok REPEAT-vs-RAW rule; (g) g1/g2 mis-specified-controls (size-correct COMP) + g3 HIT ⇒ size-driven HOLDS. ZERO HUF in 26; H1 BLOCKED, H2 partial-clean (RULE-PAD1 ✓). Gaps (i)-(iii) honest → Q11 owed.
- #49 FAITHFUL: R32 rows match R32 direct (4+1+0, open 30, 0/2). R23 rows match R23 direct (10/21, stageable-no-drop, ~97%). Q10 rows match Q10 direct (MOOT, N*/Cmin, golden, e5-only, budget 26/60, Q11). Gate delta + next-round list consistent. #49 "R12 STAGE" row SUPERSEDED by R12-filed HERE (F6).

## (6) Findings
NEW (2 minor + 2 info + 3 notes, none blocking close):
- F1 MINOR: 30-count map. R12 enumerates 30 explicitly (satisfies A32-F2 hunt in substance); explicit 25+4→30 missing-leg map owed at R33 for record clarity.
- F2 MINOR: score-to-pin map. 90/90 grouped checks vs 124 pins mapping not explicated; per-block 0-fail verifies carry the claim. Score map + MANIFEST file-verify owed for full audit (out of wall).
- F3 INFO: 10 spot vectors method-reconstructed (proven 24/24+47/47, disclosed). Refuse-agreement proven on reconstructed bytes; native identity method-inferred.
- F4 INFO: small-cap port-looser semantics NEW (oracle fail-closed @31 vs port trunc-prefix rc0). P0-opposite, minimal-form, correctly INFO/lane-owned. Carry as open CLI-cap question (G10/G18 axis), not B2.
- F5 NOTE: R12 gap (i) wall-local; R21 closed 469+8+10+3 on M36 (490/490). R33 marks CLOSED via R21 (+ PINSET-redrove REV-8), not carried.
- F6 NOTE: #49 R12-stage row SUPERSEDED by COMPVERIFY-R12 filed (close-on-green decidable R33/R24).
- F7 NOTE: Q9+Q10 combined headroom 10 iff same 60-cap (coordinator confirms per #49).
CARRIES (unchanged): C1 CC-vs-oracle homeless (T1 MAJOR, gates full G16 not B2-P1; home Q11 vs R-leg); C2 T2 frozen-leg satisfied, CC-leg rides C1; C3 M35-T5 T4-split revision (ZERO decodes); C4 T5-full remainder + R22-direct + F1-R31-B5 + T6-226; C5 unit/T5-replay-EXTENDED (G2 caveat); C6 Q10 R33-fold (N*/Cmin, MOOT, Test4-T, H-gate, Q11 HUF-forcing); C7 R7-stall + post-R11 confirmatory + wrap/M12 + L0-COMP + pins batch.

## Verdict
- R12 B2-P1-CLOSE: UPHELD (frozen-class). u18-P1 close: UPHELD (record-only rule met).
- PINSET-124: UPHELD (record-credible, 0 fails, both-directions cover).
- Triage R33: PENDING (R12 satisfies staging gate; close + counts owed). Verdict R24: PENDING (R12-GREEN trigger met; G16 + percent owed).
- Chain SOUND. Zero fabrication signals. Zero arithmetic errors. Gaps honestly stated.
