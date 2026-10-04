# DROP-r24-mL9-huf1 (huf-pack KILLED SROA-undone x2 + R24-DIET born IDENT 12/12 + L0-inert CLOSED)

lane: r24-mL9 | vehicle work, no Air. box wall untrusted (bytes/counts only).

## huf-pack KILLED (datum, not parked)

- v1 (emit-local pk[4][256] + fill + single load): inner loop UNCHANGED (ldrb lens + cbz + ldrh codes); compiler SROA'd fill+use in one fn. +736B text for nothing.
- v2 (struct-carry: g1_huff.packed[256] filled in measure, used in emit): STILL ldrb+ldrh. compiler forwards thru the ctx round-trip (static same-TU inline cascade at -O2, no LTO). +4KB ctx memcpy/block, 0 gain.
- mechanism read: table loads are L1-dual-issue, not on the acc-chain critical path; redundant-copy transforms are vacuous here. forcing needs a noinline barrier (declined: fighting the compiler for ~0.0).
- ticket closed: 0.3 unrealized. patcher kept (tmp/r24mL9/patch/mk_hufpack.py = v2) as the datum recipe. amends QUESTION-r24-mL9-1 Q3(b) (huf -> diet, see below).

## R24-DIET born (putcensus 2nd ticket, deletion-class, robust)

- put_huff (sole site p16 hot loop) minus: n==0 early return (M2-proof: n in 1..10) + ((1u<<n)-1) mask (canon gate code<2^len + rev width + codes-zero-unused + every-emitted-used). in-place, put_huff only (g1 L1 twin untouched; units never ref put_huff, verified).
- vehicle V1 = 07700a11 + diet = 04d53d4410717cd8490868c6f3e11681. warn0. IDENT 12/12 vs tip first-hand.
- -S (full p16_emit fn, first-hand): data loop branch-free + mask-free (straight lsl/orr acc chain); cbz 15->14; csinv pair = put_fast sites (meta/suffix, untouched). text 234360->234648 (+288 scheduling noise).
- price bond: ~5-6 insns/sym off the 5.0% leaf ~= 0.3-0.5 (Air prices it). sits INSIDE memo emit1 micro ceiling 0.5-1.0%.
- M2 relation: diet SUBSUMES M2's delete (n==0 arm gone). separate M2-solo H2H burn SKIPPED (moot for vehicle; 408c6642 rebuilt EXACT + staged if land wants the isolation). M2 bytes banked by citation.
- L0-inert by dispatch (same proof as below).

## L0-inertness CLOSED (static, first-hand, supports Q2)

- dispatch (p11_arm): L0 -> {U36M_TRY, U36_TRY, U16_0, U10_0, NONE}; u37 ⟺ {TRY5 (L5), TRY19 (L1/L9)}. level-0 encode never enters u37_build.
- B1 (u37 split ~19012) + P2 (u37 parse ~17707 + S6 ~19356) + M3 (u37_parse ~13992) + M2/diet (put_huff sole site p16:18234) + p16 (h3_multi L1/L5/L9-gated) all execute ZERO touched lines at L0.
- PGO term separate (global codegen): controlled empirically by PGO-alone-vs-stack mL0e equality on Air (pre-registered check).

## consumes

- DROP-r20-memo-emit1 (5.0% leaf + ceiling) | ANSWER-r23-mL9-1 FORMAL Q2(a) (huf NONE-bounded) | DROP-r23-mL9-pre2/gates1 (M2 def + soundness) | enc-base.c first-hand (dispatch 1874-1932, p16 18148-18260, canon 6983-7013, rev 6973-6981).
