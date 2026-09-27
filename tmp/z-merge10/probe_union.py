"""Union knob-matrix probe: adjudicate lane-SAME vs interaction EVOs."""
import hashlib
import os
import subprocess
import sys

sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/wt-z-merge10/port/tests/battery")
import battery  # noqa: E402

PORT = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/wt-z-merge10/port/port_cli"
ORACLE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/oracle_probe"


def sha(b):
    return hashlib.sha256(b).hexdigest()[:16]


def find_input(want, seeds):
    for s in seeds:
        for iid, data in battery.corpus_for_seed(s, "full"):
            if iid == want:
                return data
    raise SystemExit("input not found: " + want)


def enc(cli, sel_hex, data, env_extra=None):
    env = dict(os.environ)
    # scrub lane knobs, then apply variant
    for k in ("LZMESH_VEB_TC", "LZMESH_U3_IMM", "LZMESH_ZDUEL_J4LIT1", "LZMESH_ZE01_L1CUT"):
        env.pop(k, None)
    if env_extra:
        env.update(env_extra)
    p = subprocess.run([cli, "enc", sel_hex], input=data,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env)
    assert p.returncode == 0, (cli, sel_hex, p.returncode, p.stderr[:200])
    return p.stdout


def show(tag, cli, sel, data, env_extra=None):
    out = enc(cli, sel, data, env_extra)
    print(f"{tag}: len={len(out)} sha={sha(out)}")
    return out


# --- s13 e09 (full tier, seeds 0..16) ---
d13 = find_input("s13-n65535-alphabet", range(0, 17))
o13 = show("s13e09 ORACLE            ", ORACLE, "e09", d13)
show("s13e09 union-default      ", PORT, "e09", d13)
show("s13e09 TC4+duelOFF (e09f-base)", PORT, "e09", d13,
     {"LZMESH_VEB_TC": "4", "LZMESH_U3_IMM": "3", "LZMESH_ZDUEL_J4LIT1": "0"})
show("s13e09 TC0+duelOFF (s13take) ", PORT, "e09", d13,
     {"LZMESH_U3_IMM": "3", "LZMESH_ZDUEL_J4LIT1": "0"})
show("s13e09 TC4+duelON (duel)    ", PORT, "e09", d13,
     {"LZMESH_VEB_TC": "4"})
show("s13e09 TC0+J4only (IMM stock)", PORT, "e09", d13,
     {"LZMESH_U3_IMM": "3"})
show("s13e09 TC0+IMMonly (J4 stock)", PORT, "e09", d13,
     {"LZMESH_ZDUEL_J4LIT1": "0"})

print()
# --- s18 e01 (holdout seeds 17..20) ---
d18 = find_input("s18-n65536-alphabet", range(17, 21))
o18 = show("s18e01 ORACLE            ", ORACLE, "e01", d18)
show("s18e01 union-default      ", PORT, "e01", d18)
show("s18e01 TC4+duelOFF+L1ON (e01pair)", PORT, "e01", d18,
     {"LZMESH_VEB_TC": "4", "LZMESH_U3_IMM": "3", "LZMESH_ZDUEL_J4LIT1": "0"})
show("s18e01 TC4+duelOFF+L1OFF (base)", PORT, "e01", d18,
     {"LZMESH_VEB_TC": "4", "LZMESH_U3_IMM": "3", "LZMESH_ZDUEL_J4LIT1": "0",
      "LZMESH_ZE01_L1CUT": "0"})
show("s18e01 TC0+duelOFF+L1ON   ", PORT, "e01", d18,
     {"LZMESH_U3_IMM": "3", "LZMESH_ZDUEL_J4LIT1": "0"})
