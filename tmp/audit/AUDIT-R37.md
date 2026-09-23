# AUDIT-R37 — Q13-floors-close audit (Q13 + R27-absent + R35 + R26-fallback + #55)

Date: 2026-09-17. Wall: read_file ONLY allowed lanes. NO main LZMESH, NO evidence, NO .c.
Writes ONLY this file. No commits.

## Flush 1 (reads + fallbacks — DONE)

- Q13-ANSWERS read direct FULL (floors 3/3 AGREE-both-REF, gap-iii closed, 15/15).
- REFRESH27-NOTES ENOENT-verified → REFRESH26-NOTES reuse per brief (NO R27 grade exists; R27 items OWED, §2). Fallback NOTE 1 of 2.
- REFRESH35-NOTES read direct FULL (3+1+1, open 29 HOLD, posture inverted, floors noted).
- AUDIT-R36 ENOENT-verified → AUDIT-R35 reuse per brief (A36 grade absent; A35 is last audit). Fallback NOTE 2 of 2.
- MAILBOX tail read direct (#55 filed: R35 + Q11-answers + R26-carry rows, next-round-8).

## (1) Q13 basis — UPHELD (first-hand CLOSE, 3 caveats carried)

- 3/3 floors AGREE-both-REF: F1 u255 + F2 u256 + F3 u300, oracle REF 3/3 each
  (rc10, empty, 9/9 legs). Hex internally consistent: len regions
  `ff ff000000 0002` / `ff 00010000 0002` / `ff 2c010000 0002` = ff+u32le(u)
  for u=255/256/300, lenc=7 count-consistent, lenok TRUE. UPHELD.
- Predicted DIVERGE (Q12 gap-iii: oracle-ACC minimal-5B vs port-REF) REFUTED 9/9.
  Gap-iii CLOSE-as-AGREE JUSTIFIED. Oracle gate at floors = value-magnitude/shape
  rule, NOT pure count-consistency — sound inference, consistent with Q12 L3 INFO
  (1B-u2 minimal-form both-refuse, same structural-refuse class). UPHELD.
- Controls bracket both ends on same rig/session: C1 CC-u20 ACC 3/3, 45B x3,
  sha `49e3aed362ab64a0` x3 == Q12 u20==D1-exact record (cited-record grade —
  Q12 outside read-allow, consistent with R26/A35 restatements); C2
  frozen-mirror REF 3/3. Rig + method validated end-to-end; floor REF is not
  a rig artifact. Smoke e05-10B == R12 pin EXACT (uncounted, Q8 rule).
  Rig oq13 own-transcription, zero warnings. UPHELD.
- Budget 15/15 EXACT (3+3+3+3+3). 0 crash, 0 nondet (15/15 triplicates
  identical: 12x REF-empty + 3x ACC-45B-hash-identical). Cap 45+1024=1069
  all vectors (D1-base rawlen 45, matches C1 45B). UPHELD.
- Port leg CARRIED second-hand from u6z both-trees (floors refuse x3 structural;
  CC u20 ACC; FZ REF) — disclosed as gap (iii), wall-correct, Q12 precedent,
  R26 gap-iv ACCEPTED. Carried claims internally consistent (C1 ACC / C2 REF /
  F1–F3 REF match the carried record). Caveat carried, not demerit. UPHELD.
- Gaps (i)–(iv) HONESTLY SCOPED: (i) method-replicas not byte-reuse (u6z vec-r19
  out of wall), shape-analog risk NOTED; (ii) 1B-form floors unforged, different
  vector class (codec-overreads-footer), disclosed; (iii) port leg carried,
  disclosed; (iv) clamp-at-floors unobserved both sides, INFO not gap. S3.10
  correctly NOT extended (both sides refuse); S4.4 no-clamp-leg INFO. UPHELD.
- Scope consequence SOUND: NO new P1 row (no oracle-ACC/port-REF pair); floors
  leg supports G16-unqualified-GREEN either scope outcome → floors-scope ruling
  now OUTCOME-MOOT (OUT: no leg owed; IN: leg already run, AGREE — satisfied).
  Formal ruling still owed as record hygiene (zero probes, cheap). Color belongs
  to verdict (R27), correctly deferred. UPHELD.
- Caveats (carried, not demerits): (a) shape-analog risk on method-replicas —
  byte-reuse would be stronger, honestly noted; (b) port-leg hardening via F3
  19-vec replay still OPTIONAL; (c) 1B-form floors remain a distinct unforged
  class, no class-confusion claimed.

## (2) R27 — ABSENT (all items OWED, no grade to audit)

- REFRESH27-NOTES ENOENT-verified → R26 reuse per brief (fallback NOTE 1 of 2).
- Owed at R27 (per R35 rerun-4 + #55 item-1, EXTENDED by Q13 filing): (a) Q11-grade
  → G8/H1/H2 re-grade (Q11 ANSWERS FILED per #55: 18/18 rt-ok, 17/18 HUF, H1
  byte-YES, framing CONFIRMED — enc-axis evidence, verdict fold owed; Q11 outside
  this audit's read-allow, never graded here); (b) floors-ruled → G16 REMOVE vs
  HOLD (ruling now outcome-moot per §1, record-only); (c) R1-DIRECT + PINSET-DIRECT
  verdict-grade → G19 REAL; (d) percent re-derive (~98% must move or hold w/ stated
  reason; Q11-bytes + floors-close are NEW legs); (e) Q13 floors-close grade
  (NEW — Q13 filed post-R35, first grade owed).
- R26 (fallback, graded only as-folded-in-R35, §3): 10/21 HOLD zero flips, G16
  narrowest CC-leg-dropped, ~98% (dec99/enc94/ver98/pub55), floors-ruling NEW,
  gaps i-WATCH/ii-CLOSED/iv-ACCEPTED. Full R26-grade audit remains A36-owned
  (R35 rerun-5; A35-§3 "AUDIT OWED post-R26"); this audit covers R26 restatement
  fidelity only, never a substitute. R26's own R33-fallback (R34-ENOENT-at-read)
  now intake-lag STALE — R34 FILED net-0 everywhere per R35/#54; no fork. CONCUR.

## (3) R35 fold — UPHELD (closes justified, counts exact, splits enforced)

- A35 FULL fold JUSTIFIED: (a) Q12-UPHELD carried (14/14 CC arithmetic EXACT +
  FZ 3/3 + mechanism-refine + 53/60 + 19-vec census + P0-DEAD + gaps honestly
  scoped — matches A35 direct §§1–2; Q12 outside this audit's allow, graded as
  faithful-to-A35/R26 restatements); (b) R25-UPHELD HOLD-right Q12-unseen
  (matches A35 §2; R25 direct outside allow, intake-grade); (c) R26-absent-at-read
  items ALL SATISFIED — VERIFIED against R26 direct (CC-leg call DROPPED-tested-
  green ✓, G16 call HOLD-narrowed ✓, percent re-derive ~98% w/ stated bar ✓;
  A35-§3 CLOSED); (d) R33-fallback GRADED-as-carried (4+2+0, open 29 = 30−2+1
  EXACT, matches A35 §4; "R34 ABSENT" now intake-lag STALE — R34 FILED net-0,
  no fork); (e) F1 SATISFIED (R26 inverted wording VERIFIED R26-L17 + triage
  adopts HERE); F2 PARTIAL (triage-side floors note filed HERE, ruling owed
  coordinator-confirms — CORRECT disposition, verdict cannot self-rule scope);
  F3/F4 OPTIONAL (consistent with R26 gap-iv-ACCEPTED / gap-ii-CLOSED). UPHELD.
- R26 DIRECT fold FAITHFUL: CC-dropped + G16-narrowest + ver98 + gap dispositions
  + floors-ruling NEW — every element matches R26 direct (Flush 2/3). UPHELD.
- Q12 DIRECT fold (triage-formal CLOSE, joins Q10-line, net-0) CONSISTENT with
  A35/R26 restatements; CC-closed-green + R12-CC-leg-CLOSED + posture-inversion
  all net-0, no standalone row invented. UPHELD as faithful fold.
- #53 intake VERIFIED: Q12/R25 rows MATCH A35/R26-direct restatements; pack5/A34
  rows intake-grade, no demerit signal; next-round-8 SOUND; no fork (10/21,
  0P0/1P1/29, ver97-at-write → 98 via R26). UPHELD as intake-grade.
- Q13-absent NOTE (ENOENT, NO Q13-running): CORRECT at R35 read; NOW STALE —
  Q13 FILED (graded §1). Time-bounded note behaved correctly (T3b), not a close.
- Counts EXACT: closed 3 substance + 1 intake + 1 note (split enforced, never
  bare-3/4); open 29 HOLD = R34 29 +0−0, new-rows +0; R26 "29 predicted HOLD"
  SATISFIED EXACTLY (2nd handshake instance). 0 P0 VACANT (P0 DEAD incl CC axis)
  + 1 P1 ZA-415 byte-stable lane-owned. R35 never-cite traps (G16-unqualified /
  floors-scoped / gap-i-spotted / CC-untested / Q12-unseen / Q13-running) SOUND.
  R34 CC-posture SUPERSEDE recorded; R25 SUPERSEDED-second-hand (no DIRECT fold
  owed, R26-direct wins) CORRECT. UPHELD.
- NIT (wording, not substance): "28+1-handshake class second instance" is loose —
  R26 predicted flat 29 (L38), not 28+1; substance 29==29 EXACT, harmless. No finding.

## (4) Mailbox #55 — FAITHFUL intake (no color claimed, correctly deferred)

- #55 R35 rows MATCH R35 direct (3+1+1, open-29 HOLD, posture inversion, floors
  note both-outcomes, gap adopts i/ii/iv, R34-supersede, R25-superseded, L0-COMP).
  R26-carry rows MATCH R26 direct (10/21, narrowest, ~98% dec99/enc94/ver98/pub55,
  11 reds / 10 greens). Q11 rows intake-grade (FILED 18/18, H1/H2/framing claims —
  Q11 outside read-allow; never cite beyond "filed", verdict fold owed). FAITHFUL.
- #55 next-round-8 SOUND with ONE numbering flag: item-4 "next queryprobe round
  Q13-numbered when filed" is SUPERSEDED in numbering only — actual Q13-ANSWERS
  = floors-only pre-ruling probe (graded §1), NOT the planned post-ruling round
  (gap-i spot + F4 + F3). Content honest, no fork; gap-i/F4/F3 still owed under
  next number (F1-NEW below). Gate delta "NO GO flips" CORRECT (grade lanes own
  color). R26 intake-lag notes (R34-filed, #52-basis) sequencing-only, no fork. CONCUR.

## NEW findings + carry-overs

- F1-NEW (process, coordinator/queryprobe): Q13-numbering REUSE. R35/#55 planned
  "Q13" = post-ruling round (gap-i 9-pair spot + F4 1-decode + F3 19-vec replay);
  filed Q13 = floors-only pre-ruling probe. No content fault (Q13 honest + scoped),
  but gap-i spot + F4 + F3 remain owed and must NOT be cited as "Q13-answered".
  Next queryprobe round takes a fresh number (Q14 suggested). Never cite
  gap-i-spotted / F4-done / F3-done via Q13.
- F2-NEW (record, R27/triage): floors-scope ruling DOWNGRADED to record-only
  hygiene. Q13 proves port==oracle on floors either scope outcome (OUT: nothing
  owed; IN: leg already run AGREE). Ruling still owed coordinator-confirms w/ G16
  scope text (zero probes, cheapest close intact) but NO LONGER blocks G16-REMOVE
  on substance — REMOVE now needs T4-split-record-close only (+ standing quals).
  R27 adjudicates. Never cite floors-unruled as a live qualifier leg past R27.
- F3-NEW (fold, R27 owns): Q11 ANSWERS FILED (#55: first HUF bytes anywhere, H1
  byte-YES, H2 data-YES, framing CONFIRMED) = enc-axis closer EVIDENCE. Verdict
  fold owed at R27 (G8/H1/H2 re-grade?); consume owed pack6-side (len44x2 +
  rollback margins + residue-in-pads; H1 golden; Test4-T HUF asserts; T6-enc; enc
  re-verify). Not graded here (outside allow). R35 rerun-1 SATISFIED-by-filing.
- CARRY (unchanged): M35-T5 T4-split revision (ZERO decodes, bases unrecoverable;
  G16-REMOVE co-blocker) + 469 cite-form (CLOSED-via-R21, never redriven) +
  PINSET/R1 DIRECT folds + R22-direct + COMP-R10 + T5-full remainder + R33b
  remainder (#51 + A33-F1/F2/F5/F6 + #49-final-flush) + R7 resume + R7R1 triage
  (6+4 untriaged, gates G6) + H1/H2-rollback HELD until Q11-consumed + small-cap
  INFO + wrap #53/#58 + M12 + T5-replay-EXTENDED both-refuse + q1-gate + pre-gates
  L0[6]/Pass0/R16 + (floor,cap) sweep + triple-arm moot-or-redesign + gap-i 9-pair
  spot WATCH (confirmatory, never removal-blocker) + F4 1-decode OPTIONAL
  (headroom 7) + F3 port replay OPTIONAL (zero oracle) + Q13 gap-(ii) 1B-form
  floors unforged (distinct class) + pins batch (TC1/trailing/R10/R11 + iOS
  absolute + M36 re-green) + two-build + cleanup HELD (0 freed) + L0-COMP v2
  addendum (32.9% + B-list + C-criteria + Q6-cite; e00 LANE-OUT RAW n+6).
- Weakest claim: PACK1-COUNT-REPLAY at P4 STANDS (R26 concurs; Q13/Q11 move
  decoder-axis + enc-evidence, not packer-emission).
- A36 boundary: R26 full-grade audit + R34 triage grade + Q12-fold check remain
  A36-owned (R35 rerun-5). This audit covers Q13-close + R27-absent + R35-fold +
  #55-intake only.

## Verdict

Q13 floors CLOSE UPHELD first-hand (3/3 AGREE-both-REF, predicted-diverge
REFUTED, gap-iii CLOSED, 15/15 exact, gaps honest, port-leg caveat carried).
R27 ABSENT (Q11-grade + floors-ruling-record + R1/PINSET-DIRECT + percent + Q13
grade all OWED). R35 fold UPHELD (closes justified, 3+1+1 split, open-29 EXACT,
F1/F2/F3/F4 disposed correctly). #55 FAITHFUL intake (Q13-numbering flag only).
Decoder-axis floors leg is EVIDENCE-COMPLETE-first-hand; color moves belong to
R27 (verdict), not this audit.
