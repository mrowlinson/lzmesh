# QUESTION-r2decode-2 (post-P10 decode-stage attribution)

- Lane: r2-decode (Round-2 decode family, base 401b06b2).
- Need: current decode-hotspot split per stage on text-L1/L5/L9 + mixed-L1/L5/L9
  dec (bench corpus, port side): sym-loop (meta/main round + tail) vs table
  build (u6h_build x33 substream-calls) vs literal/match materialization vs
  header/framing. HOTSPOTS-P7 H1 (sym loop 86-95% of 4/6 decodes) PREDATES
  P10-symdec (+2-5% shipped); need post-ship shares before I bet the lane on
  reader volume. Counts or samples, either fine; load-robust preferred.
- Why: if sym loop is no longer the whale (e.g. build or materialize now
  tops), my S1/V2 reader bets mis-target. Kill-or-confirm within the wave.
- Tried: own profile starting (local sample + counters); memo triangulation
  requested in parallel per mailbox protocol.
- Exhibits: lz_u6h_substream (:1437-1720) stage boundaries @401b06b2.
- Behavior-only: profiles/counts of own-source + bench corpus bytes.
