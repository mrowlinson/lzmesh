#!/usr/bin/env python3
"""ENC-BATT-R2: classify ENC_DIFF cells by footer/body divergence locus."""
import json, glob, os, re, sys, subprocess, collections

PR = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo"
sys.path.insert(0, os.path.join(PR, "tests/battery"))
from battery import corpus_for_seed  # noqa: E402
R2 = os.path.join(PR, "results/encbatt-r2")

def enc(cli, sel, data):
    p = subprocess.run([os.path.join(PR, cli), "enc", format(sel, "x")],
                       input=data, stdout=subprocess.PIPE,
                       stderr=subprocess.PIPE, timeout=120)
    return p.returncode, p.stdout

def parse_blocks(blob):
    """Walk container -> list of (tag,ds,bo,fo,modes,counts,body,footraw)."""
    out, i = [], 0
    while i < len(blob):
        tag = blob[i]
        if tag == 0xFF:
            out.append(("END",)); i += 1; break
        if tag == 0x00:
            ds = int.from_bytes(blob[i+1:i+5], "little"); i += 5 + ds
            out.append(("RAW", ds)); continue
        if tag != 0x01:
            return None
        ds = int.from_bytes(blob[i+1:i+5], "little")
        bo = int.from_bytes(blob[i+5:i+7], "little")
        fo = int.from_bytes(blob[i+7:i+9], "little")
        f = blob[i+fo:i+fo+10]
        modes = int.from_bytes(f[0:2], "little")
        counts = tuple(int.from_bytes(f[2+k:4+k], "little") for k in (0, 2, 4, 6))
        body = blob[i+9:i+fo]
        out.append(("COMP", ds, bo, fo, modes, counts, body, bytes(f)))
        i += fo + 10
    return out, blob[i:]

def modesplit(m):
    return ((m) & 7, (m >> 3) & 7, (m >> 6) & 7, (m >> 9) & 7)  # lit,tok,len,dist

def first_diff(a, b):
    for i, (x, y) in enumerate(zip(a, b)):
        if x != y:
            return i
    return min(len(a), len(b)) if len(a) != len(b) else -1

def main():
    lim = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    diffs = []
    for f in sorted(glob.glob(os.path.join(R2, "shard*", "findings.jsonl"))):
        for line in open(f):
            d = json.loads(line)
            if d.get("bucket") == "ENC_DIFF":
                diffs.append(d)
    print(f"TOTAL_ENC_DIFF={len(diffs)} sample={min(lim,len(diffs))}")
    # cache inputs per seed
    cache = {}
    def get_input(seed, iid):
        if seed not in cache:
            cache[seed] = {i: b for i, b in corpus_for_seed(seed, "full")}
        return cache[seed][iid]
    classes = collections.Counter()
    ex = {}
    for d in diffs[:lim]:
        m = re.match(r"s(\d+)-n(\d+)-(\w+)", d["input"])
        seed, iid, sel = int(m.group(1)), d["input"], int(d["selector"], 16)
        data = get_input(seed, iid)
        _, o = enc("oracle_probe", sel, data)
        _, p = enc("port_cli", sel, data)
        if o == p:
            classes["NONREPRO"] += 1
            continue
        po = parse_blocks(o); pp = parse_blocks(p)
        if po is None or pp is None:
            classes["UNPARSEABLE"] += 1
            continue
        bo_, trailo = po; bp_, trailp = pp
        tags_o = [b[0] for b in bo_]; tags_p = [b[0] for b in bp_]
        if tags_o != tags_p or trailo != trailp:
            classes["STRUCT(tags/trailer)"] += 1
            ex.setdefault("STRUCT(tags/trailer)", (d, o.hex(), p.hex()))
            continue
        # compare per-block
        locs = []
        for x, y in zip(bo_, bp_):
            if x[0] == "END":
                continue
            if x[0] == "RAW":
                if x != y:
                    locs.append("RAWds")
                continue
            _, ds1, bo1, fo1, mo, co, bodyo, fro = x
            _, ds2, bo2, fo2, mp_, cp, bodyp, frp = y
            if (ds1, bo1, fo1) != (ds2, bo2, fo2):
                locs.append(f"HDR(ds/bo/fo {ds1},{bo1},{fo1} vs {ds2},{bo2},{fo2})")
            if mo != mp_:
                locs.append(f"MODES {modesplit(mo)}vs{modesplit(mp_)}")
            if co != cp:
                locs.append(f"COUNTS {co}vs{cp}")
            if bodyo != bodyp:
                locs.append(f"BODY(fd={first_diff(bodyo,bodyp)} blen={len(bodyo)},{len(bodyp)})")
            if fro != frp and mo == mp_ and co == cp:
                locs.append("FOOTRAW?")
        key = " + ".join(locs) if locs else "IDENTICAL-PARSE-BUT-DIFFER?!"
        # normalize BODY offsets into class
        nkey = re.sub(r"fd=\d+ blen=[\d,]+", "BODY", key)
        nkey = re.sub(r"HDR\(.*?\)", "HDR", nkey)
        classes[nkey] += 1
        ex.setdefault(nkey, (d, o.hex(), p.hex(), key))
    for k, n in classes.most_common(25):
        print(f"{n:5d}  {k}")
        d, oh, ph, *rest = ex[k]
        print(f"       eg {d['input']} sel={d['selector']} size={d['size']} olen={d['o_len']} plen={d['p_len']}" + (f" {rest[0]}" if rest else ""))
        print(f"       o={oh[:160]}{'...' if len(oh)>160 else ''}")
        print(f"       p={ph[:160]}{'...' if len(ph)>160 else ''}")

if __name__ == "__main__":
    main()
