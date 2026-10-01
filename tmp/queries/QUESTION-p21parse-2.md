# QUESTION-p21parse-2 (lazy-duel outcomes + visited fractions; counts-only)

CELL: text-256k enc L9, port 6340us vs oracle 1096us (my Air knee, 9/9 IDENT).
MY CENSUS (Air==local EXACT): parse-pos 32620, lazy1 peeks 31948 (98% of pos),
lazy2 26589 (82%). Nearly every position pays 2-3x best-evals. My Vnolazy
ablation times the removal (bytes DIVERGE, NON-GATE); your counts hold bytes
fixed and name the decision shape.

NEED (own-code O-COUNT extension, text-256k e09, NO timing):
1. DUEL outcomes on the 31948 lazy1 peeks: cur-win / r0-win / h-win counts;
   +2-leg outcomes on 26589 (win count); challenger-win take-length delta
   distribution (winner len - cur len: mean/frac{negative,zero,positive}).
2. SCORE margins: u3_score(winner) - u3_score(cur) distribution (p50/p90/frac
   within 10%) — is the duel usually a blowout (skippable) or close?
3. VISITED fractions: i5v[q] hit rate at h3 YF-gate queries; ycon/ywin hit
   rates (how often do the YF gates actually decline vs pass-through?).
4. rep-path share: takes via rep_best vs slot_best (my rep_ext=905 vs
   s*h=63898 suggests rep takes ~1.4% — confirm + rep-take len distribution).

TRIED: my census counts evals, not outcomes (outcome needs take-site
instrumentation I haven't built; your O-COUNT owns the take path).
EXHIBITS: my count-text-e09 (pos 32620/rep 91157/s1h 48807/s2h 11869/s3h 3122/
heq-pass 98.8%/i5d 64475); knee.tsv 9/9 IDENT; Vnolazy out 79430B (+261B).
CONSUMER: B-PARSESELF split; decides whether lazy is skippable-margin (fixable)
or load-bearing (oracle-proven, E3) -> routes P22 fix vs NO-SHIP.
