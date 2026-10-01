# QUESTION-r2enc9-2: shave-key drill (strict-h positions + hash-win len/dist joint)

lane: r2-enc9 | base: lanes/lane-4 @401b06b2 | step: post-A4 compare-shave design
need: BEHAVIOR beds + numbers, hardest first:
  (a) strict-h position list (the 39+44+5+6 ms from ANSWER-r2enc9-1 sec1):
      input id + m + clen/cdist + hlen/hdist per strict-h win, text+ mixed,
      L5+L9. Purpose: pin WHERE the only duel-decided hash reads sit (every
      other hash win is coverable without the rep legs losing — shave must
      preserve exactly these).
  (b) per-duel len/dist JOINT on hash@+1 wins (text-L5/L9 + mixed-L5/L9):
      joint histogram of (clen-n1len, cdist, n1dist) with the Q=4 blowout
      flag from ANSWER-1 sec2 buckets. Purpose: pick an exact-decision
      shave key (bound checked before full duel math, rest-duel fallback)
      with a bedded cover rate, never a heuristic.
  (c) m=58059 boundary-shape drill (shared L5+L9 non-transfer, hardest duel
      position this corpus): oracle-vs-port take neighbors + boundary
      geometry (prefix-P x L x d class per HINT-P30-CHAINADJUD sec2).
      Purpose: keep the shave boundary-duel-safe by construction.
shape: same 4 bands as ANSWER-1 (lazy-duel positions only); native duel
  units; Q=4 quantum (one length-byte).
tried: ANSWER-r2enc9-1 consumed (census + margins + short-circuit map;
  staged items above requested as stated). A4 DRAIN-FUSE (this lane) kills
  executed call volume, orthogonal to duel math. Prize read: rep-win
  short-circuit prize VOID (rep legs <=0.72% of duels — skipping the +1
  hash query on rep wins saves ~0.5% of queries); hash-query cost is the
  volume (100% of duels) but stays need it (83-86%) — no skip, only
  cheaper math via exact shave. L9 u3_score legs 0/0 noted but NOT
  deleted (env-restorable m4_off path, not structural death — P30
  chain-delete standard not met). Do-NOTs respected (no store diets,
  no runskip/7B re-bed, no chain beds).
exhibits: L2 MATH (L5) / sb-duel + m4 (L9) / j3_p2_win +2 (shared L5+L9,
  correction from ANSWER-1 sec3 acknowledged); cost(d)=bitlen(d+7)+4.
constraint: answers derived (beds+numbers), never transcribed. NEEDS honored:
  N1 FULL byte gate on any shave variant (lane files to gate-queue first);
  N2 Air medians adjudicate (no timing here).
