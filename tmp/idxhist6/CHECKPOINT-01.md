# CHECKPOINT-01 — baselines reproduce IDXHIST5
- host macOS 27.0 26A428 arm64. addrs enc 0x1963549d8 dec 0x1963095a4 match IDXHIST5. slide presumed 0x4bbc000.
- 32/32 ok match=1. walks 32/32 clean single-block. dec_scratch 65536 enc_scratch 1388428 E05.
- pure21 enc54 pure24 enc57 pure32 enc65 match IDXHIST5 #01-03.
- c13 p21p4_4k enc64 tc3 litc21 dc3. c15 p24p8_8k enc69 tc4 litc24 dc3. c18 rand2K_p21 enc2148 tc1 litc2111 dc1. all match IDXHIST5 values.
- pattern byte=i%period validated. rand seeds s0-s3 same enc2148 (incompressible).
- next: lldb idx-register calibration on pure cells, then 5x + neighbors hist.
