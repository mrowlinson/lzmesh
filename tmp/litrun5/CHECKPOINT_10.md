# CHECKPOINT_10 — cells 09-10 flushed
- 09 R62816 (L32,d1) ds62851 t1tokfe dsym00 sb0 empty-bs REJECT ret0 sha-bin fc1c0860…cfd515d
- 10 R62816 (L64,d256) ds62883 t1tokff dsym2f sb5 suffix0 bs5B (lane00+idx01000008) REJECT ret0 sha-bin d4c74501…14c42b65
- R-fixed holds across (L,d): (16,8)R ds62835 + (32,1) ds62851 + (64,256) ds62883 all REJECT.
- need: suffix-bs positive control (R60000 L64 d256 expect ACCEPT) to prove cell10 REJECT not malformed.
