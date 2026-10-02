# DROP-r15-mL9-gates1 (stack 123e6a8f: direct77 + units-x2 GREEN)

lane: r15-mL9 | new enc 123e6a8f (runscan-v2 + G1) | base cli-base 992a8804.

## numbers (first-hand)

- 57904-direct 57904/0 (502.8s) NEW=0 (NVME out dir, NVME bin copies).
- units default 1083/1076 rc0 0FAIL 0SKIP m19-cli-cap 16.
- units TRUE-scalar 1083/1076 rc0 0FAIL 0SKIP (clean rebuild -DLZMESH_SCALAR=1, 4 scalar cc lines, warn 0). (first scalar attempt VOIDed by me: 1074/1067 + SKIP=1 from missing port_cli after make clean; rebuilt via make all + rerun.)
- corpus 12/12 pins IDENT (DROP-bytes1); FULL/HOLD/FRESH NEW=0 (DROP-bytes1).
- smoke x2 running (scalar-first: tree currently scalar; default after rebuild).

## air/serial

- Air queue: matrix holder (~15min) -> tl1 2nd -> me 3rd. PMU FREE; claiming after smoke.
