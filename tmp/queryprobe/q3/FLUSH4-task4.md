# Q3 FLUSH4 — task4 s313/u6p/M23 + skip + QF (37 oracle decodes, 0 crash/nondet)

## QC s313-maxlen re-probe (35 decodes; vector rebuilt from R5 report text)
- EXACT s313 (27B, extra ff + u32 FFFFFFFF): oracle REFUSED all 4 algs
  (e00/e01/e05/e09, ret=0). R5 oracle behavior CONFIRMED.
- u32 boundary (e05, ds=16777216): REFUSE iff u32 > 0xFFFFFFF6. Measured:
  ok {00000000? NO — see below; 00FFFFFF, 01FFFFFF, 7FFFFFFF, 80000000,
  FE000000, FF000000, FFFFFF{00,01,7F,80,C0,E0,F0,F6}} (ALL ok ret=16777216
  full-ds clamp-render); ref {FFFFFF{F7,F8,F9,FA,FB,FC,FD,FE,FF}}.
  Exact knife-edge: F6 ok / F7 ref. Gate form: u32+9 wraps u32 (i.e.
  match_len+7 wraps, len=u32+2). REFINES S3.10 "wrap MUST refuse": FD/FB
  (no +2 wrap) also refuse; huge non-top u32 (2G) ACCEPT + clamp.
- extra {FE,01,00}: all refused (small-len => short output vs ds).
- tok {06,0F}: refused.
- ds=64 analogs: wrap-FF ref (wrap-gate ds-INDEPENDENT); small-10 ref.
  bigds-small-10: ref. Only giant-non-top u32 accepts (clamp-render).
- Accepted giants render FULL ds (16777216B). Port's all-41 bytes = same
  shape Apple produces for NEARBY (non-refusing) u32 — over-accept is
  exactly the (0xFFFFFFF6, 0xFFFFFFFF] top slice.

## QD u6p-suspect + M23 confirm-or-close (oracle-side)
- CONFIRMED (expected behavior): oracle refuses s313 + top-slice; accepts +
  clamps below knife-edge. u6p direction (must-refuse) CORRECT; M23 fix must
  implement: refuse iff u32 > 0xFFFFFFF6 (this shape; outpos=1/litc=1 —
  boundary may shift with outpos, flagged followup).
- CLOSE pending battery R6 on post-M23 binary (port binaries outside
  oracle-rig wall; cannot verify port-side here).

## QB skip-iff-unused (1 script, 2 decodes — effort capped per brief)
- R8R1 m1 2->0 forge: REFUSED. Narrow question REMAINS UNTESTED (no natural
  dist0+noHuff+fo>bo shape P1 scan; single forge dead). LOW-VALUE stands.

## QF triage-P1 <=30-decode questions
- NONE available in-wall: ZA footer[1]/hdr[3] singletons need ZA corpus
  (tmp/fuzzdec, outside read-allow); U25-HUF/g2b/TOKREPEAT encoder-side
  (no oracle-decode question); trailing-shorts covered by QE.
