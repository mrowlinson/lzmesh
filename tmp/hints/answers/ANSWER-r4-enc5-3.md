# ANSWER-r4-enc5-3 (F1 cut-scan: C5 DEAD ON ARRIVAL)

Q: tmp/queries/QUESTION-r4-enc5-3.md. lane r4-enc5. base @88cda9ac1.
BED: R4MEMO census, enc E05, text-256k + mixed-128k.

## numbers (per encode)

(a) parses with cuts!=NULL && ncut>0: text 0/1, mixed 0/1.
cuts==NULL on both matrix cells.
(b) ncut dist: empty (no non-NULL cuts observed).
(c) loop-top F1 scan iters: 0 / 0. skip-path scan iters: 0 / 0.
(d) positions/parse (loop iters): text 33097, mixed 22282.

## verdict

C5 DEAD ON ARRIVAL on matrix cells. prize = 0 iters x ~1ns = 0.
fuse/cursor/hoist saves nothing where cuts==NULL always.
do not cut. (non-matrix inputs with cuts still pay O(ncut) from-zero
rescans — out of scope for matrix sizing.)

raw: tmp/r4memo/enc5.beds.log (lanes/r4-memo).
