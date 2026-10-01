#!/usr/bin/env python3
"""p24-memo LWW bed: last-writer-wins order-swap (oracle vs port, e09).

Plant: Q at P; p_new=P-1500, p_old=P-3000 share Q's 8-byte head (same
h1+h2 slots). Arm A: LONG(20) at p_old, SHORT(8+diverge) at p_new.
Arm B: swapped (SHORT old, LONG new). LWW predicts: both arms take
the NEWER content (A: len8@d1500, B: len20@d1500). OLD-take in arm A
falsifies LWW (older-visible/best-wins). Random plant bytes (no carrier
extension). Control: port side must take exactly the predicted take,
else INVALID + retry (K positions). Read takes via p24probe DUMP
(cross-dec oracle-via-port).
"""
import os
import random
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PORT_CLI = os.path.join(HERE, "port_cli")
ORACLE = os.path.join(HERE, "oracle_probe")
PROBE = os.path.join(HERE, "p24probe")

P0 = 131072
D_NEW = 1500
D_OLD = 3000
K = 24
N = 20


def run(cmd, data, env=None):
    e = dict(os.environ)
    if env:
        e.update(env)
    return subprocess.run(cmd, input=data, stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE, env=e)


def takes_of(blob):
    df = os.path.join(HERE, "lww.dump.tmp")
    if os.path.exists(df):
        os.remove(df)
    p = run([PROBE, "dec", "e09"], blob, env={"LZMESH_DUMP": df})
    assert p.returncode == 0
    out = []
    for ln in open(df):
        f = ln.split()
        if f[0] == "M":
            out.append((int(f[1]) + int(f[2]), int(f[4]), int(f[3])))
    return out  # (m, take, dist)


def take_at(takes, P):
    for (m, t, d) in takes:
        if m == P:
            return (t, d)
        if m < P < m + t:
            return ("COVERED", None)
    return ("LIT", None)


def build(text, P, long_at_old):
    r = random.Random(1000 + P + (1 if long_at_old else 0))
    head = bytes(r.randrange(256) for _ in range(8))
    ext = bytes(r.randrange(256) for _ in range(12))
    div_n = bytes(r.randrange(256) for _ in range(12))
    div_q = bytes(r.randrange(256) for _ in range(12))
    buf = bytearray(text)
    pn, po = P - D_NEW, P - D_OLD
    if long_at_old:
        # A: old=LONG(20), new=SHORT(8), Q matches 8 only
        buf[po:po + 20] = head + ext
        buf[pn:pn + 20] = head + div_n
        buf[P:P + 20] = head + div_q
        buf[pn + 8] = (buf[P + 8] + 1) % 256
        if buf[po + 8] == buf[P + 8]:
            buf[po + 8] = (buf[P + 8] + 2) % 256
    else:
        # B: old=SHORT(8), new=LONG(20), Q shares new's full 20
        buf[po:po + 20] = head + div_n
        buf[pn:pn + 20] = head + ext
        buf[P:P + 20] = head + ext
        buf[po + 8] = (buf[P + 8] + 1) % 256
    return bytes(buf)


def one_pair(text, P):
    row = {}
    for arm, long_old in (("A", True), ("B", False)):
        data = build(text, P, long_old)
        po = run([PORT_CLI, "enc", "e09"], data)
        oo = run([ORACLE, "enc", "e09"], data)
        if po.returncode != 0 or oo.returncode != 0:
            return None
        pt = take_at(takes_of(po.stdout), P)
        ot = take_at(takes_of(oo.stdout), P)
        row[arm] = (pt, ot)
    return row


def main():
    text = open(os.path.join(HERE, "..", "..", "port", "bench",
                             "corpus", "text-256k.bin"), "rb").read()
    L = []
    agree = tot = inv = 0
    newA_p = newA_o = newB_p = newB_o = 0
    for n in range(N):
        got = None
        for k in range(K):
            P = P0 + (n * K + k) * 37
            row = one_pair(text, P)
            if row is None:
                continue
            # control: port arm A must be exactly short-NEW take
            (ptA, otA), (ptB, otB) = row["A"], row["B"]
            if ptA == (8, D_NEW) and ptB == (20, D_NEW):
                got = (P, row)
                break
        if got is None:
            inv += 1
            L.append(f"pair{n}: INVALID(K exhausted)")
            continue
        P, row = got
        (ptA, otA), (ptB, otB) = row["A"], row["B"]
        tot += 1
        newA_p += ptA == (8, D_NEW)
        newA_o += otA == (8, D_NEW)
        newB_p += ptB == (20, D_NEW)
        newB_o += otB == (20, D_NEW)
        aA = "AGREE" if ptA == otA else "SPLIT"
        aB = "AGREE" if ptB == otB else "SPLIT"
        if ptA == otA and ptB == otB:
            agree += 1
        L.append(f"pair{n}@P={P}: A port={ptA} orac={otA} {aA} | "
                 f"B port={ptB} orac={otB} {aB}")
    L.append(f"SUMMARY: pairs={tot} invalid={inv} agree-both-arms={agree} "
             f"portA-new={newA_p}/{tot} oracA-new={newA_o}/{tot} "
             f"portB-new={newB_p}/{tot} oracB-new={newB_o}/{tot}")
    open(os.path.join(HERE, "lww.sum"), "w").write("\n".join(L) + "\n")
    print("\n".join(L), flush=True)


if __name__ == "__main__":
    sys.exit(main())
