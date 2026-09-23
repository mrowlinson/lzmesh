# CHAINEDGE_C — lit_run overflow probe (copy tokens)

Style: terse fragments. Host: macOS 27 26A428 arm64, Apple libcompression via `-lcompression`, `COMPRESSION_LZMESH=0xE05`, dstcap=ds exact.
Docs: KICKOFF full; 03 full; 02 L1-1001; 10 L133-298. Sibling: CONSISTENCY*.md heads only.
No commits. Scratch: `tmp/chainedgeC/` only.

## Design
- 2-token all-RAW block, empty bitstream (bo==fo), flags=0x0000. t1 = lit7/rep0/L2 pad (C13 room for d=8). t2 = probe: lit R, new_dist, L.
- d=8 sym 0x07 sb=0; d=1 sym 0x00 sb=0 (zero suffix bits, no lane use).
- lits = 41 || 50..56 || 61+i (distinct → byte-exact content check incl. match copies).
- L=16 → mc=14 (5-bit short, no esc). R>=3 → lit_short=3 + extra R-3.
- Controls: ff→ret0; "A" raw→ret1 `41`; S3.13 27B→ret16777216. All green.

## Result: prediction FALSIFIED
- Prediction: REJECT for lit_run >= 2. Measured: **44/44 ACCEPT-EXACT, ret=ds, bytes exact**.
- No overflow rejection at short/escape boundary (2|3), none through R=40. Escape path confirmed live (c03 lens `04 00`, t2 `ee`, d8 copy bytes exact).
- Confirm (L,d)=(32,1): k0/k1/k2 all ACCEPT-EXACT.

## Evidence (cell R ret ds verdict; full bytes in CHAINEDGE_C_raw.log)
- c00..c40: R=0..40, L=16, d=8, ds=26+R, ret=26+R, outlen=ds, ACCEPT-EXACT (41/41).
- k0 R=0 ds=42 ret=42 ACCEPT-EXACT; k1 R=1 ds=43 ret=43 ACCEPT-EXACT; k2 R=2 ds=44 ret=44 ACCEPT-EXACT.
- Spot: c03.bin `011d00000019001900 4150515253545556 616263 c0ee 0400 07 0000020002000b00 0100 ff` → 29B exact incl. 16B d=8 copy `5455565656616263...`.

## Unresolved
- U1: R > 40 (255-boundary `ff`+u32 form, R=252..260) untested — single-byte extra only here (max extra 37).
- U2: single-build only (host 26A428); no 2nd-build validation (R3.41).
- U3: lit_run with rep-shape probe token (new_dist=0) untested — only new_dist probed.
- U4: sb>0 distances (lane + suffix pass interaction) out of scope by design.
