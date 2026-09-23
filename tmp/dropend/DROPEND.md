# DROPEND — drop-END anomaly retest

Host: macOS 27.0 26A428, Apple clang 21.0.0, live `compression_decode_buffer`
selector 0xE05. Harness: `dropend.c` (own `enc`/`walk`/`dec` subcommands),
drivers `run_matrix.py`, `run_extras.py`. All findings MEASURED unless tagged.

## 0. Framing-walk verification (own walk, done first)

Walk: `00` -> `5+u32le`; `01` -> `u16le@+7 + 10`; `ff` -> end. All 6 streams:
END on final byte, trailing 0, sum(ds) == input length.

| Stream | Input | Encoded len | Blocks (tag:ds) |
|---|---|---|---|
| S1 `s_s100.bin` | 100 B text | 75 | 1 comp: ds=100 |
| S2 `s_s5k.bin` | 5000 B rand256 | 5006 | 1 raw: ds=5000 |
| M1 `s_m300k_a4.bin` | 307200 B rand-alphabet-4 | 91803 | 6 comp: 16536, 39275, 76653, 76784, 76914, 21038 (last off 85479) |
| M2 `s_m300k_a16.bin` | 307200 B rand-alphabet-16 | 181609 | 10 comp, fb=9920 (last off 174838) |

ds = total decoded size. fb = first-block ds. huge = ds+1048576.
`dec` passes srclen<flen with full file mapped, so valid-vs-trunc memory
content is identical: any valid/trunc difference is an explicit size check,
not data. [INFERRED, chain in R1]

## 1. Matrix trunc-at-ff (srclen = len-1) x cap

Values are decode return; prefix content verified full-match wherever ret>0.

S1 (ds=100, single comp):

| cap | ds-1=99 | ds=100 | ds+1=101 | 2ds=200 | huge |
|---|---|---|---|---|---|
| ret | 0 | 0 | 0 | 0 | 0 |

S2 (ds=5000, single raw):

| cap | ds-1=4999 | ds=5000 | ds+1=5001 | 2ds=10000 | huge |
|---|---|---|---|---|---|
| ret | 4999 | 5000 | 0 | 0 | 0 |

M1 (ds=307200, fb=16536, 6 comp):

| cap | ds-1 | ds | ds+1 | 2ds | huge | fb-1=16535 | fb=16536 | fb+1=16537 |
|---|---|---|---|---|---|---|---|---|
| ret | 0 | 0 | 0 | 0 | 0 | 16535 | 16536 | 16537 |

M2 (ds=307200, fb=9920, 10 comp):

| cap | ds-1 | ds | ds+1 | 2ds | huge | fb-1=9919 | fb=9920 | fb+1=9921 |
|---|---|---|---|---|---|---|---|---|
| ret | 0 | 0 | 0 | 0 | 0 | 9919 | 9920 | 9921 |

Anomaly REPRODUCED: S1 notail cap=ds=100 -> 0 (S4.8.a predicts 100).
Same at M1/M2 cap=ds -> 0. NOT reproduced on raw-final S2 (cap<=ds -> cap)
nor at small caps on multi (cap<=fb+1 -> cap, correct prefix).

## 2. Matrix trunc-inside-last-block (srclen = len-1-k, k=1..10) x cap

S1: all 10 rows identical: 0 0 0 0 0 (all caps, all k).
S2: k=1: ds-1 -> 4999; ds,ds+1,2ds,huge -> 0.
    k=2..10: all five caps -> 0 (every row verified, all zero).
M1: all 10 rows identical: ds-1,ds,ds+1,2ds,huge -> 0;
    fb-1 -> 16535, fb -> 16536, fb+1 -> 16537 (every row verified).
M2: all 10 rows identical: ds-1,ds,ds+1,2ds,huge -> 0;
    fb-1 -> 9919, fb -> 9920, fb+1 -> 9921 (every row verified).

Net: on comp-final streams trunc-inside == trunc-at-ff cell-for-cell.
They differ only on raw-final S2 (notail cap=ds -> 5000 vs k=1 cap=ds -> 0).

## 3. Valid-stream-with-ff control (must return ds)

| Stream | cap=ds-1 | cap=ds | cap=ds+1 | cap=2ds | cap=huge | cap=fb-1 | cap=fb | cap=fb+1 |
|---|---|---|---|---|---|---|---|---|
| S1 | 99 | 100 | 100 | 100 | 100 | - | - | - |
| S2 | 4999 | 5000 | 5000 | 5000 | 5000 | - | - | - |
| M1 | 307199 | 307200 | 307200 | 307200 | 307200 | 16535 | 16536 | 16537 |
| M2 | 307199 | 307200 | 307200 | 307200 | 307200 | 9919 | 9920 | 9921 |

All match_pre full (ret bytes == input prefix). cap<ds -> cap (silent
partial prefix, no error); cap>=ds -> ds. PASS.

## 4. Extra rule-mapping probes

E2 M1 cut exactly at last-block start (srclen=85479, blocks 0-4 complete,
no END), pre=286162:

| cap | 286161 | 286162 | 286163 | 307200 |
|---|---|---|---|---|
| ret | 0 | 0 | 0 | 0 |

Even mid-block4 cap-stop (286161) and boundary-exact (286162) -> 0.

E3 M1 srclen=85579 (+100 into last block):

| cap | 286162 | 286212 | 307200 |
|---|---|---|---|
| ret | 286162 | 0 | 0 |

E3b M1 srclen=85480 (+1 byte = last block's tag only):

| cap | 286162 | 286163 | 307200 |
|---|---|---|---|
| ret | 286162 | 0 | 0 |

One byte (the next tag) flips boundary-cap 0 -> 286162.

E4 S1 srclen=74, caps 1/50/99/100 -> all 0. No mid-block cap rescue.

E5 S2 short headers: (srclen=4,huge)->0; (5,huge)->0; (5,5000)->0;
(6,huge)->0; (6,cap=1)->1 (full prefix match).

E6 determinism: S1 notail cap=100 twice -> 0,0; M1 notail cap=fb twice ->
16536,16536; S2 notail cap=ds twice -> 5000,5000.

## 5. Actual rule (drop-END)

R1. Comp-block entry rejects unless >=1 source byte follows the block
(foff+10 < remaining; the S2.4-C7 strictness, behaviorally confirmed).
Fires before any output, independent of cap. Evidence: S1 notail all caps
0 incl cap=1 (E4); M1/M2 notail large caps 0; E2 all 0 incl mid-block cap
286161. Formulation as framing arithmetic is INFERRED (chain: E2
mid-block-cap cell proves entry-time failure; memory-identical
valid-vs-trunc proves explicit size check; C7 is the size check in the
allowed spec with exactly this boundary); "reads 1 byte past block end"
is observationally identical here, see unresolved U1.

R2. Raw-block entry needs only the 5-byte header; no full-fit requirement.
Evidence: S2 k=1 (5+ds > srclen) cap=ds-1 -> 4999; E5 srclen=4 -> 0.

R3. Capacity short-circuit: written==capacity (mid-block or at block
boundary) returns written immediately; END and all following bytes
unconsumed and unvalidated. Evidence: M1/M2 notail fb-1/fb/fb+1 -> cap
with full prefix match; E3/E3b boundary 286162 -> 286162; S2 notail
cap<=ds -> cap; E5 (6,1) -> 1.

R4. Block completion with written<cap: advance; source exhausted -> 0;
tag ff -> return written; else next block. Evidence: S2 notail cap>ds
-> 0; E5 short copies -> 0; valid controls.

R5. Net drop-END effect: trunc-at-ff and trunc-inside-last-block are
indistinguishable on comp-final streams. The anomaly attaches to
comp-entry validation (R1), not to ff-position and not to
written==capacity.

## 6. Verdict vs S4.8

S4.8.a REJECT as stated. "Source ran out without END -> written iff
written==capacity" is false for comp-final streams: S1/M1/M2 notail
cap=ds -> 0 (3 direct counterexamples at completion caps), E2
boundary-exact 286162 -> 0. True only for raw-final streams (S2 notail
cap<=ds -> cap). Missing piece: R1 entry gate fires before capacity
logic; sentence 1's loop condition is also incomplete for the same reason.

S4.8.b QUALIFY. "Truncated stream into exactly-right-sized buffer can
return success-looking value" holds ONLY via R3 short-circuit (decoder
never reaches the truncation: M1/M2 small caps, E3b boundary) or via
raw-final written==cap (S2). A comp-final stream truncated of END never
succeeds at completion caps.

## 7. Unresolved

U1. R1 mechanism: C7 framing arithmetic vs decode-time 1-byte look-ahead
past block end. Observationally identical on all cells here. Discriminator
(feasible, not run): corrupt last-block foff so foff+10<remaining holds
while true extent differs, or vice versa; needs footer-corruption probes,
outside drop-END scope.
U2. Raw-block pos advance on short copy (framing 5+ds vs 5+copied):
unobservable in return value (both paths -> 0 or written==cap). No
discriminator in return-value space.
U3. Boundary-exact stop at a RAW block end with valid blocks following
(predict R3 -> written): needs mixed raw+comp stream; encoder not coerced
to emit one here.
U4. Trailing garbage after ff (valid+1 byte): adjacent but outside
truncation scope; not probed.
U5. Second Apple build cross-check (R3.41): all cells host-only
(macOS 27.0 26A428 arm64).
