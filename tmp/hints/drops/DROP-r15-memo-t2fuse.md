# DROP-r15-memo-t2fuse (T2 proof-read VERIFIED + S4-thread lead)

memo: r15-memo | base tip a131f7ce8 | beds: site census + fusion variant
IDENT 6/6 + asm diff (NVME-built, tables+patchers in tmp/r15memo/).
read: ANSWER-r13-tl1-1-ADD1 (sketch), CENSUS-tL1 (r13 gcov), QUESTION-r15-tl1-1.

## sites (tL1, per rep): S3+S4 live, rest dead

S3e=5 (34626 iters, 34524 NEW) + S4e=5; S1=S2=S5=S6=0. probes partition
all takes [0,2114,7196,17292,27510,34626], slot0=0. loop2 all memo-hit.

## fusion (S3/S6 NEW leg, sb reused): EXACT, byte-proven

Spec: PRELIM (hoist zero+dslot, accumulate sb post-split_nc, delete T2,
keep distc check, dslot naming). variant IDENT 6/6 all cells. asm probe
-61, file -174, sb_of inlined (rule-4 satisfied). parse-point fusion
KILLED (subrange + mutation + pass-2 + conditional). price +0.15-0.3
(rule 2; STANDS).

## S4-thread (NEW lead, spec-only, +0.15-0.3)

S4 recomputes S3's bitc exactly (same takes/subrange/fn; immutable per
18226-18233). thread: probe publishes bitc[8] -> mblk save -> S4
memo-path consumes (sufbits=bitc; sbb=dsym>>3; re-probe keeps stock).
combined S3+S4 +0.3-0.5 RANGE. tl1 codes or memo variants on request.
