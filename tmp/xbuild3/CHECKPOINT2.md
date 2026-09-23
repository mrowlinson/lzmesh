# XBUILD3 checkpoint 2 — harness + route proven
- xharness3.c own (dlopen+dlsym; LINKED host only). host: -lcompression. sim: -DNO_LINKED minos 16.0.
- Host E05 scratch dec 65536 enc 1388428. Sim265 E05 same. Sim270 E05 same.
- DYLD_PRINT_LIBRARIES: 265 libcompression UUID FB37CBA8-EE5B-3937-91D0-6CB3112F7D7F from 26.5 root;
  270 UUID C189795A-010B-3A19-A300-E1925AA9F62D from 27.0 root. Host cache untouched sim cells.
- B270 Msh: 7 funcs + 4 tables (33c/34c/35c/3a4), 658 syms via ipsw macho --symbols. No Pal.
- Next: run.py battery (a E00x3, b tie L1/L5, c E09 L3/d4095+d4096, d scratch), 3 builds.
