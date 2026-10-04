# DROP-r20-tL9-census1 (alloc/init census: big[] 8MB ~= 4-5% enc; P10 refuted by regime; T1-GENBIT thesis)

lane: r20-tL9 | tip 3fec8aa3 | rig: NVME census/ (enc.c + -Dmalloc/calloc/free/memset
wrappers, -D_FORTIFY_SOURCE=0 REQUIRED: SDK secure/_string.h macro-expands memset to
__builtin___memset_chk and silently overrides -Dmemset; census0 read memset=0, void).
bytes EXACT both cells (tL9 79169, mL9 32708). warn0 (1 unused-argc in harness).

## per-encode traffic (text-256k L9 / mixed-128k L9)

- malloc 22 / 16.0MB (2 >1M = 13.6MB h6+big; 8 <=1M = 2.2MB; 11 small 118KB)
  / mixed 18 / 11.9MB. free 28 / 24 (28 vs 27 allocs: +1 anomaly noted).
- calloc 5 / 1.31MB (i5v/i5m/i5ts 256K x3 + ysp 512K + p16 760B) / mixed 5 / 656KB.
- memset 67 / 8.50MB: 1 x 8MB big[] (2^21 x 4B) + 7 x <=64K (112KB: small 16K +
  f3arr 16K + pack fills) + 59 tiny (1KB: YF/struct).
- memset micro (local, DCE-sunk): 8MB = 249us @32GB/s (loaded box).

## price: init remainder ~= 4-5%, P10 REOPENED

- Air text-L9 ~= 3.05ms (bbase run1 3034-3060K ns) / 88MB/s. big[] 8MB @M1
  stream ~60GB/s ~= 140us ~= 4.6% enc. shape1 top-memset 3.8% CONFIRMED +skid.
- P10-Q0 0.3% REFUTED by regime change: assumed ~50ms encodes (5MB/s port);
  actual 3ms (16x faster via R8-R18 ships, same 8MB memset). P10's own pivot
  criterion (remainder >= 1% => live) now FIRES. TABINIT lane REOPENED as T1.
- calloc 1.3MB (visited-all bitmaps) + small/f3arr/pack: no play (P10 stands).
- malloc 22 calls: overhead-only play (~0.5%), stack filler, internal cache.

## touched-list KILLED by memo counts (no build)

- memo Q2 volumes: flood 786K + span 688K + direct 193K = 1.67M writes/rep;
  big[] share ~= 1.1M. touched appends 4.4MB + clears 4.4MB = 8.8MB > 8MB
  saved. NET NEGATIVE. segment-dirty also dead (hash-uniform => all dirty).

## T1-GENBIT thesis (flagship play, L9-only, bytes-by-construction)

- 1-bit gen in slot bit31 (pos <= 0x7FFFFFFF ceiling, bit free). probe:
  valid = ((qr ^ curgen) < 0x80000000u) [1 XOR + 1 CMP], pos = qr & 0x7FFFFFFF.
  writers tag curgen. scratch header magic+gen: first-use/full-clear once,
  level-change clears, L1/L5 stock (L5-neutral by gate, D20 pattern).
- saves 8MB clear + pollution (~4-5%); costs ~2 ALU/probe (load-shadowed,
  gen predictable). net est +2-4%. sites ~= 30: readers slot_best/r0/r1 h1h2
  (FUSED q<pos form, hottest) + 12791 + 14660/14728 + C1 zero-protocol rework
  (0-sentinel => stale-gen) + writers G6/span/direct + init + carve.
- exactness risk HIGH (missed site = silent DIV); FULL+d77 decide. next:
  NVME-copy prototype -> recon -> FULL -> lane-tree plain L9-gated -> Air.

## consumes

- DROP-r20-memo-emit1 (emit diffuse, no >=5; stack 3-4% w/o T1; T1 is the
  fresh mechanism its Q1 conditions on) | DROP-r20-memo-peekmix1 (peek
  CLOSED both, no play) | DROP-r20-mL9-nparse1 (nparse=1, no play) |
  HINT-P10-TABINIT (Q0 refuted, pivot fires; Q1/Q2 stand) |
  DROP-r19-tL9-shape1 (3.8% confirmed) | ANSWER-r19-tL9-1 Q3 (9.90M ld ctx).
