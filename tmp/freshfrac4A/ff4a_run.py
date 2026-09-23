#!/usr/bin/env python3
"""ff4a_run.py — 12-cell dist-sym width ladder. Minimal, checkpoint every 3."""
import os, subprocess, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ff4a_parse as P

BASE = os.path.dirname(os.path.abspath(__file__))
ENC = os.path.join(BASE, "ff4a_enc")
DS = [2048,4095,4096,8192,32768,65535,65536,131072,524288,1048575,1048576,2097152]
L = 8
TAIL = 200

def expected(d):
    v = d+7
    sb = v.bit_length()-1-3
    low3 = v & 7
    suf = ((v>>3) & ((1<<sb)-1)) if sb>0 else 0
    dsym = ((sb&0x1F)<<3)|(low3&7)
    return dsym, sb, low3, suf

def gen(d):
    p = bytes(0xA0+i for i in range(L))
    fill = bytes([0xCC])*(d-L)
    tail = bytes([0xDD])*TAIL
    return p + fill + p + tail

def run_one(d):
    inp = os.path.join(BASE, f"in_d{d}.bin")
    outp = os.path.join(BASE, f"enc_d{d}.bin")
    data = gen(d)
    open(inp,"wb").write(data)
    r = subprocess.run([ENC, inp, outp, "E05"], capture_output=True, text=True, timeout=120)
    hline = (r.stdout.strip() + " " + r.stderr.strip()).strip()
    if r.returncode != 0 or not os.path.exists(outp):
        return {"d":d,"hline":hline,"err":f"harness rc={r.returncode}"}
    enc = open(outp,"rb").read()
    blocks, ok, err = P.walk(enc)
    if not ok:
        return {"d":d,"hline":hline,"err":f"walk fail {err}"}
    parsed = []
    for b in blocks:
        if b["tag"]==0: parsed.append(None)
        else:
            try: parsed.append(P.parse_block(enc,b))
            except Exception as e:
                return {"d":d,"hline":hline,"err":f"parse b{b} {e!r}","nblk":len(blocks)}
    huff_blocks = [i for i,p in enumerate(parsed) if p is not None and p["huff"]]
    if huff_blocks:
        return {"d":d,"hline":hline,"err":f"HUFFMAN in blocks {huff_blocks}","nblk":len(blocks)}
    try:
        out, recs, ok2, err2 = P.replay_stream(enc, blocks, parsed)
    except Exception as e:
        return {"d":d,"hline":hline,"err":f"replay exc {e!r}","nblk":len(blocks)}
    if not ok2:
        return {"d":d,"hline":hline,"err":f"replay fail {err2}","nblk":len(blocks)}
    byte_ok = (out == data)
    # find target hits
    hits = [t for t in recs if t["new"]==1 and t["d"]==d]
    # also any new with large d near target (for debug)
    exp_dsym, exp_sb, exp_low3, exp_suf = expected(d)
    return {"d":d,"hline":hline,"nblk":len(blocks),"nrec":len(recs),
            "byte_ok":byte_ok,"hits":hits,"recs":recs,"parsed":parsed,
            "exp":(exp_dsym,exp_sb,exp_low3,exp_suf)}

def fmt_hit(h):
    ds = h["dsym"]; sb=h["sb"]; suf=h["suf"]
    low3 = ds&7 if ds is not None else -1
    return (f"b{h['bi']}t{h['ti']} tok=0x{h['tok']:02x} lit={h['lit_run']} "
            f"mlen={h['mlen']} d={h['d']} dsym=0x{ds:02x} sb={sb} low3={low3} suf={suf}")

def main():
    logp = os.path.join(BASE, "ff4a_raw.log")
    ckp = os.path.join(BASE, "CHECKPOINT.md")
    logf = open(logp,"w")
    results = []
    for idx, d in enumerate(DS,1):
        try:
            res = run_one(d)
        except Exception as e:
            res = {"d":d,"err":f"driver exc {e!r}"}
        results.append(res)
        exp = expected(d)
        logf.write(f"=== cell {idx}/12 d={d} ===\n")
        logf.write(f"exp dsym=0x{exp[0]:02x} sb={exp[1]} low3={exp[2]} suf={exp[3]}\n")
        if "hline" in res: logf.write("harness: "+res["hline"]+"\n")
        if "err" in res:
            logf.write("ERR: "+res["err"]+"\n")
        else:
            logf.write(f"nblk={res['nblk']} ntok={res['nrec']} byte_ok={res['byte_ok']}\n")
            if res["hits"]:
                for h in res["hits"]:
                    logf.write("HIT "+fmt_hit(h)+"\n")
            else:
                logf.write("NO-HIT target; new-d sample: ")
                news=[t for t in res["recs"] if t["new"]==1][:10]
                logf.write("; ".join(f"d={t['d']}/m{t['mlen']}/b{t['bi']}t{t['ti']}" for t in news)+"\n")
                # dump all toks for small streams
                if res["nblk"]<=2 and res["nrec"]<=20:
                    for t in res["recs"]:
                        logf.write(" tok "+fmt_hit(t)+("\n" if t["new"] else f" rep={t['rep']}\n"))
        logf.flush()
        if idx % 3 == 0 or idx == len(DS):
            # checkpoint flush
            with open(ckp,"a") as cf:
                cf.write(f"\n## checkpoint after {idx}/12\n")
                for r in results[-3:]:
                    if "err" in r: cf.write(f"- d={r['d']}: ERR {r['err']}\n")
                    else:
                        hs = ",".join(f"0x{h['dsym']:02x}/sb{h['sb']}/s{h['suf']}/m{h['mlen']}" for h in r["hits"]) or "NO-HIT"
                        cf.write(f"- d={r['d']}: nblk={r['nblk']} byte_ok={r['byte_ok']} {hs}\n")
    logf.close()
    # summary to stdout
    for r in results:
        if "err" in r: print(f"d={r['d']}: ERR {r['err']}")
        else:
            hs = "; ".join(fmt_hit(h) for h in r["hits"]) or "NO-HIT"
            print(f"d={r['d']}: nblk={r['nblk']} byte_ok={r['byte_ok']} {hs}")
    print(f"log: {logp}")

if __name__ == "__main__":
    main()
