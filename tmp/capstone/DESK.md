# DESK.md — objdump+capstone batch scripts (03 §3.4/§5 follow-up, code only)

Dir: `/Users/mrowlinson/Projects/LZMESH/tmp/re/capstone/`. No Apple-binary runs here (siblings' job).
Read-wall: KICKOFF-CLEANROOM.md + docs/03-clean-room-re.md + tmp/re/toolchain/TOOLCHAIN.md only.

## 0. CAPSTONE=no — objdump-only mode

- `/opt/homebrew/bin/python3` (3.14.6): `import capstone` → ModuleNotFoundError. pip list 17 pkgs, no capstone.
- `/usr/bin/python3`: same, absent.
- No installs attempted (brief forbids). All 3 scripts pure objdump/otool/nm + stdlib python3/sh.
- Unresolved #1: capstone unavailable → no programmatic disasm; loop_hunt parses objdump TEXT (works, brittle to format drift).

## 1. Scripts

- `func_dump.sh <macho> <symbol> [out]` → stdout `OUT= SYM= INSNS= MODE=`. Pass 1: `objdump --macho --disassemble --syms --disassemble-symbols=V` (both `_` variants), ALWAYS awk re-sliced (flag silently ignored on some inputs — smoke1 proved it). Pass 2 fallback: full dump + awk slice. OUT = header + slice + `--syms` appendix. Exit 1 + positive-control hint when label never seen.
- `const_regions.py <macho> [--out F]` → columns `vmaddr fileoff size section segment zf type name`. Parses `otool -l` sections + `nm -an` data syms (types sSdDbB). Sizes upper bounds (R3.21), hex via int(x,16) (R3.22). zf=Z flags S_ZEROFILL (fileoff nominal).
- `loop_hunt.py <disasm.txt>` → stdout hits, addr-led: BACKEDGE (b/b.cc/cbz/cbnz/tbz/tbnz, target<pc; bl/blr/br excluded), ADRPLDR (adrp xR + ldr/add/… use ≤6 insns), ACCUM64 (lsl-shift+orr pair ≤4, fused `orr …,lsl#k` single, rare extr/madd/umulh/bfi/ubfx…). stderr counts. Exit 0 on clean parse incl. zero hits.

## 2. Format facts (measured, Apple objdump/LLVM 21.0.0)

- Mach-O labels `_sym:` col 0 (NOT `addr <sym>:` ELF style). Filename header `x.dylib:` same shape — exact-match only.
- Insn addr field space-padded (`     458:`) vs full-width (`1000004b0:`) — leading-`\s*` mandatory.
- Tab (not space) between last byte and mnemonic — bytes-group must accept `[ \t]`.
- Branch targets short (`0x47c`) on dylib, slid (`0x1000004e4`) on exe — same base as pc either way, `<` compare valid.

## 3. Smoke (self-built Mach-O only: probe.c + tables.c, xcrun clang -O1, arm64)

- Targets: `probe` (exe, 33640 B), `libprobe.dylib` (33584 B). bitpump = shift-or loop + 3 const refs.
- func_dump: dylib bare 19 insns exact, dylib `_` 19, exe 19; slice holds `_bitpump:` label only; negative `_no_such_symbol_xyz` exit 1. PASS.
- const_regions: syms=4 mapped=4 unmapped=0. gBucket 32 B, gOrder 8, gMagic 8, all __const/__TEXT. xxd at reported fileoff 0x580 = `00000000 08000000 10000000 20000000 40000000 80000000 00010000 00020000` — byte-exact vs tables.c. PASS.
- loop_hunt bitpump: insns=19/19, backedge=1 (b.ne loop), adrpldr=3 (gMagic/gBucket/gOrder), accum64=1 (fused orr+lsl#8). main: 44/44, backedge=1 (inlined loop b.ne), 2× bl (atoi/printf) correctly NOT reported. PASS.
- Logs: smoke1.log (pre-fix false-green, kept as evidence), smoke2.log, smoke3.log.

## 4. False-green caught in smoke (not shipped)

- v1 assumed ELF label format → dylib slices empty AND `--disassemble-symbols` with bogus name dumped all 63 insns, accepted as success (exit 0). Fix: Mach-O label/insn regexes + mandatory awk re-slice + label-must-be-seen gate. Negative control now exits 1.

## 5. Unresolved

1. capstone missing on both pythons → TEXT parsing only; re-evaluate if sibling installs it (needs owner approval).
2. func_dump `--syms` appendix: full table appended (noisy on big libs); loop_hunt skips it safely (no `hex:` shape) — cosmetic only.
3. ADRPLDR window (≤6) + reg-reuse: heuristic, may mis-pair on dense code; addrs only, triage-grade by design.
4. Not run against any Apple binary (out of scope for this role) — first real-target run belongs to Stage 0/1 operators.
