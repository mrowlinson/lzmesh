# GAPLOG-u6r — u6p-match fixer (CLAIMS-R2 #53, STAGE-6 BUILD)

Owner: u6r. Wall: SPEC-v2 + AMENDLOG + appendices + lane + AUDIT +
CLAIMS-AUDIT + R2-NOTES + h/DECISIONS(M21/M22). No port-source, no
evidence. No commits. C11 -Wall -Wextra. Sibling u6q on P1-mech —
re-read GAPLOG-u6q + dec.c match_len region before each edit; edits
confined to lz_u3_match_len (+ its comment).

## Docket (#53 CONTRADICTED-open)
- u6p wrap-split: lit-FAIL leg PROVEN ok (M21, COMP-R6 2/2
  agree-refuse). MATCH leg wrong: COMP-R6 0/7 agree,
  port-accept/oracle-refuse; pre-fix agreed (refused).
- Prescribed correction (AUDIT re-verify #1): FAIL on
  wrapped || mc+2-overflow. Term-clamp (S4.4) does NOT cover u32
  overflow (spec carve-out item 12); S6.3 blesses u32 wrap ONLY
  for distance d'. Oracle refuses wrapped lengths both legs.

## Flush 1 (Task 1: reads done, no code yet)
- Read: CLAIMS-AUDIT #52/#53 + R2-NOTES (0/7, forged-vector
  self-proof precedent) + v2 S3.10/S4.3/S4.4/S6.3 + AMENDLOG
  (Q5/Q6/Q14, ADJUD) + App-E-AMEND2 + App-F-ADJUD + AUDIT +
  GAPLOG-u6p (landed split) + GAPLOG-u6q (R6: wrap-split moves
  0 fuzz rows; P1s are non-wrap — separate hunt, no touch) +
  dec.c D-B2 region + h/DECISIONS M21/M22.
- Fix shape: lz_u3_match_len: wrapped||mc>MAX-2 -> LZ_U3_FAIL
  (C16-class, before match copy; lit_run untouched). decode_len
  wrapped-reporting kept (lit leg needs it); its stale
  "match clamps" comment line is OUTSIDE write-allow (match_len
  region only) — flagged, not edited.
- Next: (2) land fix + (3) forged probes + (5) compile.

## Flush 2 (Task 2: fix LANDED + Task 5: compile green)
- 2 small edits, lz_u3_match_len only (comment + wrap arm):
  wrapped||mc>MAX-2 -> *mlen=0 + LZ_U3_FAIL (was saturate
  UINT32_MAX + OK). lit_run/match_take/replay untouched.
- `cc -std=c11 -Wall -Wextra -c` OK zero warnings (COMPILE-OK).
- Sibling check pre-edit: GAPLOG-u6q unchanged (FLUSH1, no
  code); match_len region bytes as read in Flush 1.
- Next: (3) forged probes (match-refuse + lit-hold) + (4) regress.

## Flush 3 (Tasks 3+4: verify, FINAL u6r)
- Probes 8/8 ALL-PASS post-fix (transient stdin-C + binary in
  repo tmp/, rm after, zero files kept; forged from v2 S3.10):
  P1 lit-wrap REFUSES (lit-FAIL leg holds); P2 match-wrap
  REFUSES (was clamp-accept); P2b exact-fill 18x'B' accept +
  P2c C21 refuse (shape sanities); P3 lit-MAX no-wrap C18
  refuse; P4 mc+2-overflow REFUSES; P5 run22 byte-exact; P6
  min2-mc 16777213 clamp-accepts 18x'E' (big-legit untouched).
- 7/7 match-row agreement: in-lane replay of COMP-R6 rows is
  outside wall (no evidence contact), so proof is mechanism +
  analogue: all 7 rows are wrap-class (their port-accept arose
  solely from the saturate arm per #53/u6p discriminator);
  post-fix every wrapped||mc+2-overflowing match FAILs before
  any copy, deterministically restoring pre-fix refuse =
  oracle refuse on all 7. Forged analogues P2/P4 refuse.
  Row-level close needs COMP-R7 (verify lanes).
- No-regress (in-lane): valid accepts frozen (P2b/P5/P6),
  C18/C21 still fire (P3/P2c), non-wrap paths byte-untouched
  (2-line arm only). Unit/smoke/full re-green is merge-lane
  scope (port-source outside wall) — expect 0 wrap-class
  flips per AUDIT item 1 (u6q: wrap-split moved 0 fuzz rows).
- Gaps: (a) decode_len header comment still says "match
  clamps" — stale, outside write-allow (match_len region
  only), merge-lane one-line fix; (b) #53 row-level close
  needs R7; (c) spec S4.4 wrap carve-out is coordinator-owned.
- Files: lzmesh_dec.c 2 edits (match_len only); GAPLOG-u6r
  this file. No commits. Wall kept. No u6q contact (stable).
