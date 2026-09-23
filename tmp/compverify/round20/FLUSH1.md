# COMPVERIFY-R20 FLUSH1 — reads + build (M36 DUT)

DUT: M36 tree (dec-u6x R10-refine + enc-u32 M35-frozen).
Reads done (allow-list only): COMPVERIFY-R19.md (full), DECISIONS.md
M1-M36 (full, 1421L), CLAIMS-AUDIT-R26.md (full), FUZZDEC-R10.md
(full), SPECFINAL-v2.md S1-S4 (partial, to L500), AMENDLOG.md (full
thru R6-entry + counts; tail below L500 pending).
Wall: read_file outside round20 only; no round19 scripts read
(names listed once via ls, contents untouched); no port .c/.h
content read (wc/ls metadata only); no oracle_probe contact;
no smoke; no commits; no make clean.

Build: `make all` exit 0, zero warnings (build-make.log: ar only,
tree already built).
Identity (black-box metadata):
- dec 1879 lines / 68842 B (mtime 12:58) = M36 u6x-final size EXACT
- enc 5735 lines / 206343 B (mtime 12:10) = M35 u32-final, FROZEN
- port_cli 109720 B sha8fcc95b8 (built 13:09) DIFFERS from R19
  M35 sha859b2255 (same size, dec-only delta, expected)
- bin-freeze/port_cli.frozen cmp-identical to live; ALL probes
  below vs frozen binary.
Enc frozen => durability expectation: 0-flip encoder-side, all
TC2/B2/TRAIL/R12CD sizes identical to R19.

Next: unit gate (expect 933/0 EXACT 34-bin per M36-T4).
