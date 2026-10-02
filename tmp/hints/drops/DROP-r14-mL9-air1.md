# DROP-r14-mL9-air1 (runscan-v2 Air n=35: HOLD +3.6 OV flagship, 0 slower)

lane: r14-mL9 | base 992a8804 vs new 3fcff538 (staged+pinned) | box Air 27.0.1 ncpu8 clang21 pin t0l0.
gates: builds warn 0/0; WARMUP discarded; load1 1.32 flat x10; rows 168/168 x10; rc=0; CMP-EXACT local.
slot: claim-polled absent pre-push + pre-submit; prescreen idle; in-script quiet-wait + 60s cooldown; BB quiet (none pre/A/B). remote surgical-rm verified.

## numbers (rel% within-run; gap-pp vs R14 matrix-1 apples)

- mL9e FLAGSHIP: 105.22 (100.92-105.72) -> 108.98 (104.43-110.05) = +3.6% OVERLAP (bands touch). gap -64.8 -> -63.3 (+1.5pp).
- mL5e: 131.86 -> 137.97 = +4.6% SEP. gap -62.5 -> -60.5 (+2.0pp).
- tL9e: 80.10 -> 81.22 = +1.4% SEP. tL5e: 102.12 -> 103.56 = +1.4% SEP.
- rest: 20 OV (enc L1s +0.9/+3.2 OV, L0s/zeros ~0, all dec OV incl mL9d -2.0 OV noise).
- verdicts: 3 SEP all opt-faster / 21 OV / 0 SEP-slower.
- base drift vs matrix-1: mL9e 105.22 vs 104.43 (+0.8%, in-band); tL9e 80.10 EXACT.

## verdict

- HOLD (green below bar: flagship +3.6 OV < 5; best SEP +4.6 < 5; H5/l1cont2/tl1stack-HOLD precedent). banked e3 stack for R15 (3fcff538).
- PMU price RANGE +2.5-4.5: LANDED INSIDE (+3.6). mem-diet model validated.
- no mirror (HOLD stands on mechanism + bytes; direction uniform +0.9-4.6 across L1/L5/L9 enc).
