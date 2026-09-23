# CKPT-01 — baselines clean
- build ok: base 0x196303000 enc 0x1963549d8 dec 0x1963095a4 scratch 65536/1388428, match IDXHIST3
- corpora own: sweep 20 (per1..20 @4K), trig 20, bound 32 (13..20 x 1K/4K/16K/64K)
- batch E05: sweep ok20 fail0, trig ok20 fail0, bound ok32 fail0
- walks: all clean (sweep 20/20, trig 20/20 incl empty/1B/2B degenerate, bound 32/32)
- enc sizes: sweep per1 27 .. per20 53 (jump per8 36 -> per9 42 noted), bound size-invariant per period, trig D32_64k 3 blocks 42633B else 1 block
- next: own lldb hist driver (SB API), test import + launch + slide + x23 read
