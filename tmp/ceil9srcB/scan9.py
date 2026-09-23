"""scan9.py — lldb in-process scan of host libcompression __text for TEST2 idiom bytes.
Run: lldb ... -o 'script import sys; sys.path.insert(0,"."); import scan9'
Range hardcoded from recon1.log (dyld cache slide stable within boot); verified below.
"""
import lldb

TEXT_START = 0x1963037C0
TEXT_SIZE = 0x653CC

PATS = {
    "add_w9_w28_9": bytes([0x89, 0x27, 0x00, 0x11]),
    "add_w8_w28_9": bytes([0x88, 0x27, 0x00, 0x11]),
    "add_w10_w22_9": bytes([0xCA, 0x26, 0x00, 0x11]),
    "cmp_w9_w3": bytes([0x3F, 0x01, 0x03, 0x6B]),
    "cmp_w8_w3": bytes([0x1F, 0x01, 0x03, 0x6B]),
    "ccmp_w9_w3_2_lo": bytes([0x22, 0x31, 0x43, 0x7A]),
}

dbg = lldb.debugger
t = dbg.GetSelectedTarget()
p = t.GetProcess()
err = lldb.SBError()
mem = p.ReadMemory(TEXT_START, TEXT_SIZE, err)
print("readmem ok=%d len=%d" % (err.Success(), len(mem) if mem else -1), flush=True)
if err.Success():
    for name, pat in PATS.items():
        hits = []
        i = 0
        while True:
            j = mem.find(pat, i)
            if j < 0:
                break
            hits.append(TEXT_START + j)
            i = j + 1
        print("%s nhits=%d %s" % (name, len(hits), " ".join("0x%x" % h for h in hits)), flush=True)
