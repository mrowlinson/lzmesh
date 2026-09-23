# Q13-REQUEST — FLOORS-SCOPE probe (CC floors u255/256/300 vs oracle)

Scope: answer R26 floors-scope-ruling empirically (verdict can't self-rule).
Wall: sibling ONLY; reads = Q12-ANSWERS + GAPLOG-u6z + R26-NOTES + SPECFINAL-v2
§§1.6/3.10/4.4 (S5.13 ABSENT, S5 ends S5.9 — verified via headers) + own rig.
Port leg CARRIED from u6z both-trees record (GAPLOG: floors refuse x3
structural; lane+M36 redrive out of wall — lanes forbidden; Q12 precedent).

## Vectors (5, all D1-base twin-pattern, forged per u6z CC method)

Base = Q12 r037 OL-twin container (ds=45, bo=fo=24, lit="AXXBY", tok=07c740,
footer modes=0/tokc=3/litc=5/distc=0). Floors swap ONLY the len-region match
encoding to ff+u32le(u) (S3.10 minimal multi-byte form), lenc=7 kept
count-consistent (len==lenc, framing-validated pre-probe).

| id  | shape        | len-region (7B)      | lenc | hex |
| F1  | floor u=255  | ff ff000000 0002     | 7 | `012d00000018001800415858425907c740ffff000000000200000300070005000000ff` |
| F2  | floor u=256  | ff 00010000 0002     | 7 | `012d00000018001800415858425907c740ff00010000000200000300070005000000ff` |
| F3  | floor u=300  | ff 2c010000 0002     | 7 | `012d00000018001800415858425907c740ff2c010000000200000300070005000000ff` |
| C1  | CC u20 OL (=r037) | ff 14000000 0002 | 7 | `012d00000018001800415858425907c740ff14000000000200000300070005000000ff` |
| C2  | FZ-mirror (=r012) | ff 14000000 0002 | 3 | `012d00000018001800415858425907c740ff14000000000200000300030005000000ff` |

C1/C2 bytes EXACT from Q12-ANSWERS (in-wall). F1-F3 = r037 with len-region
u32 swapped (F1 minimal-5B `ffff000000` per S3.10 "Value 255 -> 5B").

## Predictions (per Q12 gap-iii)

Oracle gate = count/form-consistency (Q12 mechanism). Floors count-consistent
-> oracle ACC (clamp to ds per S4.4) vs port REF structural (u6z) = DIVERGE.
C1: oracle ACC exact 45B (==D1), port ACC (u6z) = AGREE. C2: oracle REF,
port REF = AGREE. Scope consequence: floors-DIVERGE -> new P1 row (port
structural-refuse vs oracle clamp-accept); floors-AGREE-both-REF ->
G16-unqualified-GREEN (scope ruling moot, port==oracle on floors too).

## Method + budget

Own rig oq13 (own transcription of oq12; <compression.h> 0xE0x only).
Smoke enc "test" e05 uncounted (Q8 rule, expect == R12 pin 10B `000400000074657374ff`).
Decodes COUNTED, cap = rawlen+1024 = 1069 (D1 raw 45B) all vectors, x3
independent dec invocations each (Q8/Q12 method). Budget: 5x3 = 15/15.
Port leg: carried (see top). No commits. Flush ANSWERS after each vector set.
