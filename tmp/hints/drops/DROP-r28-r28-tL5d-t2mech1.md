# DROP-r28-r28-tL5d-t2mech1 (T2: put-path EXONERATED interim; BP-residency leads for 19us; phase-split decides)

lane: r28-r28-tL5d | builds on leanprice1 + t2design1 + mL9-t3poskill1.

## put-path exoneration (interim, PGO-confirm owed via shared memo rig)

- mL9 T3 (-O2 -S, R28 base): pos promoted (0 in-loop traffic), ctab build
  NEON-vectorized, per-put = 4 L1 mem round-trip (ldr nbits/acc + str acc/
  nbits) + drain +5. SROA-dead (R27 FORMAL Q1b). no benefit-sign sub-site.
- magnitude: 131K puts x 4 L1-mem x ~1ns ~= 0.5us vs gap 19us. put D-traffic
  CANNOT carry the gap (38x short). drain-BP already killed (~50ns).
- verdict: warmed gap does NOT live in put_l0 body (interim; firms at memo
  PGO spill census). T2 lottery ticket moves to solve-side warmth.

## revised lead: BP/history residency in data-dependent control

- 2nd-use (std) vs 8th-use (warmed): BP/history for solve sort/heap/table
  branches deeply trained only in warmed. magnitude FITS: ~50K solve
  branches/use x ~10% extra miss x ~15c ~= 75Kc ~= 23us ~ gap 19us.
- flavor (mixed full-alphabet sort vs text skewed/predictable) + decode-cell
  gap (mL1d replay-branch diversity) both consistent. D-residency demoted
  to co-lead (same order, needs PMU to split: branch-miss vs LLC-miss).
- capturable-cold? BP-history is NOT prefetchable; vehicle would need
  branchless/regularized solve (deep water, unpriced) — phase-split first.

## phase-split pre-reg STANDS (t2design1), decision table sharpened

- gap-in-solve-BP => solve-regularize hunt (price before burn; likely HOLD).
- gap-in-emit-put => REOPEN put vehicle (contradicts static; trust bed).
- gap-vanishes => Heisenberg; PMU fallback.

## consumes

- DROP-r28-mL9-t3poskill1 (put -S; READ+used) + mL9 ACK msg m1791206864
  (shared rig accepted) + DROP-r28-flex2-stackmath1 (enc IDENT skimmed:
  R27 encode prices carry; no action).
