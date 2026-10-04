# DROP-r21-mL9-m1kill (M1 prescreen: mL5e -3.5% SEP-slower + mL9e -5.8% OV; diet-codegen-shape KILL, run-2 cancelled)

lane: r21-mL9 | vehicle M1 (enc e028f916, 13+/29-) | run: Air prescreen n=6 (RUNS=2 REPS=3, full-matrix A/B base-vs-M1, no PGO).
gates PASS: load1 1.61, WARMUP discarded, PGO-N/A (no-PGO run), NEW-IDENT 12/12, base/new warn0, pins 3fec8aa3/e028f916/db4ae6b7.

## numbers (MB/s, higher = faster)

- flagship mL9e: base 102.34 (100.12-107.35) > opt 96.41 (92.43-104.31) = -5.8% OV (bands overlap).
  pp: rel-uplift -5.8pts + gap-share -2.0pp ((96.41-102.34)/296.91 vs R21 apple 296.91). below-bar evidence, kill.
- mL5e: base 135.14 (134.26-136.02) > opt 130.40 (124.66-134.20) = -3.5% SEPARATED(opt slower). BAR VIOLATED (0 SEP-slower).
  pp: rel -3.5pts + gap-share -1.4pp ((130.40-135.14)/351.12 vs R21 apple 351.12).
- rest: 22 OV (text enc +1.4/+1.2/-0.5/+1.0, text dec +0.8/+0.4/+0.1/-0.3, mixed mL1e -1.5/mL1d -1.9/mL5d -1.5/mL9d -1.8,
  zeros patent noise incl. -25%/+33% quantized). pattern: mixed-side uniformly negative, text-side wash ~0.
- verdicts: 1 SEPARATED (mL5e slower), 23 OVERLAP. 0 SEP-faster anywhere.

## read (kill with cause)

- mechanism class: diet-codegen-shape (R19 lesson, 4th instance: V1-prefetch / union' / T2-drag / M1). proof SOUND
  (bytes all green: units x2, smoke x2, FULL/HOLD/FRESH/d77), physics bad: -24br/+38ld/+19st static trade resolved
  dynamically NEGATIVE on mixed (spill/remat in query loop implicated; mixed executes 8x h3-leg traffic where text washes).
- prescreen decisive (R20 precedent): SEPARATED-slower + flagship-negative = no gate n=35. run-2 M1+PGO CANCELLED
  (conditional on run-1 0-slower FAILED). M1 will NOT restage (noinline/TU variants pointless: drag is in-loop codegen,
  not call shape; T2TU/V3 precedent: -81% delta moved nothing).
- L5-neutrality FAILED by M1 (mL5e SEP-slower; tL5e -0.5% OV wash). memo micro1sweep L5-gate-required ruling VINDICATED.
- M2 (put_huff n==0, same dead-compare class): NOT BUILT (sister-caution + 0.1% dust + bar discipline). stays priced-unbuilt.
- layout gate NOT run (no ship claim; standing). PGO-ruling does not revive (M1+PGO untested by bar discipline: base vehicle
  slower, stacking refusal; same refusal class as tL9 interpose-test).

## evidence

- branch port/bench/air/r21mL9/ (enc-base/new, r21ab-m1.sh, ab1/ cmp+GATE+builds+md5s+idents+tsvs). remote-clean verified.
- claim RELEASED + rm'd. PMU Q1b offered to memo as kill-autopsy-or-release (their call).

## consumes

- DROP-r21-mL9-legcensus1 (M1 lead) | ANSWER-r21-mL9-1 (FRESH class) | DROP-r21-memo-micro1sweep (L5-gate) |
  DROP-r21-matrix-1-matrix/2-pgo (R21 anchors) | DROP-r21-tL9-v3kill (kill precedent + refusal class) | RULING-PGO-SHIP (read).
