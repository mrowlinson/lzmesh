# CHECKPOINT-02 — all probes done, writing E01BOUNDS.md
time: 2026-09-17T~01:40Z
counts: main 61 files x2 (122 enc, 366 dec w/ cross E05+E01+E00), fuzz 500 files x2 (1000 enc+dec E05), j3ext 133 E00. total Apple decodes 1499+6 det-reruns, fails 0.
partition: E00 COMP 891/891 L (tok1/dist0/litD; 696/696 tok bytes c0). E01 COMP 376/376 M (0 lit==D). e01L empty.
bounds: 21/22, E00text126/127, E01text120/121+flicker124-127+128, BR2 E00 40/50 E01 50/60 + E01>E00 inversion, len E00 258/259 E01 264/265, splits +9 (16394/49162/111610), tailabsorb 8/9, zerostail 12/13 (COMP>bigger anomaly), texttail 103/104.
huffpeek: 3 single-H Kraft=1 OK (E00+E01). multi-H positional only (limitation noted).
next: E01BOUNDS.md (pred=meas all cells + MUSTs + unresolved). no more probes planned.
slip: used /tmp/e01_det*.bin briefly for cmp (removed same cmd). not repeated. rest all in tmp/e01bounds/.
