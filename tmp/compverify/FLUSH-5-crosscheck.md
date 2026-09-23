# FLUSH-5 — oracle cross-check byte-identity counts

- enc byte-ident: 33/101 = 29 RAW (28 short-runs all sels + random_300)
  + 4 END (n=0). Zero COMP byte-identical (48 COMP/COMP all differ).
- oracle dec(port enc): 49/101 (all 49 port-RAW; 0/48 port-COMP, exit 10).
- port dec(oracle enc): 29/101 (all 29 oracle-RAW; 0/68 oracle-COMP).
- No corruption anywhere: every COMP decode refusal is clean exit 10.
- run22/e05 pair: 23B both, exactly 1 diff byte @off10 (port 0x47 vs
  oracle 0x07) — reproduces MERGE-M7 token-lit-field finding.
- Gap shape: 16 port-RAW/oracle-COMP = all e00 runs (L0 run-COMP
  unimplemented by design); 4 more = non-run compressible (general
  COMP blocked: scheduler/R-100/R-002/Huffman).
