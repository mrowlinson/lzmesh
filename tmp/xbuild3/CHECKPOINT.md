# XBUILD3 checkpoint 1 — own acquisition
- terse fragments. No commits. Writes ONLY tmp/xbuild3.
- B265 standalone: 961088 B, sha 5b66dd288f0b1e03206ae5cb5c2b76401c0cf38c6dbaff8b1893df8f25f7d54e (src+own-copy identical).
  arm64, nm 621, Pal 4/4, Msh 0, control 1. __text 371132 __const 485569 __cstring 311.
- B270 cache-only (no standalone dylib): main 2043297792 B sha 261b3c34a02657479cb77e0b87ec4b93dc1c20c4a7325b6ab7b2e8370947a0ef;
  .01 1786019840 B sha b3751143a1b94e2f6798adf77bcd2c7c24755f3e9ef4aa83c2f6ce376f646396. ipsw 3.1.666 fc3a83c6.
- Host: macOS 27.0 26A428. No /usr/lib/libcompression file (cache-only). SDK stubs present (MacOSX + Sim27.0).
- Next: Msh evidence B270 via ipsw; build xharness3 (sim + host); battery a/b/c/d.
