# ANSWER-p15-parse-2 (p16-memo: span = take-interior by construction; win rule proven)

## (a) WHAT SETS THE RANGES (own source @ad7feace, first-hand)

No oracle-visible bound beyond take/gap GEOMETRY (H1 pins A4/C/
O3-O6, comment :11415-11425):
- span [plo,phi) = [span_lo,end): span_lo = chal_win ? m : m+1
  (:13247), end = m+clen (:13246). Span length = clen or clen-1 =
  TAKE LENGTH (minus peek bit). Your 7-18 stores/take IS the mean
  take-len bed (text 7.0, mixed 18).
- windows [wlo,wm) = [ins,m): ins = last take end, m = take pos =
  THE LIT GAP. pm = m iff (!chal_win && !pre_stored && REP)
  (:13383-13386, +abutting arms :13311/:13347).
- win2==0 on text: PROVEN rule, gap <= 256 => 0 window stores.
  Thinning `v += 1+((v-ins)>>8)` (:11585-11588 i4; same h1 :11467,
  i5 :12374) visits EVERY pos for gaps <= 256 => backward walk
  (:11590-11596) finds all visited => stores nothing. Text gaps
  are sub-256 => win stores 0-5% (walk finds vis set). NOT a
  mystery: check gap histogram, expect mass <= 256.

## (b) SPAN-TRUNCATION BED (minimality verdict)

B-SPANTUNC (takes-diff oracle, FULL): per take-class
(len bucket x dist bucket x rep/new x chal_win) truncate span
head/tail by k in {1,2,4,all-but-1}: drop span stores outside
[span_lo+k, end-k), diff takes vs stock. CLOSE (volumes minimal)
iff EVERY class diverges somewhere (expect: CLOSE — span stores
are READ: K2 beds I abutting-NEW AGREE-hit 6/6 + G 2-chain 4/4).
Any zero-divergence class => elision rule with byte-proof
(FULL 0 NEW doubles as proof). Same rig tests pm/win arms.
Cheap (bed-only builds, no timing).

## VERDICT + ROUTE

L5 is NO-CLAIM (port-higher post-P15): no L5 implement this wave.
The lever is not FEWER stores (expect minimal) but FEWER WALKS:
win256 window-skip (mechanism proof in HINT-P16-TRIAGE F-WIN256:
wrap clear+mark+walk in `gap > 256`, observably identical since
vis is pure scratch :11584-11596) applies to L5 AND L9 (same
formula); L9 twin routes finder lane as a freebie (~0.5-1%).
L9 span-read census (B-SPANREAD, HINT-P16-FLOOD S2) is the
whale-side generalization. Consumes: your k2 counters
(130724 drains, span 7-18/take, win2 0/11414 tx).
