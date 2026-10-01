#!/usr/bin/env python3
"""Roundtrip: dec(base)==dec(knob)==input on DIV cells (real re-encodes)."""
import subprocess, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from sweeplz import cell_input
BASE = os.path.join(HERE, "lz_base_cli"); LZ = os.path.join(HERE, "lz_cli")
def run(cmd, data, env=None):
    e = dict(os.environ); e.update(env or {})
    p = subprocess.run(cmd, input=data, stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=e)
    assert p.returncode == 0, (cmd, p.returncode, p.stderr[:200])
    return p.stdout
cells = ["s20-n54-alphabet-e09","s21-n52-alphabet-e09","s32-n59-alphabet-e09","s73-n55-alphabet-e09"]
ok = 0
for c in cells:
    data, sel = cell_input(c)
    ob = run([BASE,"enc",sel], data)
    okb = run([LZ,"enc",sel], data, {"LZMESH_P28Z_LZ":"1"})
    db = run([BASE,"dec",sel], ob); dk = run([BASE,"dec",sel], okb)
    good = (db==data and dk==data)
    ok += good
    print(c, "bytes", len(ob), len(okb), "roundtrip" if good else "FAIL")
print("ROUNDTRIP %d/%d"%(ok,len(cells)))
