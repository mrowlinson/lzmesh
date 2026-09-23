#!/usr/bin/env python3
"""R8 R7R1-close confirm: redrive R7's 29 refused keys + full e00-51B census
on the M38 campaign binary. Port must now ACCEPT-EXACT everywhere R7 refused.
Own-wall inputs only: round7 key list (read-allow) + oraclecache blobs."""
import os, re, subprocess, zipfile
FB = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fullbattery/"
R7LOG = FB + "round7/dec_triage.log"
PORT = FB + "round8/bin-port-r8-1524-109720"
ORA = FB + "oracle_probe"
CACHE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/oraclecache/"

def dec(cli, data, n):
    env = dict(os.environ, DECODE_SIZE=str(n + 1024))
    p = subprocess.run([cli, "dec", "e00"], input=data, stdout=subprocess.PIPE,
                       stderr=subprocess.PIPE, timeout=120, env=env)
    st = "ok" if p.returncode == 0 else ("refused" if p.returncode == 10 else "crash%d" % p.returncode)
    return st, p.stdout

keys = []
for line in open(R7LOG):
    m = re.match(r"(s\d+-n\d+-\S+) 0xe00 n=(\d+) olen=51 ", line)
    if m:
        keys.append((m.group(1), int(m.group(2))))
assert len(keys) == 29, len(keys)
z = zipfile.ZipFile(CACHE + "e00.zip")
flip = 0
for iid, n in keys:
    blob = z.read("%s.e00.bin" % iid)
    assert len(blob) == 51 and blob[:1] == b"\x01", iid
    so, bo = dec(ORA, blob, n)
    sp, bp = dec(PORT, blob, n)
    ok = (so == "ok" and len(bo) == n and sp == "ok" and bp == bo)
    flip += ok
    print("%s n=%d oracle=%s:%d port=%s:%d %s" % (iid, n, so, len(bo), sp, len(bp), "FLIP-ACC-EXACT" if ok else "***STILL-REFUSED***"))
print("R7R1-29 on M38: %d/29 flip REF->ACC-exact" % flip)

# Full e00-51B census: every 51B oracle stream must now port-decode.
names = [n for n in z.namelist() if n.endswith(".e00.bin")]
c51 = [n for n in names if z.getinfo(n).file_size == 51]
acc = ref = 0
refused = []
for nm in sorted(c51):
    blob = z.read(nm)
    iid = nm[:-len(".e00.bin")]
    m = re.match(r"s\d+-n(\d+)-", iid)
    n = int(m.group(1))
    sp, bp = dec(PORT, blob, n)
    if sp == "ok" and len(bp) == n:
        acc += 1
    else:
        ref += 1
        refused.append((iid, sp, len(bp), blob[:1].hex(), n))
print("e00-51B census: total=%d port-acc=%d port-ref=%d" % (len(c51), acc, ref))
for r in refused[:30]:
    print("  STILL-REFUSED:", r)
print("CLOSE-VERDICT:", "CLOSED" if (flip == 29 and ref == 0) else "OPEN-ROWS-REMAIN")
