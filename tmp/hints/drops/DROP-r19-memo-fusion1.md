# DROP-r19-memo-fusion1 (Q1 beds: lag0 DIVs + elision EXACT + static-NONE + lo mechanism)

memo: r19-memo | base H9 3fec8aa3. verdicts: MOVE=NO / ELISION-SOUND /
STATIC=NONE. hunter sv-kill noted (memo prices, hunter Air decides).

## naive move DEAD (env bisects, text-L9, stock 79169/b022)

T4_LAG=0: 79155/78ea DIV. PEEKDRAIN=0: 79154/fd4e DIV. PEEK=0: 79170/dc86
DIV. span timing load-bearing; stores must NOT move early. flood-verdicts
at span time = same-value check (below), the only sound reuse shape.

## elision SOUND (clean shapes, no counters; warn0; EXACT 8/8 L9/L5/L1/L0 x
text/mixed; tL9 79169/b022, mL9 32708/971b)

fuse_lo (check only i==span_lo): EXACT. prize text 95.5K/rep (13.9%),
99.2% hit (31840/32083); mixed ~22K lo-class.
fuse_full (check every span store): EXACT. +34.6K mixed-h1-extra (span
re-store class). FULL prescreens running (lo FULL live; full/HOLD/FRESH
queued). PMU pairs queued behind mL9 ACTIVE.

## static check-free: NONE (memo pmok theory REFUTED by bed)

span_lo==m only when chal_win (L14489); pmok only when !chal_win (L14684)
-> span_lo==pm EMPTY (cut-variant counts IDENTICAL stock: 0 fires, bytes
EXACT-vacuous). mechanism is peek-direct(m+1)+span_lo=m+1 (needs the
runtime check: direct(pm) collisions = the 243/260 non-same lo).

## consumes

QUESTION-r19-tL9-1/r19-mL9-1 Q1 | DROP-r19-memo-census1 (counts) |
DROP-r19-mL9-sv1/sv2 + DROP-r19-tL9-sv1 (hunter shapes overlap; memo FULL +
PMU price them).
