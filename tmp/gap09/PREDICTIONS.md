# GAP-09 PREDICTIONS DECK — committed BEFORE probes run

Style: terse fragments. 64 cells. V1→V3 waves.
Decode: Apple via dlopen. Errcode census every cell.
Bytes: ACCEPT→ds (or cap if cap<ds). REJECT→0. No other values predicted.

## Harness assumptions (frozen pre-probe)

- V1 base forge (RAW-control): tag 01, ds=100, boregion 3B `41 07 5a`
  (lit RAW 'A', tok RAW 0x07 rep0 len-esc, len RAW 90 → match_len 99; 1+99=100).
  flags 0x0000 (all RAW), tc=1 lc=1 litc=1 dc=0.
  region23: boff=12 foff=35 (9+3+23). block 45B + END =46B src. dst 128B.
  region5: boff=12 foff=17. block 27B + END =28B src. dst 128B.
  bitstream region: zeros except last-byte top5 = ib. payload = region-index_size.
  index_size = max(4,(7*ib+12)//8). S3.3.a ib in 1..23 else REJECT.
- V1 HUFF-confound: Apple L9 4K-text real block, patch last-byte top5 only. orig ACCEPT control.
- V2 far-match: input = R(8K rand seed S) + FILL(G rand) + SUF(8K copy R or indep rand baseline).
  DIST = G+8192. L9 default. HIT = E_miss-E_hit >4000. MISS = gain <500.
  PRNG splitmix64 deterministic. dst = input len + 1M slack. enc cap = input+10%.
- V3 huge-ds forges: compressed run blocks scaled from S3.13 shape.
  ds up to MAX. small encoding (flags REPEAT/RAW, tc=1 lc=5? u32 escape for huge lens).
  small-dst method: dst cap C << ds. ACCEPT→ret C (partial prefix). REJECT→ret 0.
  raw-huge: real payloads. lldb TEXT-only.

## V1 — ib23/24 isolation (24 cells)

| cell | forge | ib | pred | bytes | rationale |
|---|---|---|---|---|---|
| V1-01 | region23 zeros | 0 | REJECT | 0 | S3.3.a low, S3.3.b passes (idx4 pay19) |
| V1-02 | region23 zeros | 1 | ACCEPT | 100 | legal, lanes trivially valid |
| V1-03 | region23 zeros | 2 | ACCEPT | 100 | legal |
| V1-04 | region23 zeros | 22 | ACCEPT | 100 | legal (idx20 pay3) |
| V1-05 | region23 zeros | 23 | ACCEPT | 100 | boundary incl (idx21 pay2) |
| V1-06 | region23 zeros | 24 | REJECT | 0 | boundary excl, behavioral (idx22 pay1, S3.3.b still passes 23>22) |
| V1-07 | region23 zeros | 25 | REJECT | 0 | both S3.3.a + S3.3.b (idx23 pay0, 23>23 false) |
| V1-08 | region23 zeros | 31 | REJECT | 0 | both (idx28>23) |
| V1-09 | region5 zeros | 1 | ACCEPT | 100 | tiny carrier positive control (idx4 pay1) |
| V1-10 | region5 zeros | 0 | REJECT | 0 | S3.3.a low only (S3.3.b passes) |
| V1-11 | region5 zeros | 4 | REJECT | 0 | S3.3.b only (idx5 pay0, 5>5 false; S3.3.a legal) isolates S3.3.b |
| V1-12 | region5 zeros | 24 | REJECT | 0 | both (idx22>5) |
| V1-13 | Apple4K patch | orig | ACCEPT | ds0 | unpatched control, returns true ds |
| V1-14 | Apple4K patch | 22 | REJECT | 0 | confound demo: legal ib but index_size shift → lane-mismatch REJECT |
| V1-15 | Apple4K patch | 23 | REJECT | 0 | same confound |
| V1-16 | Apple4K patch | 24 | REJECT | 0 | both confound + S3.3.a |
| V1-17 | region23 0xFF | 23 | REJECT | 0 | lane-mismatch: lens huge → S3.3.d fail despite legal ib |
| V1-18 | region23 0xFF | 24 | REJECT | 0 | both |
| V1-19 | empty region0 all-RAW | n/a | ACCEPT | 100 | ib check skipped, no last_byte, S3.2.c passes (no HUFFMAN) |
| V1-20 | empty region0 lit-HUFFMAN | n/a | REJECT | 0 | S3.2.c: HUFFMAN needs non-empty |
| V1-21 | region23 zeros ib23 tc=0 | 23 | REJECT | 0 | C8 fires, control other checks live |
| V1-22 | region23 zeros ib23 foff=200>ds | 23 | REJECT | 0 | C6 fires |
| V1-23 | errcode census V1-01..22 | — | 0-only | — | every REJECT returns exactly 0, no crash/partial |
| V1-24a | V1-05 shape cap50 | 23 | ACCEPT-PARTIAL | 50 | undersize returns cap, prefix 50×('A'+run) |
| V1-24b | V1-06 shape cap50 | 24 | REJECT | 0 | not 50, isolates REJECT vs PARTIAL |

V1 verdict rule: V1-05 ACCEPT + V1-06 REJECT on identical zeros except ib → behavioral boundary 23/24 CONFIRMED → S3.3.a behavioral clause. Else (both ACCEPT or both REJECT) → static-only / no behavioral enforcement → record static-only.

## V2 — 64M-2G encoder sweep L9 (20 cells)

| cell | DIST | lvl | seed | pred | gain |
|---|---|---|---|---|---|
| V2-01 | 32M | L9 | 1 | HIT | ~7K |
| V2-02 | 40M | L9 | 1 | HIT | ~7K |
| V2-03 | 42M | L9 | 1 | HIT (weak ok) | >4K |
| V2-04 | 44M | L9 | 1 | MISS | <500 |
| V2-05 | 48M | L9 | 1 | MISS | <500 |
| V2-06 | 64M | L9 | 1 | MISS | <500 |
| V2-07 | 96M | L9 | 1 | MISS | <500 |
| V2-08 | 128M | L9 | 1 | MISS | <500, sb24+ never emerges |
| V2-09 | 192M | L9 | 1 | MISS | <500 |
| V2-10 | 256M | L9 | 1 | MISS | <500 |
| V2-11 | 512M | L9 | 1 | MISS | <500 or UNTESTED-OOM |
| V2-12 | 1G | L9 | 1 | MISS | <500 or UNTESTED-OOM |
| V2-13 | 42M | L9 | 2 | HIT | >4K (hard, not lottery) |
| V2-14 | 42M | L9 | 3 | HIT | >4K |
| V2-15 | 44M | L9 | 2 | MISS | <500 |
| V2-16 | 44M | L9 | 3 | MISS | <500 |
| V2-17 | 32M | E01 | 1 | HIT | ~6K |
| V2-18 | 40M | E01 | 1 | MISS | <500 (E01<E05 gap) |
| V2-19 | 32M | E05 | 1 | HIT | ~7K (control for V2-17) |
| V2-20 | 1.5G zeros | L9 | — | ACCEPT | enc<1M decodes, or UNTESTED-OOM |

V2 verdict rule: V2-01..03 HIT + V2-04..10 MISS + V2-13..16 match → hard horizon 42-44M CONFIRMED (search-horizon shape, not lottery-decay). Mixed seeds → lottery. HIT beyond 48M → horizon wrong, refit. E01<E05 gap iff V2-18 MISS while V2-02 HIT.

## V3 — MAX mechanics (20 cells)

MAX=0x7fffffff=2147483647. Small-dst C=1M (1048576) unless noted.

| cell | forge | ds | dst | pred | bytes |
|---|---|---|---|---|---|
| V3-01 | comp-run | MAX-1 | 1M | ACCEPT-PARTIAL | 1048576 prefix 'A' |
| V3-02 | comp-run | MAX | 1M | ACCEPT-PARTIAL | 1048576 |
| V3-03 | comp-run | MAX+1=0x80000000 | 1M | REJECT | 0 (C3) |
| V3-04 | comp-run | 0x80000001 | 1M | REJECT | 0 |
| V3-05 | comp-run | 0xFFFFFFFF | 1M | REJECT | 0 |
| V3-06 | comp-run | 0 | 1M | REJECT | 0 (C2) |
| V3-07 | raw | 1 | 16 | ACCEPT | 1 |
| V3-08 | V1-base ds 100→101 | true+1 | 128 | ACCEPT-PLUS1 | 101 per G1.FORGED-SIZE |
| V3-09 | 2×1G comp-run total MAX+1 | 1G+1G | 2M | ACCEPT-PARTIAL | 2097152 (per-block only, no total cap) |
| V3-10 | same | 1G+1G | 10M | ACCEPT-PARTIAL | 10485760 |
| V3-11 | 3×1G total 3G | 1G×3 | 2M | ACCEPT-PARTIAL | 2097152 (no total cap) |
| V3-12 | 1×MAX full | MAX | MAX | ACCEPT-FULL | 2147483647 or UNTESTED-OOM |
| V3-13 | raw-huge 64M | 67108864 | 64M | ACCEPT | 67108864 |
| V3-14 | raw-huge 256M | 268435456 | 256M | ACCEPT | 268435456 or UNTESTED-OOM |
| V3-15 | raw-huge 1G | 1073741824 | 1G | ACCEPT | 1073741824 or UNTESTED-OOM |
| V3-16 | enc 256M zeros L9 | — | — | ACCEPT | enc<100K decodes |
| V3-17 | census V3-03..06 | — | — | 0-only | all exactly 0 |
| V3-18 | 2×raw64M total128M | 64M+64M | 128M | ACCEPT | 134217728 |
| V3-19 | lldb MAX-compare | — | — | explicit-unsigned | CMP vs 0x7fffffff + B.HI, block-prologue ≤200 insns |
| V3-20 | census V3 | — | — | 0/cap-only | REJECT 0, PARTIAL cap exact, no errno/crash |

V3 verdict rule: V3-02 ACCEPT + V3-03 REJECT → per-block C3 CONFIRMED at MAX/MAX+1. V3-09/11 ACCEPT → no total cap (per-block-vs-total = per-block). Any non-zero on V3-03..06 → MAX+1 non-zero phenomenon, census + hold.

## Run order

V1-09/02/05/06 first (controls + boundary). Then V1 full. Then V3-01..08 (small-dst, cheap). Then V2 ladder ascending (32M→1G, stop on OOM). Then V3-huge + V3-19 lldb. Checkpoint after each wave.

Committed: pre-probe. No probe output consulted.
