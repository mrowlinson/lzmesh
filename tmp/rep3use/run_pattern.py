#!/usr/bin/env python3
"""run_pattern.py — (b) pattern sweep: periodic period=P lengths 1K..64K"""
import os, subprocess
HERE=os.path.dirname(os.path.abspath(__file__))
import gen3, parse3

def periodic(P,N):
    pat=bytes(range(P)) if P<=256 else bytes((i%251 for i in range(P)))
    # ensure unique within period: 0..P-1 distinct for P<=256. Good.
    # For P=64, 0..63 distinct.
    out=bytearray()
    for i in range(N):
        out.append(pat[i%P])
    return bytes(out)

def scan_tokens(blocks):
    """Return list of (tok_byte, kind) for all COMP blocks with RAW toks, else flag HUFFMAN."""
    res=[]
    for b in blocks:
        if b["type"]!="COMP": continue
        if b["toks"] is None:
            res.append(("HUFFMAN",None))
        else:
            for t in b["toks"]:
                lit,nd,rep,_,_=parse3.decode_token(t)
                kind="NEW" if nd==1 else f"REP{rep}"
                res.append((f"{t:02x}",kind))
    return res

if __name__=="__main__":
    log=open(os.path.join(HERE,"raw_pattern.log"),"w")
    for P in [8,20,28,64]:
        for N in [1024,4096,16384,65536]:
            data=periodic(P,N)
            tag=f"P{P}N{N}"
            res=gen3.enc_parse(data,tag=tag)
            if not res["ok"]:
                line=f"[{tag}] FAIL {res['err']}"
                print(line); log.write(line+"\n"); continue
            b0=res["blocks"][0] if res["blocks"] else None
            nblocks=len([b for b in res["blocks"] if b["type"]=="COMP"])
            if b0 and b0["type"]=="COMP" and b0["toks"] is None:
                # HUFFMAN
                line=f"[{tag}] nblocks={nblocks} HUFFMAN modes={b0['modes']} tc={b0['tc']} lc={b0['lc']} litc={b0['litc']} dc={b0['dc']} enc={res['enc_len']} in={N} verdict=HUFFMAN-NEED-DECODE"
                print(line); log.write(line+"\n"); continue
            toks_kinds=scan_tokens(res["blocks"])
            # check any rep3?
            any_rep3=any(k=="REP3" for _,k in toks_kinds)
            # dists for first block?
            dists=b0["dists"] if b0 and b0["type"]=="COMP" else None
            tokstr=' '.join(f"{t}:{k}" for t,k in toks_kinds[:20])
            if len(toks_kinds)>20: tokstr+=f" ...({len(toks_kinds)} total)"
            verdict="REP3-LIVE" if any_rep3 else "NO-REP3"
            line=f"[{tag}] nblocks={nblocks} toks=[{tokstr}] dists={dists} enc={res['enc_len']} verdict={verdict}"
            print(line); log.write(line+"\n")
    log.close()
