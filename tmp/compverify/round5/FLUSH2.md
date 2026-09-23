# ROUND5-FLUSH2 — M12 3-leg proof POSITIVE (independent confirmation)

m12proof.py (R4-verbatim) -> m12proof.json. All on frozen M19 binary.

L0 62881 e00 (port 53B, oracle 79B, heads unchanged vs R4):
- leg1 port-dec-port53: rc=0 62881B byte-exact (R4: rc=10) FIXED
- leg2 oracle-dec-port53: rc=0 62881B byte-exact (R4: rc=10) FIXED
- leg3 port-dec-oracle79: rc=0 byte-exact (stays PASS)
- leg4 control 62880 27B: self + oracle-dec both PASS (frozen)

L0 sizes: 65535 now self=PASS + o_dec_p=PASS (R4: exit-10 both) FIXED;
32768/65536/100000 all 3 legs PASS (65536/100k port-RAW-by-design).
General 62881 e01/e05/e09: 27B self+oracle PASS (unchanged).
U15 pins: aaba100 e05/e01 28v29, g4neg 32v33, all self+oracle PASS.

M12 CLOSED as roundtrip — merge-proof 3/3 reproduced independently.
Byte-identity vs oracle 79B still open (2-blk vs 3-blk, G8).

Next: task 3 full COMP corpus + cross-checks.
