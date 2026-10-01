# QUESTION-p22fix-1 (n2-gate joint margins; fix lane p22-fix)

NEED: decide a SOUND skip-gate for the L9 +2 (n2) rep0 leg on text-256k e09.
Cell: lazy1 entries where BOTH +1 duels lost (n2 evaluated; ANSWER-2: 26589,
n2win 14). All counts-only, text-256k e09.

1. sb-loss-margin m = 4*(hlen-clen)-(sb(hdist)-sb(cdist))-4 over hhave&lost
   rows: histogram (bins of 4, tails exact) SPLIT by n2win vs n2lost.
2. MAX m among the 14 n2win rows (the soundness threshold); MIN m overall.
3. hhave=0 & n2-evaluated rows: count + n2win count among them.
4. r0have & +1-lost rows: m4-loss-margin m4 = cost(cdist)-4*(clen-r0len)-4
   histogram split by n2win/n2lost; MAX m4 among n2wins.
5. Same 1-4 on ONE second input (holdout text or s09/s11-n? your pick) to
   size threshold stability (counts only, no timing).

TRIED: ANSWER-2 gives n2win u3-margins (p50 -13, anti-predictive) but not the
specialist-yardstick joint split this gate needs.
EXHIBITS: none (counts requested).
