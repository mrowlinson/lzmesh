# QUESTION-r4-enc5-1 (L5 lazy-peek cascade census: size the 7B-only-peek fuse)

CELL: text-L5 + mixed-L5 enc (256k anchors; matrix cells, not micros).
NEED: counts-only census of the L5 lazy-peek path in lzmesh_u37_parse
(base lanes/lane-4 @88cda9ac1): per encode, on text-256k + mixed-256k L5:
(a) lazy evals entered (chave && !cis_rep && !long && lazy_on && !j4_hit),
(b) hhave rate (u37_slot_best hit at pos+1),
(c) winning-tier mix among hhave (h1-leg / h2-leg / h3-leg share),
(d) i4-kill rate (i4_tier != 7 among hhave),
(e) challenger-win rate after gate (l2_rep_win / l2_hash_win takes).
WHY: candidate C3 replaces peek `slot_best(+1) + i4_tier gate` with a
direct 7B-only probe (h1 leg verbatim). Prize = (h2+h3 first-probe legs
+ full i4_tier re-probe) x lazy-eval count. Need (a)-(e) to confirm the
prize is real before cutting code (proof sketch in lane file: i4 gate
kills all non-7B wins, so cascade+gate == h1-leg exactly).
TRIED: source-inspected slot_best (h1/h2/h3 legs) + i4_tier (full
cascade re-probe); equivalence argued from code, needs count confirmation.
No shell in this session (EMFILE) — cannot bed it myself.
EXHIBITS: none (code refs: enc.c slot_best ~11180, i4_tier 11540,
peek call site ~12825-12834).
