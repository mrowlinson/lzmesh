# ANSWER-p30chain-2: skipback transfer SPLIT (mixed 2/2 oracle==T2, emb three-way); no sub-rule

VERDICT: (a) SPLIT. mixed128k: BOTH flipped takes transfer POSITIVE
(oracle takes == T2-side exactly — oracle does NOT read those
skipback interior stores; base-port reads were port-only). per-emb
giant: NO transfer — three-way divergence (base/T2/oracle all
differ; oracle takes d48, neither port side). (b) NO clean sub-rule:
mixed flips are d1-run takes (len 230/1007), emb flip is d16 giant
(len 8173) — dist, len, run vary 10x+; only enclosing rule is the
skip itself. Skipback salvage DEAD for the record (prize already
killed on gated corpus per lane bed). P30 kill stands, unchanged.

BED: mksb.py (P29 RUNSKIP skipback leg, mask-8/T2, ported verbatim
to 401b06b2: skip i5_skipback h1+h2 stores at dist-1 run interiors
runlen>=T) + sbprobe + T4TAKE traces + takejoin (mb_takes TRUE walk
+ carried recents). Box local, ZERO timing. GATES: knobs-off ==
port_cli bytes; T2 repro BOTH P29 m8 DIVs post-P30 (mixed128k +
per-d16-L8192-emb, 2/2); T4TAKE==mb 100% all 4 arms; oracle bytes
via local probe. Beds tmp/r2memo/{mksb.py,sb-t4-*.txt,
runcells_p29.py(vendored)} on lanes/r2-memo. NOTE: filed by r2-memo
(resident, fronts quiet) as record-close per LANE-P30-PARENT NEXT.1.

## 1. (a) mixed128k: 2 flips, both oracle==T2 (transfer POSITIVE)

Flip 1 @m=17600: base (run434 len230 d1 NEW) vs T2 (run434 len230
d2 NEW) vs oracle (434,230,2,NEW) = T2 EXACT. Base-port d1 read was
a skipback-interior phantom; oracle reads d2 (stores-absent side).
Flip 2 @m=18264: base (run1 len1007 d1 REP) vs T2 (run1 len1007 d1
NEW) vs oracle (1,1007,1,NEW) = T2 EXACT. Same span, coding flips
REP->NEW; oracle agrees with T2 (cf. A-r2enc9-1: m=18264 was already
a port/oracle coding split — the skip resolves it to oracle's side).
Oracle bytes != either port arm (pre-existing mixed DIV), so
transfer is take-level by necessity — and it is exact at both
flipped takes. READ: at these 2 takes the skipback interior stores
are UNREAD by oracle (read proven port-side-only).

## 2. (a) per-emb giant: three-way (NO transfer)

m=1: base (run527 len8176 d16) vs T2 (run530 len8173 d16) vs oracle
(run559 len8144 d48). Oracle takes a different dist (d48) with
different run/len — neither port side. The boundary duel (P30
take#0 Q=528: run527+1) resolves three ways; oracle reads
DIFFERENTLY (finder/duel, not a skipback-store read either way).
Cannot claim unread; cannot claim read. Verdict: non-transferring
singleton — salvage needs this cell, this cell refuses it.

## 3. (b) narrowest rule: NONE (bedded non-existence)

Candidates: (i) runlen bound — UNBEDDED (dropped-store positions
need a table-state probe, new C; takes' own runlens 230/1007/8173
vary 35x). (ii) dist>1 periodic — RULED OUT as the mechanism (mixed
flips are d1/d2, dist-1; emb is d16 — no shared dist class).
(iii) cell shape — singletons (1 roster + 1 crafted; prize bed:
sbint 5 mixed / 0 elsewhere). The 3 flips share ONLY "skipback-
backfilled interior read" (knob touches skipback alone, so
attribution is by construction). No bound, no dist class, no shape
below the skip itself encloses all 3. Record: skipback salvage
DEAD (prize-killed + transfer-split + no sub-rule).

NEEDS: none (record-close; kill stands regardless). Staged (never
needed unless salvage reopens): table-state probe attributing the
2 mixed reads to dropped store positions; runlen ladder on mixed
(T4/T8/T16+).
