# WEB-T3-BITSTREAM (web research note: fast bitstream-emit techniques vs put_l0)

lane: r28-mL9 | 2026-10-05T10:30Z | 1 search (familiar ground; T3-new-mechanism check).
query: fast Huffman encoder bit buffer optimization techniques table-driven bitstream write.

## hits (10, generic; none directly transferable)

- GPU Huffman (4-stage: hist/codebook/canonize/encode-concat) — throughput
  architecture, not single-stream latency. no transfer.
- ANS paper (1311.2540): block-renormalization (transfer bit blocks of known
  size vs per-symbol renormalization). put_l0 ALREADY block-renormalized
  (32-bit drain). no transfer (validates current shape).
- HW accel / patents / QPACK / tANS: decode-side or arch-specific. no transfer.
- Shannon-Fano blog: table-driven multi-bit peek = DECODE-side. no transfer.

## verdict

negative result: no unbanked emit-side mechanism found; put_l0's combined
code|len table + mask-free clone + 32-bit block drain already matches
published fast-emit practice. T3 stays: put_l0 body exhausted (t3poskill1 +
tL5d magnitude exoneration); new locus class needs memo steer (Q-2c open),
not literature.
filed on lane branch tmp/ per brief (web step mandatory).
