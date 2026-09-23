#!/usr/bin/env python3
"""Black-box probe: valid-stream DEC_ZERO_ASYM triage. No lane reads."""
import os, subprocess, sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fuzzharness")
from common import structured_inputs, run_case

ORACLE = ["/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fuzzharness/oracle_probe"]
PORT = ["/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/port_cli"]
SIZES = [0,1,2,3,5,8,9,16,21,22,31,32,33,63,64,65,100,127,128,129,255,256,257,511,512,513,1000,1024,1025,4095,4096,4097,9999,16384,65536]

def one(argv, op, sel, data, ds=None):
    return run_case(argv, op, sel, data, ds)

# regen seed0 inputs, oracle-enc at e05, compare dec
fails, passes = [], []
for iid, data in structured_inputs(0, SIZES):
    enc = one(ORACLE, "enc", 0xe05, data)
    if enc["status"] != "ok":
        print(iid, "ORACLE-ENC", enc["status"])
        continue
    stream = enc["out"]
    o = one(ORACLE, "dec", 0xe05, stream, len(data))
    p = one(PORT, "dec", 0xe05, stream, len(data))
    ok = (o["status"] == "ok" and p["status"] == "ok" and o["out"] == p["out"])
    # also check o out == data (roundtrip)
    ort = (o["status"] == "ok" and o["out"][:len(data)] == data)
    row = (iid, len(data), len(stream), o["status"], p["status"], ok, ort)
    (passes if ok else fails).append(row)
    print("%-22s raw=%6d stream=%6d oracle=%-7s port=%-7s agree=%s ort=%s" % row)

print("FAIL=%d PASS=%d" % (len(fails), len(passes)))

# deep probe first 3 fails: vary decode_size and selector on port side
print("--- deep probe ---")
n = 0
for iid, raw_len, stream_len, ost, pst, ok, ort in fails[:3]:
    # re-fetch stream
    for iid2, data in structured_inputs(0, SIZES):
        if iid2 == iid:
            break
    stream = one(ORACLE, "enc", 0xe05, data)["out"]
    print("== %s raw=%d stream=%d ==" % (iid, raw_len, stream_len))
    print("   stream head hex:", stream[:32].hex())
    print("   stream tail hex:", stream[-16:].hex() if stream else "")
    for ds in [raw_len, raw_len + 1024, 65536, 1 << 20]:
        p = one(PORT, "dec", 0xe05, stream, ds)
        print("   port dec_size=%7d -> %s outlen=%d detail=%s" % (ds, p["status"], len(p["out"]), p["detail"][:100]))
    for sel in [0xe00, 0xe01, 0xe05, 0xe09, 5, 0]:
        p = one(PORT, "dec", sel, stream, raw_len)
        print("   port sel=%5s -> %s outlen=%d" % (hex(sel), p["status"], len(p["out"])))
    o = one(ORACLE, "dec", 0xe05, stream, raw_len)
    print("   oracle dec -> %s outlen=%d match_input=%s" % (o["status"], len(o["out"]), o["out"][:raw_len] == data if o["status"]=="ok" else "-"))
    # port-encodes-own? (encoder path sanity)
    pe = one(PORT, "enc", 0xe05, data)
    print("   port enc -> %s outlen=%d" % (pe["status"], len(pe["out"])))
    if pe["status"] == "ok":
        pd = one(PORT, "dec", 0xe05, pe["out"], raw_len)
        od = one(ORACLE, "dec", 0xe05, pe["out"], raw_len)
        print("   port-self dec: port=%s oracle=%s" % (pd["status"], od["status"]))
    n += 1
