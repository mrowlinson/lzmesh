# CKPT-03 s2 done
- ess/dss exact match APISWEEP: E00 323468, E01 1372044, E05 1388428, E09 8728460, dss 65536 all. rejects 6/6 zero.
- A64: 23B all levels, head 01400000, match 1.
- M4K: E00 4102, E01 353, E05 325, E09 325, match 1. level ratios mono.
- edges E05: enc0 1 ff, enc1 7 000100000041ff, trunc 23->19 dec 0, tiny cap8 ret8.
- one-shot works all levels. streaming absence != codec absence.
- next: lldb narrow stream sig, then s3 stream probes.
