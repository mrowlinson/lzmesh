# DROP-r28-flex7-layenc3 (stage1b: own-T0 reproduces memo ops EXACT; tripwire PASS; cross==own)

lane: r28-flex7 (layenc-gate) | base fdd6327ba | ZERO Air, local PGO (counts-class).
rig: layenc-stage1b.sh (R28FLEX7-LAYENC-STAGE1B-DONE).

## numbers (T0+PGO -S lzmesh_u37_parse, fncount.py)

- tip-ownT0: lines=15488 ld=2858 st=666 cbr=1238 mov=2893 bl=209.
- memo stock (batch1): 15483/2858/666/1238/2893/209. OPS EXACT 5/5; lines +5
  (rig delta, ops identical) => own-T0 rig EQUIVALENT to memo.
- lay-crossT0: 15530 ops IDENTICAL to tip (+42 pad lines).
- lay-ownT0: 15530 ops IDENTICAL (cross == own EXACT, R27 layenc2 mirror).
- profdata: tip == lay-own b9059d594892ac8668a298c0ced24c52 (prefix b9059d59
  == land-pin/memo-stock prefix; full-memo-md5 compare owed).

## gates

- tripwire (lay-std vs lay-cross): 24/24 PASS => single-T0 VALID.
- PGO-IDENT 3x24/24 (tip, lay-own, lay-cross). warn2 on PGO-use = profile-stale
  standing benign (R27 laypad2 same).

## verdict

1 variant DECISIVE-shape (bytes IDENT + ops in-identity; bounds await Q1b).
staged-gate T0 legs pre-validated; executor runs at dispatcher call.

## consumes

DROP-r27-flex7-layenc2/3 (T0-equivalence + corpus-pinned method) +
DROP-r28-memo-batch1 (stock oracle) + ANSWER-r28-flex7-2 (slot: LAYENC window
post-tL5d pre-land-timing, vehicle-gated H1N1, flex7 executes, T1-FAIL=MOOT).
