# DROP-r22-mL9-micro23 (M2 built+gated-smoke + M3 FRESH ticket i5ts write-only; stack vehicle M23)

lane: r22-mL9 | base 2c5fc993f enc 3fec8aa3. rig: NVME waves/r22-mL9/m2/ (patchers + bins). no Air burned.

## M2 (put_huff n==0 delete, R21-priced, now BUILT)

- variant enc 04dd7b90 (2-line delete + comment). builds warn0. pins EXACT 79169/32708 + md5 efdcda5b match.
- smoke (superset 4 selectors): 4928/0 PASS base-vs-m2 (429s). FULL/HOLD/FRESH/d77/units queued.
- price stands ~0.1-0.2% (R21 putcensus1 + memo ADD1 SOUND-PENDING-GATES; gates now running).

## M3 (FRESH: i5ts take-start bitmap write-only -> calloc>malloc)

- proof (source-complete): i5ts calloc'd L13992 + written L14004/L14765 + NEVER read: sole receivers i5_direct (L13029 void) + i5_flood (L13299 void); TC-gate snapshot ho_tc has ZERO consumers (reader legs removed Z-S13TAKE, L12964 comment stale); full-file grep: 0 `i5ts[` reads. holds under all env configs (no reader code exists to arm).
- variant enc cf2429be (one-word calloc>malloc + proof comment). OOM behavior IDENTICAL (same NULL check + free pairing). L9-only alloc: L5-neutral by construction.
- pins EXACT 79169/32708. price ~0.1-0.4% L9-enc (128KB/256KB zeroing dropped; memo memset1 family anchor 0.4% for 640KB).
- scope note: siblings live (i5v/i5m/ycon/ywin all have default-config readers; yf_svisg default ON). ONLY i5ts dead.

## M23 stack vehicle (M2+M3, enc be2b624b)

- builds warn0, pins EXACT, -S file 76994>76990 (-4). smoke running. stack math (rel-pts mL9e): PGO-drop1 ~4.4 + T2 ~0.4 + M3 ~0.1-0.4 + M2 ~0.1-0.2 ~= 5.0-5.4 IF all real+additive (each needs Air proof; razor).
- Q2 filed to memo (M3 soundness read-across + stack sanity).

## consumes

- DROP-r21-mL9-putcensus1 (M2 price) | ANSWER-r21-mL9-1-ADD1 (M2 sound-pending) | DROP-r22-memo-memset1 (family anchor + Q3 reframe) | ANSWER-r22-mL9-1-Q3 (calloc>malloc direction) | enc.c L12784-14806 (proof).
