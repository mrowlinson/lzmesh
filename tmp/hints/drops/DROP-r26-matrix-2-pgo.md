# DROP-r26-matrix-2-pgo (PGO reprice 5 SEP / 19 OV; mL5e SEP->OV tail flip; 0 slower x17; plateau 119.31)

lane: r26-matrix | base 3acc740e6. Air --ab n=70 exit 0, 79s submit->end, gates green (try-0 1.04, builds rc0, port-warn 0, pgo-warn 2 byte-identical log 2227c2df, PGO-IDENT 12/12, 22 gate PASS + WARMUP x4, 20/20x168 rows, pin uniform, load1 1.30-1.59, 0 refusals, enc_base ABSENT).
EXACT: PGO values+verdicts 24/24 + uplifts 24/24 (shim + verbatim checker pair).

## verdicts

- HEADLINE: R25 6 SEP - mL5e = 5 SEP. uplifts: tL1e +10.2 / tL5e +4.7 / tL9e +4.1 / tL5d +7.9 / tL9d +8.2.
- 0 slower = 17th straight 0-slower round.
- mL5e SEP->OV +5.1 (was +5.4 SEP): opt lo 141.31 < base hi 142.21, overlap 0.90, suspect-opt:run5 (dropping run5 separates; single-run low tail). noise mirror of mL9e R24->R25 flip. verdict OV stands on primary.
- tL5d SEP +7.9 (was +8.4; base 830.56, opt 896.06). tL9d SEP +8.2 (was +8.4; base 825.08, opt 892.86).
- mL9e OV +3.9 (was +4.2 OV). mL1e OV +4.6 suspect-opt:run1 (was +4.3). tL1d OV +4.5 (was +4.7). mL9d OV +7.0 (was +7.7). mL5d OV +9.3 (was +8.6). L0 PGO ~0 14th round (tL0e -1.3 / mL0e -2.5 OV). zL0d n=63/68 floor; zeros encs +0.0 OV (R25 zL9e +2.5 hop gone).

## drop-1 secondaries (std primary + drop-1 secondary)

- PGO drop-1: 8 SEP / 16 OV (std 5 + tL1d +4.5 + mL1e +4.5 + tL0e -1.2 SEP-slower).
- tL0e slower = PGO-inherited L0 lean (enc identical both arms) => flagged limitation per RULING-L0-DROP1-ENCODE rule 1, NOT veto (std primary clean). same as R25.
- mL5e drop-1 stays OV (+5.0, suspect-opt:run5 persists); mL9e drop-1 OV +4.0 (suspect-opt:run7).

## plateau + L5

- plateau re-derived per tip: mL9e opt rep-ramp 114.16 117.59 118.20 115.15 118.26 119.11 119.50, top-2 avg 119.31 (~119.3; R25 119.53). base tops ~114. mechanism intact.
- L5 PGO: tL5e SEP +4.7 / tL5d SEP +7.9 / mL5e OV +5.1 (flip, no regression) / mL5d OV +9.3. no PGO regression. HELD.

## consumes

- RANKING-R25 PGO section + r25-cmp-pgo.txt (mechanical row join) + RULING-PGO-SHIP + RULING-L0-DROP1-ENCODE + DROP-r26-matrix-1-matrix (anchors).
