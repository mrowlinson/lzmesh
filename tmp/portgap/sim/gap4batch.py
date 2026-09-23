#!/usr/bin/env python3
# gap4batch: persistent-proc client for batch_oracle (framed stdin/stdout).
# BatchOracle(root, binary): .run(op, sel, data, dec_size) -> (status, bytes)
# status in {ok, refused}; raises on protocol/process error.
# DST CAPACITY CONTRACT: dec_size is used VERBATIM as the Apple dst buffer
# capacity. Apple's decoder is slack-SENSITIVE on some mutants (observed:
# e01 blob 000108000075ff -> exact cap 1: ok/75; cap 1025: refused), so
# callers MUST pass len+1024 to match battery/DECODE_SIZE semantics.
import os, struct, subprocess, threading
ROOT = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portgap/sim"
R26 = "/Library/Developer/CoreSimulator/Volumes/iOS_23F77/Library/Developer/CoreSimulator/Profiles/Runtimes/iOS 26.5.simruntime/Contents/Resources/RuntimeRoot"
R27 = "/private/var/run/com.apple.security.cryptexd/mnt/com.apple.iPhoneOS.SimulatorRuntime-v24.1.434.0.OkI0pG/Library/Developer/CoreSimulator/Profiles/Runtimes/iOS 27.0.simruntime/Contents/Resources/RuntimeRoot"
RTV = "/private/var/run/com.apple.security.cryptexd/mnt/com.apple.AppleTVOS.SimulatorRuntime-v24.10.360.0.8eL9dm/Library/Developer/CoreSimulator/Profiles/Runtimes/tvOS 27.0.simruntime/Contents/Resources/RuntimeRoot"
BIN_SIM = f"{ROOT}/batch_oracle_sim"
BIN_TVOS = f"{ROOT}/batch_oracle_tvos"
class BatchOracle:
    def __init__(self, root, binary):
        env = dict(os.environ, DYLD_ROOT_PATH=root)
        self.p = subprocess.Popen([binary], stdin=subprocess.PIPE,
                                  stdout=subprocess.PIPE,
                                  stderr=subprocess.DEVNULL, env=env)
        self.lock = threading.Lock()
        self.nops = 0
    def _rd(self, n):
        b = b""
        while len(b) < n:
            c = self.p.stdout.read(n - len(b))
            if not c:
                raise RuntimeError("batch oracle EOF/err")
            b += c
        return b
    def run(self, op, sel, data, dec_size=0):
        req = struct.pack(">BII", 1 if op == "dec" else 0, sel, len(data)) + data
        if op == "dec":
            req += struct.pack(">I", dec_size)
        with self.lock:
            try:
                self.p.stdin.write(req)
                self.p.stdin.flush()
            except BrokenPipeError:
                raise RuntimeError("batch oracle pipe broken")
            st = self._rd(1)[0]
            (ln,) = struct.unpack(">I", self._rd(4))
            out = self._rd(ln) if ln else b""
            self.nops += 1
        if self.p.poll() is not None:
            raise RuntimeError(f"batch oracle exited rc={self.p.returncode}")
        return ("ok", out) if st == 0 else ("refused", b"")
    def close(self):
        try:
            self.p.stdin.close()
        except Exception:
            pass
        self.p.wait(timeout=30)
