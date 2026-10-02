# DROP-r15-mL9-drain1 (3rd layer coded: empty-drain gates, corpus IDENT, fold-check PASS)

lane: r15-mL9 | new enc d4060747 (runscan-v2 + G1 + 3x `&& t4q.n != 0u` gates at peek/skipwalk/queued drain sites).
spec: memo ANSWER-r15-mL9-1-ADD1 (draindiet.py), audited first-hand: n==0 <=> body = flag 1->0 + n=0 stores only; flag readers = trace-print only (env-off default, 0 either way outside drain); all sites pass &t4q in scope; single-threaded.

## numbers (first-hand)

- corpus 12/12 IDENT vs tip rebuild (warn 0).
- asm fold-check (cc -S -O2): new 76872 vs tip 77206 (-334, 30666 diff lines): REAL code, not span-KILL class.
- n2-cut KILLED by memo (win-spread both corpora, ceiling +0.2 anyway); dominance KILLED (flush); flood kill STANDS. cited, not coded.
- price stack: +3.6 (R14 Air) + 0.4-0.6 (g1) + 0.5-1.0 (drain) => +4.5-5.2 (Air decides).
- full re-gate on d4060747 running (FULL/HOLD/FRESH/direct77/units-x2/smoke-x2).
