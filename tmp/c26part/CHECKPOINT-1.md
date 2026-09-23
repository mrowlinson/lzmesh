# C26PART checkpoint 1 — harness live
- c26.c built clean, dlopen("libcompression.dylib") OK via shared cache (no on-disk dylib on box)
- host macOS 27.0 26A428 (matches 03 §7 audience build)
- scratch: E05 1388428/65536; E01 1372044/65536; E00 323468/65536; E09 8728460/65536 — exact, all 4
- dst canary 0xCC, full-dst dump to outfile every call, ret+dirty+head32 on stdout
- next: driver grid_a..e.py
