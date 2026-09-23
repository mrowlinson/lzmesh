#!/usr/bin/env python3
"""B5 analyze — own compute from results.jsonl. No other reads."""
import json, os, statistics
HERE=os.path.dirname(os.path.abspath(__file__))
rows=[]
with open(os.path.join(HERE,"results.jsonl")) as f:
    for line in f:
        rows.append(json.loads(line))
by={r["cid"]:r for r in rows}
def blk_str(r):
    out=[]
    for i,b in enumerate(r["blocks"]):
        if b["type"]=="RAW": out.append(f"b{i}:RAW ds={b['ds']} enclen={b['enc_len']}")
        else:
            fc=b.get("footer"); px=b.get("proxy","?")
            if fc: out.append(f"b{i}:COMP ds={b['ds']} bo={b['bo']} fo={b['fo']} enclen={b['enc_len']} tok={fc['tok']} len={fc['len']} lit={fc['lit']} dist={fc['dist']} fl={fc['flags']:04x} px={px}")
            else: out.append(f"b{i}:COMP ds={b['ds']} bo={b['bo']} fo={b['fo']} NOFOOT")
    return " | ".join(out)
def avg_match(b):
    if b["type"]!="COMP" or not b.get("footer"): return None
    fc=b["footer"]
    if fc["tok"]==0: return None
    return (b["ds"]-fc["lit"])/fc["tok"]
# full dump
with open(os.path.join(HERE,"analysis.txt"),"w") as out:
    out.write(f"n={len(rows)}\n")
    for r in sorted(rows,key=lambda x:x["cid"]):
        out.write(f"\n{r['cid']} {r['tag']} in={r['in_len']} enc={r['enc_len']} mok={r['mok']} sha={r['sha']}\n")
        out.write("  "+blk_str(r)+"\n")
        for i,b in enumerate(r["blocks"]):
            am=avg_match(b)
            if am is not None: out.write(f"    b{i} avg-match-proxy={(b['ds']-b['footer']['lit'])}/{b['footer']['tok']}={am:.2f} newdist-frac={b['footer']['dist']/b['footer']['tok']:.3f}\n" if b['footer']['tok'] else "")
    # W1 linear
    out.write("\n--- W1 trail linear ---\n")
    for cid in [f"B5-{i:03d}" for i in range(1,13)]:
        r=by[cid]; b=r["blocks"][0]; fc=b["footer"]
        out.write(f"{cid} trail={r['in_len']-20000} enc={r['enc_len']} lit={fc['lit']} px={b.get('proxy')}\n")
    # W2 T1 stability
    out.write("\n--- W2 T1 ---\n")
    for cid in ["B5-013","B5-014","B5-015","B5-016","B5-017","B5-018","B5-019","B5-020"]:
        r=by[cid]; out.write(f"{cid} T1={r['blocks'][0]['ds']} nb={len(r['blocks'])} enc={r['enc_len']}\n")
    # W3 max tok/len
    out.write("\n--- W3 caps ---\n")
    for cid in ["B5-021","B5-022","B5-023","B5-024","B5-025","B5-026","B5-027","B5-028"]:
        r=by[cid]
        mxt=max([b.get("footer",{}).get("tok",0) for b in r["blocks"] if b["type"]=="COMP"],default=0)
        mxl=max([b.get("footer",{}).get("len",0) for b in r["blocks"] if b["type"]=="COMP"],default=0)
        out.write(f"{cid} nb={len(r['blocks'])} maxtok={mxt} maxlen={mxl}\n")
        if cid in ("B5-027","B5-028"):
            out.write("  "+blk_str(r)+"\n")
    # W4 T1 + proxy
    out.write("\n--- W4 ---\n")
    for cid in [f"B5-{i:03d}" for i in range(29,39)]:
        r=by[cid]; b0=r["blocks"][0]
        out.write(f"{cid} T1={b0['ds']} nb={len(r['blocks'])} type={b0['type']} enc={r['enc_len']}\n")
    # W5
    out.write("\n--- W5 ---\n")
    for cid in [f"B5-{i:03d}" for i in range(39,47)]:
        r=by[cid]; out.write(f"{cid} nb={len(r['blocks'])} T1={r['blocks'][0]['ds']} enc={r['enc_len']}\n")
    # W6
    out.write("\n--- W6 ---\n")
    for cid in [f"B5-{i:03d}" for i in range(47,53)]:
        r=by[cid]; out.write(f"{cid} nb={len(r['blocks'])} types={[b['type'] for b in r['blocks']]} enc={r['enc_len']}\n")
    # W7
    out.write("\n--- W7 ---\n")
    for cid in [f"B5-{i:03d}" for i in range(53,61)]:
        r=by[cid]; out.write(f"{cid} T1={r['blocks'][0]['ds']} nb={len(r['blocks'])} enc={r['enc_len']}\n")
    # W8
    out.write("\n--- W8 ---\n")
    for cid in [f"B5-{i:03d}" for i in range(61,69)]:
        r=by[cid]; out.write(f"{cid} in={r['in_len']} enc={r['enc_len']} sha={r['sha']}\n")
    # W9
    out.write("\n--- W9 ---\n")
    for cid in [f"B5-{i:03d}" for i in range(69,75)]:
        r=by[cid]; out.write(f"{cid} T1={r['blocks'][0]['ds']} nb={len(r['blocks'])} enc={r['enc_len']} sha={r['sha']}\n")
    # W10
    out.write("\n--- W10 ---\n")
    for cid in [f"B5-{i:03d}" for i in range(75,85)]:
        r=by[cid]
        mxt=max([b.get("footer",{}).get("tok",0) for b in r["blocks"] if b["type"]=="COMP"],default=0)
        out.write(f"{cid} nb={len(r['blocks'])} T1={r['blocks'][0]['ds']} enc={r['enc_len']} maxtok={mxt} sha={r['sha']}\n")
        if cid in ("B5-075","B5-076","B5-077","B5-078"):
            out.write("  "+blk_str(r)+"\n")
    # proxy census budget-spent blocks
    out.write("\n--- proxy census (COMP blocks with nb>1, first blocks) ---\n")
    pxs=[]
    for r in rows:
        if len(r["blocks"])>1:
            b0=r["blocks"][0]
            if b0["type"]=="COMP" and b0.get("proxy") is not None:
                pxs.append(b0["proxy"]); out.write(f"{r['cid']} px0={b0['proxy']}\n")
    if pxs: out.write(f"px0 min={min(pxs)} max={max(pxs)} mean={statistics.mean(pxs):.1f}\n")
    # second blocks proxy?
    out.write("\n--- proxy second blocks ---\n")
    for r in rows:
        if len(r["blocks"])>1:
            b1=r["blocks"][1]
            if b1["type"]=="COMP" and b1.get("proxy") is not None:
                out.write(f"{r['cid']} px1={b1.get('proxy')} ds1={b1['ds']}\n")
    # E01 vs E05
    out.write("\n--- E01 vs E05 ---\n")
    for a,b in [("B5-075","B5-076"),("B5-077","B5-078")]:
        ra=by[a]; rb=by[b]
        out.write(f"{a} enc={ra['enc_len']} nb={len(ra['blocks'])} T1={ra['blocks'][0]['ds']} vs {b} enc={rb['enc_len']} nb={len(rb['blocks'])} T1={rb['blocks'][0]['ds']} delta={ra['enc_len']-rb['enc_len']}\n")
    # L9 vs L5
    out.write("\n--- L9 vs L5 ---\n")
    for a,b in [("B5-031","B5-036"),("B5-037","B5-038"),("B5-027","B5-028"),("B5-083","B5-084"),("B5-055","B5-058")]:
        ra=by[a]; rb=by[b]
        out.write(f"{a} enc={ra['enc_len']} sha={ra['sha']} vs {b} enc={rb['enc_len']} sha={rb['sha']} delta={rb['enc_len']-ra['enc_len']} same={ra['sha']==rb['sha']}\n")
    # trap39
    out.write("\n--- trap39 ---\n")
    for cid in ["B5-079","B5-080","B5-081","B5-082"]:
        r=by[cid]; b0=r["blocks"][0]; fc=b0["footer"]
        out.write(f"{cid} enc={r['enc_len']} lit={fc['lit']} sha={r['sha']}\n")
print("wrote analysis.txt")
