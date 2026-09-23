# CKPT-02: harness live, inputs gen
- BUILD: xcrun clang -O2 e00huff_probe.c OK
- SCRATCH: enc(E00)=323468 dec(E00)=65536; enc(E05)=1388428 dec(E05)=65536 — matches E00STORE + 03-appx
- INPUTS: 12 files gen OK (trio + 8 sweep + 2 trig)
- NEXT: encode trio+sweep @E00, parse blocks
