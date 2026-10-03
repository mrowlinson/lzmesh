# DROP-r18-mL9-bytes1 (union' bytes COMPLETE: FULL/HOLD/FRESH/d77 + units x2 + smoke x2)

lane: r18-mL9 | base c9f8cefd vs union' 91e0c10c | NVME CLIs warn 0.
- prescreen: FULL 12784/0 (665.2s) + HOLD 3008/0 (174.9s) + FRESH 3008/0 (202.9s) + d77 57904/0 (4290.6s). PASS all.
- units: 1076/6/0 x2 (default + TRUE-scalar, rc0) + base IDENTICAL 0-diff.
- smoke oracle e05: 1232/0 x2 (97.2s + 112.6s). PASS.
- H9-sink bytes: FULL/HOLD/FRESH 0 + units 1076/6/0 x2 (IDENTICAL union') + smoke 1232/0 x2 + pad FULL 12784/0 PASS; H9-d77 RUNNING (0 findings).
- staged bins (ab1/abh9/ablay) recon IDENTICAL all levels x3 runs.
