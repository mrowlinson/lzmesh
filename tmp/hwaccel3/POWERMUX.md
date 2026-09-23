# POWERMUX.md — parent-side powermetrics rails check (U-HW3)

Method: Apple powermetrics via root helper, hwprobe workload (own harness,
8MB mixed input, LZMESH 0xE05) vs idle baseline. Host MacBookPro18,4 M1 Max.

Loaded (decode spinning, 6 samples x2s, powermetrics2.txt):
- CPU 14994/17299/18341/20755/17825/18406 mW
- GPU 3765/3781/3434/3952/3150/3470 mW
- ANE 155/60/104/98/35/97 mW

Idle baseline (3 samples x2s, powermetrics-idle.txt):
- CPU 18762/19594/19481 mW (elevated: agent load in background)
- GPU 3626/3359/3646 mW
- ANE 84/17/89 mW

Workload timing (hwprobe own print): 8MB in, enc 1045142B,
dec 4.758ms/iter => ~1.76GB/s single-thread decode.

Verdict: NO ANE/GPU engagement. ANE loaded 35-155mW vs idle 17-89mW
(active ANE draws watts). GPU loaded 3.1-3.9W vs idle 3.4-3.6W,
no delta. CPU delta masked by background load; hwprobe per-iter
timing consistent with scalar/NEON CPU decode. U-HW3 CLOSED (MEASURED).
Limitation: single host/build (macOS 27.0 26A428, M1 Max); rails are
package-level, not per-process attributed.
