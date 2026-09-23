# MAXSIZE2 — MAX_SIZE edges + selector cliffs (boundary probe)

Style: terse fragments. Black-box Apple codec ONLY via dlopen harness built here.
Wall: KICKOFF full; 03 full; 02 L1-1001 (read L1-300, MAX_SIZE S1.6); 10 L133-298 one window; sibling via CONSISTENCY*.md heads only. No commits.

## Env
- macOS 27.0 26A428, hw.memsize 34359738368 (32GiB), 10 cpu
- TARGET_DYLIB=/usr/lib/libcompression.dylib (dlopen ok via dyld cache; no on-disk file)
- scratch measured: enc E00=323468 E01=1372044 E05=1388428 E09=8728460; dec=65536 all 4 (match CONSISTENCY)
- harness: m2probe.c (ops info/enc/dec/cliff/census, NULL scratch, CLOCK_MONOTONIC ns), run_grid.sh, GRID.log raw, enc_*.bin blobs
- mem: one giant buffer at a time, freed per-invocation; free pages 11k-135k steady; zero OOM-HOST

## (a) encode ramp, zeros @E05, dstcap=1MiB
| src | ret | ns | verdict |
|---|---|---|---|
| 268435456 (256M) | 27 | 26929000 | OK single-block |
| 536870912 (512M) | 27 | 46665000 | OK |
| 1073741824 (1G) | 27 | 80052000 | OK |
| 2147483647 (MAX) | 27 | 158961000 | OK, see (b) |
- rate ~10GB/s linear; trunc_suspect=0 all; blobs 27B, differ only ds+len-u32
- 256M fnv ed3aa51ba6fa0e7a; 512M 993edeb3ec68735a; 1G 1a1d7799fcc3e11a

## (b) MAX_SIZE edge, zeros @E05
| src | ret | ns | exit | verdict |
|---|---|---|---|---|
| 2147483646 (MAX-1) | 27 | 170225000 | 0 | ACCEPT fnv 437055b2ae0f55a9 |
| 2147483647 (MAX) | 27 | 158961000 | 0 | ACCEPT fnv 2814c91745f91dbb |
| 2147483648 (MAX+1) | 0 | 183000 / 152000 (repeat) | 0 | REJECT clean, pre-scan (µs, no touch), no crash, no blob |
- boundary exact: accept <=0x7FFFFFFF, reject 0x80000000. malloc ok all 3 (no OOM).
- MAX blob: `01 ffffff7f 1000 1000 00 07 ff f5ffff7f 0900 0100 0500 0100 0000 ff` (ds=0x7fffffff, bo=fo=0x10)

## (c) decode (a)+(b) outputs, exact dst
| blob | dst | ret | ns | badoff | verdict |
|---|---|---|---|---|---|
| 256M/27B | 268435456 | 268435456 | 65427000 | 0 | EXACT |
| 512M/27B | 536870912 | 536870912 | 123340000 | 0 | EXACT |
| 1G/27B | 1073741824 | 1073741824 | 249295000 | 0 | EXACT |
| MAX-1/27B | 2147483646 | 2147483646 | 571434000 | 0 | EXACT |
| MAX/27B | 2147483647 | 2147483647 | 508798000 | 0 | EXACT |
| MAX+1 | — | — | — | — | N/A (no output; encode ret 0) |
- 5/5 byte-exact (all-zero scan, no 2nd giant buffer)

## (d) dst cliffs: E01 + E09 vs E05, N=4096, caps F-1/F
E05 control (6):
| pat | enc | cap 4095 ret/ns | cap 4096 ret/ns | prefix |
|---|---|---|---|---|
| zeros | 27 | 4095 / 7000 | 4096 / 11000 | 1/1 |
| text | 145 | 4095 / 7000 | 4096 / 10000 | 1/1 |
| rand | 4102 | 4095 / 8000 | 4096 / 6000 | 1/1 |
E01 (6):
| zeros | 27 | 4095 / 8000 | 4096 / 7000 | 1/1 |
| text | 130 | 4095 / 8000 | 4096 / 8000 | 1/1 |
| rand | 4102 | 4095 / 5000 | 4096 / 6000 | 1/1 |
E09 (6):
| zeros | 27 | 4095 / 11000 | 4096 / 10000 | 1/1 |
| text | 145 | 4095 / 11000 | 4096 / 11000 | 1/1 |
| rand | 4102 | 4095 / 8000 | 4096 / 7000 | 1/1 |
- verdict: SAME single-byte cliff all 3 selectors, all 3 patterns. ret==cap at F-1 (clamp, prefix_ok), ret==F at F. 18/18.
- note: text enc bytes E01=130 < E05=E09=145 (E01-beats-E05 recurs; cf APIEDGE 1B anomaly)

## (e) E09 census spot, N=100000
| pat | E00 | E01 | E05 | E09 | E09-E05 | E05ok | E09ok |
|---|---|---|---|---|---|---|---|
| zeros | 79 | 27 | 27 | 27 | 0 | 1 | 1 |
| text | 49281 | 130 | 145 | 145 | 0 | 1 | 1 |
| rand | 100006 | 100006 | 100006 | 100006 | 0 | 1 | 1 |
- ns: E09 ~6x E05 (745µs/768µs/1024µs vs 121/124/265µs); E00 zeros 79B level-diff as known
- verdict: E09 VALID 3/3, byte-identical size to E05 3/3

## Verdicts
- V1 encode MAX guard exact at 0x7FFFFFFF|0x80000000, clean ret-0 reject, deterministic (2/2)
- V2 zeros any-size single 27B block incl MAX (ds u32 holds 2G-1)
- V3 decode exact 5/5 incl 2G-1 output
- V4 dst cliff identical E01/E09/E05: ret=min(cap,true), prefix-ok, no-signal; 18/18
- V5 E09 valid, E09==E05 bytes 3/3

## Unresolved
- U1 MAX+1 with non-zeros pattern (only zeros probed; reject likely size-gated pre-scan, unproven for other content)
- U2 decode-side forged ds=MAX with big/small caps (sibling-covered B1a C12; not re-probed here)
- U3 E01<E05 text gap (130 vs 145) mechanism (level parser diff; out of scope)
- U4 multi-block giant streams (zeros collapse to 1 block; ~40k-block stress untested — needs incompressible 2GB + 2GB dst, heavier)
- U5 single Apple build only (host 26A428); no 2nd-build cross-check

## Files
m2probe.c, m2probe (rebuild: cc -O2 -o m2probe m2probe.c), run_grid.sh, GRID.log (32 evidence lines), enc_E05_{256M,512M,1G,MAXm1,MAX}.bin (27B each)
