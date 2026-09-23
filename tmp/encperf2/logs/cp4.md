# cp4 CHECKPOINT — (b) ladders + byte-exact flips + L6 mechanism PROVEN

## ladder L0..L9 (64K chunk mixes, entropy ladder per brief)
L0 IDENT(27B) L1 IDENT(179B) L2 IDENT(196B) L3 IDENT(174B) L4 IDENT(310B) L5 IDENT(97B)
L6 DIFFER +9 (140->149B) L7 IDENT(16950B) L8 IDENT(49389B) L9 IDENT(65542B RAW)
Flip: ONLY L6 (PM alternating). Non-monotonic: pure ingredients IDENT, mix DIFFERS.

## ladder2 fractions (zeros + f% random, 64K)
F000 I(27) F001 I(1406) F002 I(2726) F005 I(4270) F010 I(8293) F012 I(9468)
F015 D+2(11922) F020 D+69 F030 D-440 F040 D-472 F050 D-98 F060 D+1 F070 D-1 F075 I(56318) F080 I F100 I(RAW)
Band: IDENT f<=12, DIFFER 15<=f<=70, IDENT f>=75. Sign inside: +2,+69,-440,-472,-98,+1,-1 (oscillates).
Caveat: non-nested patterns (seed 9200+f per cell: positions+values change discretely). Boundaries approximate.

## byte-exact flips (prefix truncation, same seed)
- code: 1467 IDENT(735B) -> 1468 DIFFER(+1: 732v733). Flip byte idx 1467. Monotonic I x11 then D x4 in 1457..1471.
- a64: 34632 IDENT(26328B) -> 34633 DIFFER(+1: 26329v26330). Flip byte idx 34632. Monotonic I x8 then D x8.
- a64 coarser: 32K I, 33280/33792/34304/34432/34560/34576/34592/34608/34624 I; 34633..34688,34K..64K..1M D.
- code coarser: 1K/1280/1344/1408/1424/1440/1456 I; 1468..2K..1M D.

## L6 mechanism (tchan.py full decode, replay bytes PROVEN 65536/65536 both)
E05 t0..t6 == E09 t0..t6 (7 tokens identical). Tail:
- E05 t7: tok=3f litrun=0 NEWDIS d=16384 matchlen=28672 (one match covers chunks 9..15 = 4-chunks-ago span)
- E09 t7: tok=3f NEWDIS d=16383 matchlen=4095; t8: NEWDIS d=16384 matchlen=24577 (split, +9B: +1tok+1dis+5len+2lane)
E09 finds off-by-one distance (16383v16384), takes short match, terminator covers rest. Regress.
ALL-RAW modes both (bo/fo: E05 120/129 bl139; E09 127/138 bl148). RC=0 both, all C18-C20 ok.

Next: tchan code-1467/1468 + a64-boundary + F015/F070 + anchor DIFFERs; (c) morphs C1(L6->L5) C2(code byte value); (e) tight retests.
