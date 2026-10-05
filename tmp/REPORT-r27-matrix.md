# REPORT-r27-matrix (gate timing COMPLETE; full REPORT resend per RULE-r27-matrix-batchwin)

lane: r27-r27-matrix | filed: 2026-10-05T07:41Z | claim: CLAIM-air-slot.md HELD 07:15:58Z->RELEASE-this-report

## jobs (both exit 0, uncapped gate-timing slot-holder)
- job1 air_matrix.sh pid 70590: on-box 07:19:01Z->07:29:19Z (618s). push 2041f/44MB.
- job2 PGO pid 78709: on-box 07:32:36Z->07:33:54Z (78s). gap matrix-end->PGO-submit 197s (floor OK).

## gates (all PASS, NO voids)
- matrix: SLOT-OK TREE-PIN-OK (2b7238fd4, enc 3fec8aa3/dec 0dae2df4) CORPUS-PIN-OK BUILD-rc0/warn0 ORACLE-24/24 sha 1e627ce5==R23-R26
  quiet-try0 load1 1.01, rc0, 264/264 PASS, 10/10x168/168, pin taskpolicy-t0l0 (load1 1.02-1.27), orders 5x[port apple]+5x[apple port], void0.
- bytes: IDENT=9 DIV=3 X-OK=12 XB=0 x10; DIV md5 5d68b09c==R12-R27.
- EXACT: MATRIX 24/24 + MATRIX-UPLIFT 24/24 (verbatim recompute md5 1c2551f3 + checker pair). row-audit PASS. WARMUP x24+x2, raw-warmup ABSENT.
- PGO: try-0 (1.23), enc_base ABSENT, build-port rc0/w0, build-pgo rc0/w2 (log md5 2227c2df==R21-R26), PGO-IDENT 12/12, pgoab rc0, load1 1.34-1.37.
  EXACT: PGO 24/24 + PGO-UPLIFT 24/24 (shim, rm'd). WARMUP x4, 22 PASS.
- idle-verify first-hand at submit: load 1.42->1.12, ncpu 8, 27.0.1, clang 21, 0 bench, BB NOT scanning (0.0%/0.4%, disk 0.00).

## results
- matrix: 23 SEP / 1 OV (zL0d n=64/70, same cell as R26). top-6 enc order IDENTICAL. 24/24 UNMOVED. 0 flips.
- SHIP-CONFIRM: tL5d PGO arm 904.16 in-band (+0.9%/+0.5pp) + tL9d tip +0.3/+0.2pp. HOLD: d1 868.06 above tip band + V0 119.39 above. L5-neutrality 9th round.
- PGO: 6 SEP / 18 OV (R26 5/19). mL5e flip-back SEP +5.4, tripwire-reviewed (i TRIPPED/signal, run5 drag-flag, run7 clean) STANDS. 0 slower x18. L0 ~0 x15.
- drop-1: PGO 7/17 (+mL1e; tL0e OV, R26 slower-limitation gone); matrix 0 flips. plateau 119.0 (intact).

## drops + Q/A
- drops x2 filed: DROP-r27-r27-matrix-1-matrix (anchors all-24, tL5d pair delivered+ACK'd) + -2-pgo.
- Q1 PRELIM+FORMAL consumed (extended tripwire i-iv). Q2 filed (review concurrence + drag-vs-driver), PRELIM due ~07:51Z.

## asks past (b): NONE
- batch-window (b) post-gate-serial GRANTED (RULE-r27-matrix-batchwin) — covers all remaining (tiers FULL/HOLD/FRESH/d77 gate+forensics, units x2 TRUE-scalar, smoke x2, all capped [batch]).
- ranking/land timing inputs already filed (drops in mailbox; RANKING+TSVs+LANE-draft committed ckpt e0ddb62e4 on lanes/r27-r27-matrix).
- posture: idle-park on inbox until BATCH-WINDOW call; RELEASE now for tL5d CONFIRM. remote-clean VERIFIED (matrix-ev/pgo-ev/bins/stray rm'd, 0 bench, load 1.16).

## handoff
- RELEASE: CLAIM-air-slot.md removed with this report. box FREE for tL5d (queued). my next: BATCH-WINDOW tiers -> LANE-final -> land commit -> DONE.
