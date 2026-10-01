# HINT-R2-ENC9 (duel-fuse prize map: query-side volume + margins + hard cells)

CONSUMES: P22-MARGIN-STORE + P22-PMU (duel load-bearing, lazy=1/5
uops) + P30-CHAINADJUD (h-win mechanisms) + P25-P28 do-NOTs (no
store diets, no runskip, no chain beds — respected, none re-bedded).
TARGET: r2-enc9 A4 DUEL-FUSE. Box local, ZERO timing. BEDS:
tmp/r2memo/{mkduel.py,duel-census.c,duel.tsv,t4-*.txt,takejoin_r2.py,
takejoin.tsv} on lanes/r2-memo. GATES: bytes 4/4; T4TAKE==mb(port)
100%; wins+stay==duels exact; oracle take-identity (below).

## 1. Prize volumes by band (duels text-L5 32382 / L9 31948, mixed 5712/5590)

+1 hash QUERY executes on 100% of duels (hashq==duels) — the fuse
prize is query-side: 32k/5.6k slot_best calls per encode, of which
only 737-5263 (13-16%) win. Rep legs tiny (41-106 @+1, 3-15 @+2).
Stays 83-86%. L9 hash wins ALL sb-duel (score leg 0 — P22 DEAD
reconfirmed); L9 rep = force(9-13) + m4(25-87). L5 hhave<L9 (7B
gate). +2 legs ~0.1% — fuse must not break them (j3 cost gates).

## 2. Margins: majority-blowout (quantum Q=4 = 1 len-byte)

Blowout (margin>4): L5HASH 62.6%/71.1%, L9SB 59.3%/63.4%, rep legs
40-61%, P2 mostly close. Bucket0 == 0 everywhere (strictness).
An exact-decision compare-shave keyed at Q=4 with rest-duel
fallback covers 59-71% of hash wins. Full histograms in
ANSWER-r2enc9-1 sec2. No heuristic implied.

## 3. Transfer + hard cells + correction

Oracle take-identity: text 100% (chw 5130/5130, 5373/5373); mixed
781/784 + 935/937. Strict-h (39/44/5/6) transfers 100% — none of
the 5 non-transfers is strict-h. Hardest duel position: m=58059
(shared L5+L9: port NEW154/d439 vs oracle run0 len24/d3981).
L9 m=18264: span agrees, coding differs (REP vs NEW — outcome
agreement). CORRECTION: L9 +2 predicate is j3_p2_win (shared with
L5), M4 only gates the leg — fuse models one +2 math, not two.

## 4. Short-circuit map (fuse must preserve)

Queries pre-probed (never skip); win-fns else-if (skip exact);
+2 probe iff +1 lost (P2Q==STAY+P2W exact); L9 peek-stores
outcome-gated (TC skips 108/110 r0-wins). Fuse shapes that reorder
query-before-outcome need FULL-gate proof (bytes move: TC precedent
s10-n100k). Counts in ANSWER-r2enc9-1 sec3.

NEEDS: N1 FULL byte gate on any duel-shave variant (gate-queue).
N2 Air medians adjudicate. Staged: strict-h positions; per-duel
len/dist joint; m=58059 drill.
