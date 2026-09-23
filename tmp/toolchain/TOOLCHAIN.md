# TOOLCHAIN.md — clean-room RE toolchain verification

Date: 2026-09-16. Host: macOS 27.0 (26A428), arm64, SIP disabled.
Scratch: /Users/mrowlinson/Projects/LZMESH/tmp/re/toolchain/
Raw evidence: runtimes.txt, versions.txt (same dir).
Read-wall: KICKOFF-CLEANROOM.md + docs/03-clean-room-re.md only. No repo files touched.

## Evidence lines (TOOLCHAIN=<path>)

TOOLCHAIN=/opt/homebrew/Cellar/ghidra/12.0.4/bin/ghidraRun
TOOLCHAIN=/opt/homebrew/Cellar/ghidra/12.0.4/libexec/support/analyzeHeadless
TOOLCHAIN=/opt/homebrew/bin/ipsw
TOOLCHAIN=/Applications/Xcode.app/Contents/Developer/Toolchains/XcodeDefault.xctoolchain/usr/bin/clang
TOOLCHAIN=/Applications/Xcode.app/Contents/Developer/usr/bin/lldb
TOOLCHAIN=/Applications/Xcode.app/Contents/Developer/usr/bin/xcodebuild
TOOLCHAIN=/Applications/Xcode.app/Contents/Developer/usr/bin/simctl
TOOLCHAIN=/Applications/Xcode.app/Contents/Developer/Toolchains/XcodeDefault.xctoolchain/usr/bin/otool
TOOLCHAIN=/Applications/Xcode.app/Contents/Developer/Toolchains/XcodeDefault.xctoolchain/usr/bin/nm
TOOLCHAIN=/Applications/Xcode.app/Contents/Developer/Toolchains/XcodeDefault.xctoolchain/usr/bin/dyld_info
TOOLCHAIN=/Applications/Xcode.app/Contents/Developer/Toolchains/XcodeDefault.xctoolchain/usr/bin/objdump
TOOLCHAIN=/Applications/Xcode.app/Contents/Developer/Toolchains/XcodeDefault.xctoolchain/usr/bin/vtool
TOOLCHAIN=/usr/bin/xxd
TOOLCHAIN=/Applications/Xcode.app/Contents/Developer/Toolchains/XcodeDefault.xctoolchain/usr/bin/strings
TOOLCHAIN=/opt/homebrew/bin/python3
TOOLCHAIN=/usr/bin/awk

## 1. Ghidra 12.0.4 — PASS

- ghidraRun exists: -r-xr-xr-x 1 mrowlinson admin 167 Mar 31 04:05 /opt/homebrew/Cellar/ghidra/12.0.4/bin/ghidraRun
- Symlink: /opt/homebrew/bin/ghidraRun -> ../Cellar/ghidra/12.0.4/bin/ghidraRun
- Cellar holds single version: 12.0.4
- application.properties: application.version=12.0.4
- Headless smoke (no project, usage only): analyzeHeadless with no args -> usage text, exit 0
- Java: openjdk 25.0.2 Temurin LTS (25.0.2+10-LTS), mixed mode
- Note: analyzeHeadless has no --version flag; usage-print + properties file = version evidence

## 2. ipsw 3.1.666 — PASS

- Path: /opt/homebrew/bin/ipsw -> ../Cellar/ipsw/3.1.666/bin/ipsw
- Version: 3.1.666, BuildCommit fc3a83c65b23edba60c75e950e369e60a926cc5b (matches 03 §3.1: 3.1.666 fc3a83c6)
- Note: `ipsw --version` rejected (unknown flag); correct form `ipsw version`
- Read-only smoke: `ipsw dyld info <host-cache> -V` exit 0, metadata only, no extraction
  - Cache: dyld_v1 arm64e, macOS, OS 27, 4088 images, 79 subcaches
  - Cache UUID EA2C265E-297C-39C2-8646-7D8A2DFF648A
  - Host cache dir: 82 entries (80 files + .map + .atlas shape), matches 03 §4.3 expectation

## 3. Xcode toolchain — PASS

- Xcode path (xcode-select -p): /Applications/Xcode.app/Contents/Developer
- xcodebuild: Xcode 27.0, Build 27A266a (matches 03 audience line)
- clang: Apple clang 21.0.0 (clang-2100.3.34.2), target arm64-apple-darwin27.0.0
- lldb: lldb-2103.0.34.103, Swift 6.4 (swiftlang-6.4.0.34.1 clang-2100.3.34.1)
- simctl: /Applications/Xcode.app/Contents/Developer/usr/bin/simctl, help prints, exit 0
- SDK: /Applications/Xcode.app/Contents/Developer/Platforms/MacOSX.platform/Developer/SDKs/MacOSX.sdk
- Sim runtimes installed (xcrun simctl runtime list -v), 2 total (15.4G):
  1. iOS 27.0 (24A434), Ready, arm64, cryptex-mounted — TARGET 1 present, zero download
  2. iOS 26.5 (23F77), Ready, arm64, mounted at /Library/Developer/CoreSimulator/Volumes/iOS_23F77 — TARGET 1b present
- Stage 0 unblocked: both §2.4 and §2.5 targets on disk; no xcodebuild -downloadPlatform needed

## 4. Binutils + python3 + awk — PASS

- /usr/bin/otool + xcrun otool present; version: cctools-1040, disassembler LLVM 21.0.0
- /usr/bin/nm + xcrun nm present; version: llvm-nm, Apple LLVM 21.0.0
- /usr/bin/dyld_info + xcrun dyld_info present; no --version flag (usage prints, exit ok)
- /usr/bin/objdump + xcrun objdump present; version: Apple LLVM 21.0.0
- /usr/bin/vtool + xcrun vtool present; usage prints (-show/-show-build/-show-source/-show-space)
- /usr/bin/xxd present; version: xxd 2025-08-24 by Juergen Weigert et al.
- /usr/bin/strings + xcrun strings present; no --version flag (cctools usage, Apple LLVM 21.0.0 toolchain)
- python3: /opt/homebrew/bin/python3 -> ../Cellar/python@3.14/3.14.6/bin/python3; version Python 3.14.6
- awk: /usr/bin/awk, BWK awk version 20200816; strtonum ABSENT — `awk 'BEGIN{print strtonum("0x10")}'` -> "calling undefined function strtonum", exit 2. R3.22 holds: python3 for hex arithmetic.

## 5. Host facts — PASS

- SIP: disabled (csrutil status: "System Integrity Protection status: disabled.")
- arch: arm64 (uname -m arm64; Darwin 27.0.0 RELEASE_ARM64_T6000)
- Disk: /dev/disk3s1s1 1.8Ti total, 286Gi avail, 5% used
- ncpu: 10 (hw.ncpu=10, physical=10, logical=10)
- mem: 34359738368 (32 GiB)
- OS: macOS 27.0 build 26A428 (matches 03 audience line)

## One line per tool version

- ghidra: 12.0.4 (/opt/homebrew/Cellar/ghidra/12.0.4, analyzeHeadless usage exit 0, java 25.0.2 Temurin)
- ipsw: 3.1.666 fc3a83c6 (/opt/homebrew/bin/ipsw; dyld info -V exit 0)
- clang: Apple 21.0.0 (clang-2100.3.34.2)
- lldb: 2103.0.34.103 (Swift 6.4)
- xcodebuild: Xcode 27.0 27A266a
- simctl: Xcode 27.0 bundled; runtimes iOS 27.0 (24A434) + iOS 26.5 (23F77)
- otool: cctools-1040 / LLVM 21.0.0
- nm: Apple LLVM 21.0.0
- dyld_info: present (no version flag)
- objdump: Apple LLVM 21.0.0
- vtool: present (Xcode 27.0 cctools)
- xxd: 2025-08-24
- strings: present (cctools, no version flag)
- python3: 3.14.6 (Homebrew)
- awk: BWK 20200816, no strtonum (use python3)
- host: SIP disabled, arm64, 286Gi free, ncpu 10, macOS 27.0 26A428

## Unresolved list

- None. All 5 checks pass. No tool missing, no version mismatch vs 03 expectations.
- Minor notes (not blockers): analyzeHeadless/dyld_info/strings/vtool expose no --version flag; version pinned via bundle/toolchain instead. Ghidra GUI (ghidraRun) existence verified, not launched (headless smoke only, per brief).
