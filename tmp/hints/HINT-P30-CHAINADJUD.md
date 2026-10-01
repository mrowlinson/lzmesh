# HINT-P30-CHAINADJUD (chain-delete tells + boundary matrix + g6big cover-bet)

CONSUMES: P29-MFCHAIN + ANSWER-p29mf-1/2 + P23-DIRTY-SEARCH V2/V5/V8
+ P28/P27/P22 (never re-derived). TARGET: P30 chain-delete + g6big
adjudication. Box local, ZERO timing. BEDS: tmp/p30memo/
{boundmat.py/tsv,chaindead30.py/tsv,takebig.py,takejoin.py,
takebig.tsv,takejoin-w.tsv,takejoin-b.tsv} on lanes/p30-memo.

## 1. CHAIN-DELETE: SAFE, 3 independent dead-proofs (post-fuse base)

D1 static (enc.c @e4d30839): qlink writes = malloc+memset-EMPTY
only (12672-12688, w9armed-gated, default off=>NULL);
w9_prev_record DELETED (P23-MIRROR V5, note 11988); walk reads
sprev (=qlink, const param 11219) so first step c=EMPTY always.
D2 gate: walk needs level==9 + sprev!=NULL + QPICK (default 0);
qtrace block needs (long)pos==QTRACE (default -1, unreachable).
D3 dynamic: chaindead30 re-verify POST-FUSE (P29 numbers were
pre-fuse): QPICK=1 bytes 0/1883 DIV, W9TAKE 0 total.
DELETE SET: qlink field+init (11795,11825), alloc/memset/free
(12629,12672-12689,13070/13325/13411/13424/13429), walk block
(11311-11339), qtrace block (11340-11360), w9_* fns + env gates
(~11047-11051,11932-11970); sprev param of u37_slot_best then
dead (lane decides removal vs NULL). Lane FULL-gates deletion.

## 2. BOUNDARY MATRIX (prefix-P x L x d, port vs oracle, 252 cells)

Rows = DIV pattern over L=(32,64,96,128,192,256,512), monotone
thresholds everywhere (no speckle):
  d4 e09:  P<=64 IDENT; P>=256 .DDDDDD (onset L64, P-flat)
  d4 e05:  P<=64 IDENT; P256/512 .DDDDDD; P2048 ..DDDDD; P8192 .....DD
  d32 e09: P<=64 IDENT; P256-2048 ..DDDDD; P8192 ...DDDD
  d32 e05: P256 ..DDDDD; P512 ....DDD; P2048 ......D; P8192 IDENT
  d257:    DIV only L512 (L<d non-periodic) at P>=512; e05 P8192 IDENT
DIV 76/252. DISCRIMINATORS: (i) P-threshold: P<=64 always IDENT,
P>=256 diverges -- boundary duel needs >=256B random prefix to
desync; (ii) L5 heals with prefix (onset rises 96->192->512->none
d32), L9 does not (onset P-flat) -- L5/L9 boundary duels differ in
prefix sensitivity; (iii) L32 IDENT everywhere (extends P29 L32
emb 18/18); (iv) d257 edge = L<d IDENT + L512-only DIV.
MF diets: preserve P>=256 L>=64 boundary-duel behavior; P<=64 and
L32 shapes are duel-quiet (skip-cover cheaper there, still gated).

## 3. G6BIG ADJUDICATION: COVER BET, NOT DEAD-STORE (see ANSWER-1)

Big-table interior reads PROVEN 24,806x strict (e05 7B-tier h-win
join, IDENT-transferred; witness s03-n53 take#3). g6big 0/758 =
small-table cover held on 758, while the cover set is 320k+ takes
wide. Adjudication rule: one FULL DIV kills the skip; no DIV on
FULL + no DIV on emb-boundary shapes = shippable with cover
documented. Skipback 2/758 unchanged (mixed128k + per-emb giant;
P29). Do NOT re-bed "is big read" -- answered.

NEEDS: N1 FULL gate on chain-delete + any skip (lane). N2 PMU:
walk-code icache share, boundary-duel frequency (no timing here).
Staged on ASK: P64/P256 prefix-threshold pin (P=96/128/192 ladder);
L5-prefix-heal mechanism drill; small-table cover census (new C).
