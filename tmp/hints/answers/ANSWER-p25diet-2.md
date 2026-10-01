# ANSWER-p25diet-2 (s47 5th near-rep + guard VOID + SPAN prize)

(a) s47 JOINS the near-rep set (5th, closure EXACT). (b) Flood-guard channel
VOID at per-read level (0/72.4M PEEK-tagged; static proof impossible, stated).
(c) SPAN coverage prize 43.8M/65.7M (66.7%, needs its own pin-sweep + gate);
offset-flat as 1x/slot kills 95.9% of live SPAN reads (dead end CONFIRMED).

BEDS: tmp/p25memo2/{q2bmk,q2b,q2c,q2c2.py,q2b.tsv(15980),q2c.tsv(1071),
q2c2.tsv} + Q1 beds (q1served has s47's 44 rows) on lanes/p25-memo2.
GATES: q2bprobe==cli IDENT 15980/15980 (read-only); q2c IDENT 1071/1071;
text SPAN live/dead 12367/676160 reproduces PINCELLS bench EXACT;
live8 cross-sum 2025811==2025811. LOCAL counts-only, no Air.

## (a) s47-n65537-alphabet-e09 Tier-B drill (from full-624 matrix, no new run)

s47: n=65537 out=11392 takes=7955, st4=20823 rd4=52 hit4=52, live 52
(cur 42/hw 9/r0 1), served 44 (cur 36/hw 7/r0 1), knob both-DIV
(full/nc/cw all DIV, diet-agree). The near-rep served take: m=38 take=3
dist=10 sel=4 leg=3(h3) q=28 wlen=3 wdist=10; store-time duel r0h=1 hh=1
chal=1 cis=1 cdist=8 fired=1 (TC-kept near-rep, cdist 8<=19). YES, joins
the 4-cell set as 5th. CLOSURE at full scale: my sr0>0 cells ==
diet TCEXT-DIV cells EXACTLY (s24-n49 s35-n513 s47-n65537 s66-n128 s70-n64,
5/5 both directions — attribution ⟺ byte-verdict agree). Wider: lr0>0 =
22 cells (12 DIV: 5 serving + s32-shadow + 6 live-quiet; 10 BEN live-quiet,
all sparse/alphabet) — r0win-live is common, r0win-SERVED is the 5.

## (b) Flood-guard hook audit: VOID (per-read census + narrowing)

Scope (grep-verified): exactly 3 value-guards in L9 i5 paths, all in
i5_flood (12129 h3 `cur!=0`, 12138 h2, 12147 h1; single call site 13018
skip-walk drain; "pinned pos0 guard"). i5_direct/span/skipback/catchup
write unconditionally. PEEK (i5_direct) writes f3_pp>=1, NEVER 0.
Structural narrowing: PEEK can only flip a guard false→true (UNPIN a
value-0 slot, enabling flood's overwrite) — never true→false; channel is
enable-only and needs value-0 + PEEK-tagged + load-bearing read together.
Static VOID proof is IMPOSSIBLE (needs a hash non-collision argument —
input-dependent); the census below is the strongest true claim.
Census (own q2bprobe, read-only guard hooks, ALL 15980 e09):
72,441,755 guard reads, 196 pins (value-0, guard FIRED — audit non-vacuous;
14 cells: 7 random + 7 alphabet, n 55..262144), **0 PEEK-tagged** (gpeek=0,
gpinpeek=0). No flood guard ever read a PEEK-written slot corpus-wide →
channel VOID at per-read level (upgrades 0/399 per-cell). Future
flood-adjacent trims: re-run q2b.py (307s) if flood/store paths change.

## (c) SPAN-discipline prize sizing (1070 e09 readers + text anchor)

Coverage rule (oracle backfills 1x/pos-VALUE; prize = repeat-value stores):
tot8=65,724,680 SPAN stores, distinct-pos live covlive=21,899,965,
**prize covdup=43,824,715 (66.7%)**. Current read-liveness: live8=2,025,811
/ dead8=63,698,869 (96.9% never read). Text-256k anchor: tot 688527,
covlive 229509, prize 459018; live/dead 12367/676160 (EXACT vs PINCELLS).
Per-cell live/dead/prize in q2c.tsv (tag,ident,live8,dead8,tot8,covlive).
SAFETY NOT CLAIMED: skipping repeat-value stores changes slot last-values
(the PEEK-clobber lesson in reverse) → coverage needs its own pin-cell
sweep + FULL gate before any variant (staged, unrun).
Offset-flat as 1x/slot (first-write-wins per slot): livefirst=83,342 vs
livenonfirst=1,942,469 (of 2,025,811 live; text 89/12278) → kills **95.9%**
of live SPAN reads. DEAD END CONFIRMED with numbers (reads need fresh
last-values, not first-values). Separate micro-shape (not the asked
offset-flat): same-slot-same-value rewrite skip = 13,750,968 (20.9%,
all 1071 cells, byte-safe by construction) — real but small; unrecommended
alone.

## NEEDS

All PEEK NEEDS MOOT (family killed, diet DONE 146db376, no variant).
Staged for parent: SPAN coverage pin-cell sweep + FULL gate (the only
sized next diet direction); flood-guard re-census on path changes (cheap).
