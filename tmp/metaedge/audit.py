#!/usr/bin/env python3
"""Fail-stream lists, clamp audit, used-offset replay."""
import os, glob, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from parse import parse_stream, parse_comp
from replay import decode_block, replay_block, replay_stream

BASE = os.path.dirname(os.path.abspath(__file__))

def fail_lists():
    enc_files = sorted(glob.glob(os.path.join(BASE, "enc", "*.lzmesh")))
    inp_dir = os.path.join(BASE, "inputs")
    for ps_ in [0, 1]:
        fails = []
        for ef in enc_files:
            name = os.path.basename(ef).replace(".lzmesh", ".bin")
            expect = open(os.path.join(inp_dir, name), "rb").read()
            r = replay_stream(ef, ps_, 0, 0)
            if "fail" in r or r["out"] != expect:
                fails.append(name)
        print(f"packed={ps_}: fails({len(fails)})={fails}")

def clamp_audit():
    """Replay with clamp instrumentation: which tokens clamped, by how much."""
    import replay as R
    enc_files = sorted(glob.glob(os.path.join(BASE, "enc", "*.lzmesh")))
    inp_dir = os.path.join(BASE, "inputs")
    for ef in enc_files:
        name = os.path.basename(ef)
        ps = parse_stream(ef); b = ps["bytes"]
        out = bytearray(); recent = [1,1,1,1]
        for bl in ps["blocks"]:
            if bl["type"] == "END": break
            if bl["type"] == "RAW":
                out.extend(b[bl["off"]+5:bl["off"]+5+bl["decoded"]]); continue
            c = parse_comp(bl, b)
            dec = decode_block(c, b, 0, 0, 0)
            s = dec["syms"]
            # manual replay with clamp tracking
            lits, toks, lens = s["lit"], s["tok"], s["len"]
            dists = dec["distances"]
            litpos=lenpos=dispos=0
            bstart=len(out); bend=bstart+c["decoded"]
            if len(out)==0:
                out.append(lits[0]); litpos=1
            def dl(short, esc):
                nonlocal lenpos
                if short!=esc: return short
                e=lens[lenpos]; lenpos+=1
                if e==255:
                    e=lens[lenpos]|(lens[lenpos+1]<<8)|(lens[lenpos+2]<<16)|(lens[lenpos+3]<<24)
                    lenpos+=4
                return esc+e
            clamped=[]
            for ti,tok in enumerate(toks):
                ls=(tok>>6)&3; nd=(tok>>5)&1
                if nd: lsh=tok&0x1F; lim=31
                else: rep=(tok>>3)&3; lsh=tok&7; lim=7
                lr=dl(ls,3); mc=dl(lsh,lim); ml=mc+2
                room=bend-len(out)
                send_lit=min(lr,max(0,room))
                out.extend(lits[litpos:litpos+lr][:send_lit]); litpos+=lr
                if send_lit!=lr: clamped.append((ti,f"lit {lr}->{send_lit}"))
                if nd: d=dists[dispos]; dispos+=1; sel=4
                else: d=recent[rep]; sel=rep
                for j in range(min(sel,3),0,-1): recent[j]=recent[j-1]
                recent[0]=d
                room=bend-len(out)
                send_m=min(ml,max(0,room))
                for k in range(send_m): out.append(out[len(out)-d])
                if send_m!=ml: clamped.append((ti,f"match {ml}->{send_m} d={d} last={ti==len(toks)-1}"))
            if clamped:
                print(f"{name} blk@{bl['off']} toks={len(toks)} CLAMPED={clamped}")

if __name__ == "__main__":
    print("== fail lists =="); fail_lists()
    print("== clamp audit =="); clamp_audit()
