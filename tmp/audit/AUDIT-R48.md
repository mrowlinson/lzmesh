# AUDIT-R48 — Q15 + PUBLISH-R6 grade (Q15-ANSWERS + PUBLISH-R6 + R44 + #73)

Wall: sibling ONLY (Q15-ANSWERS + PUBLISH-R6 + REFRESH44-NOTES + MAILBOX
tail #73). No main LZMESH, no evidence, no .c. No commits.
Triage note: REFRESH44-NOTES.md PRESENT (read direct, not R43-fallback).

## (1) Q15 basis — UPHELD (5/5, rule kept, caveats honest)

- 5/5 filed? YES. Legs p/q/r/s/t done, 7/7 vecs rt-ok, 7/7 reruns
  byte-ident. FLUSH1 p+q, FLUSH2 r/s/t.
- Input+output rule kept? YES, with F2 caveat. p/q/r/t5a full IN+OUT
  hex in-wall. d8/d9/t5b inputs repetition-notation in-wall, full hex
  in res_q15_{s,t}.json (out of audit wall). Notation exact
  (8-block x63, 9-block x56, 51-block x10); accept, direct-verify R31.
- e5-exact? YES. Leg p pins layout C exactly (whole-block x10 order
  per run_q11.py L52), re-encode reproduces Q11-REQUEST L16 profile
  (44 RAW lits + 2 matches, 80B) EXACTLY. Cross-refs out-of-wall but
  filed bytes self-contained + rerun-ident corroborates.
- h1-regen-IDENT? YES. Seed-7 SHUF recipe reproduces filed Q11 h1
  402B golden byte-ident via programmatic compare (claim accepted;
  determinism corroborated rerun-ident). Input bytes now filed first
  time alongside output.
- 43B-caveat honest? YES. Defined-golden C[0:43] COMP-30B filed as
  unblock; original pack2 43B-body source still parent-owed stated;
  43B-is-not-e5-body (59B) stated. No overclaim.
- d8/d9? Boundary VISIBLE and sound: d8 bo==fo=25 out-36B vs d9
  bo=26 fo=31 out-42B (+6B/+5B region). Fresh analogs (Q7 walled)
  honestly scoped; symbolic predictions parent-side, ungraded here.
- 2nd-T5? Shape class CONFIRMED: t5a RAW 57B=n+6 exact; t5b COMP 84B
  counts IDENTICAL to h6 + 12B tail shared verbatim (Q11 L164
  out-of-wall, filed bytes self-contained).
- Budget? YES. 14 encodes / 30 (7 vecs x2), headroom 16. Sound.

## (2) PUBLISH-R6 — UPHELD (NO-right, G8 sound, text accurate)

- NO-right? YES. 10/11 zero flips, B1+B5 gate, P0 regrind-gated,
  G8 lane-grade != verdict grade, THREE hard-blockers stand. NO held.
- G8 lane-grade move sound? YES. PRE-EMISSION -> EMISSION-LIVE
  lane-grade on pack7 5/7 IDENT (every covered-shape golden) + 14/14
  battery + #72 triage-record; verdict-grade explicitly owed R31;
  T5-shape/HUF/e5?/Q15 gaps carried. No overclaim.
- Text-moves accurate? YES (spot-checked vs #73 pack7 rows): d06
  23B, f1 29B, f2 32B, f3 49B, f4 25B; 14/14 battery; h6 516B RAW
  vs 84B COMP; Q15 5 asks listed. G5/G6 R30-convergent moves (TAIL-
  SUBSTANTIAL, vehicle MOOT) match #72/#73 lines. No text fault.
- M38-commit note? YES. §5 accurate: 549d27ab staged-uncommitted,
  not git repo, parent-owed; H4 +49/-0; single-freeze extended R23;
  post-freeze-edit voids proofs. Converges R44 carry + #73.
- Sequencing (no fault): R6 basis = R5+R23+R30+pack7+#72; predates
  #73 + Q15-ANSWERS + R44. Next refresh folds all three (see F5).

## (3) Triage R44 — PRESENT, SOUND, predates #73 (carries ride R45)

- R44 folds pack7/A46/R2/ENC-VERIFY-R1 DIRECT FIRST + #72 intake;
  open 30 HOLDS, every fold net-0, zero new rows. Grade split 4+1+0
  exact. P0 TAIL-SUBSTANTIAL regrind-gated; #53/#58 STANDS; N5-phrase
  + post-GREEN-split + H41-extends carried; L0-COMP posture clean.
- R44 does NOT fold A47 / #73 / H44-packet-7 / Q15 (all postdate its
  window — sequencing, no fault). #73-item-4 R44-owns list (A47-fold
  + H44-reconcile + F3/F6-booking split + g4/g5-label fix) therefore
  RIDES R45 (see F4). R44 keeps H41-EXTENDS framing; H44-reconcile
  (adopt H44-owns, retire H41-extends-R42) owed R45.
- R44 rerun-8 nit (F6): "PUBLISH-R6 preview after REGRIND-GREEN +
  R31" — R6 already filed; preview language overtaken. Wording-only.

## (4) NEW findings (6 INFO, 0 faults, 0 refutes)

- F1 (scope): Q15-ANSWERS = pack7 5 legs ONLY. Full Q15-ROUND
  remainder still owed: gap-i 9-pair spot + F4 1-decode headroom-7 +
  F3 19-vec replay + Q13-1B WATCH-record + tc14 1-probe. Never cite
  Q15-ROUND complete. Owner: queryprobe/runner.
- F2 (verify-owed): d8/d9/t5b full input hex lives in res_q15 JSON
  out-of-wall; in-wall repetition-notation accepted exact. Byte-
  compare direct-verify rides R31/parse-pack.
- F3 (sequencing): Q15 filed pre-REGRIND-GREEN vs R44/#73 "AFTER
  REGRIND-GREEN preferred". "Preferred" not "required"; oracle
  probes independent of regrind. No violation. Triage confirms Q15
  pack7-asks count as satisfied (all 5 answered).
- F4 (triage-carry): A47-fold + H44-reconcile + F3/F6-booking split +
  g4/g5-label fix ride R45 (R44 window predates #73/A47/H44-packet).
- F5 (publish-carry): next publish refresh folds #73 + Q15-ANSWERS +
  R44. G8 UP-pressure: Q15 (1)+(2) delivered, identity can move past
  5/7 at parse pack (R6 blocker-3 gate lifted evidence-side);
  enc94 re-derives R31. Publish stays NO (B1+B5 + P0 + payload).
- F6 (nit): R44 rerun-8 "PUBLISH-R6 preview" wording overtaken
  (R6 filed). Fix at next triage touch, wording-only.

## Carry-overs (unchanged priority)

TAIL-REGRIND TOP (sole P0) + R31 owns post-GREEN grade (now also
Q15-grade + pack7-identity grade + ENC-VERIFY fold) + Q11-CONSUME
parse remainder (T5-shape COMP emission biggest lever + HUF payload
+ H3 + ib1-trunc + U3/PAD1) + Q15-ROUND remainder (F1) + R45 triage
(F4) + A48-scope NEXT (this audit closes Q15/R6/R44-window only) +
H45 packet + R1/R2/PINSET-DIRECT + M38 re-round + INFO-2 + F4-exhibit
+ F3 + #53/#58 STANDS + M38-commit parent-owed + cleanup HELD.

## Verdict

Q15 SOUND (5/5, rule kept, honest caveats, budget clean). PUBLISH-R6
SOUND (NO-right, G8 lane-grade move sound, text accurate, M38 note
correct). R44 SOUND in-window (predates #73, carries ride R45).
0 faults, 0 refutes, 6 INFO. No color moves (verdict owns grade).
