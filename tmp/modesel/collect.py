#!/usr/bin/env python3
"""collect modesel observations: run encdump over inputs, parse footer/modes.
Output CSV to stdout: file,selector,block,sub,count,mode,distinct,bitlen,byteregion
"""
import subprocess, re, sys, pathlib, glob

def parse_one(encdump, selector, f):
    p=subprocess.run([encdump, selector, f], capture_output=True, text=True)
    out=p.stdout
    # find blocks
    blocks=[]
    cur=None
    for line in out.splitlines():
        m=re.match(r'BLOCK (\d+) (RAW|COMP)', line)
        if m:
            if cur: blocks.append(cur)
            cur={'block':int(m.group(1)), 'type':m.group(2), 'subs':[]}
            continue
        m=re.match(r'\s*FOOTER flags=0x([0-9a-fA-F]+) lit_mode=(\d+).+tok_mode=(\d+).+len_mode=(\d+).+dis_mode=(\d+)', line)
        if m and cur is not None:
            cur['flags']=m.group(1)
            cur['modes']=[int(m.group(2)),int(m.group(3)),int(m.group(4)),int(m.group(5))]
            continue
        m=re.match(r'\s*COUNTS tok=(\d+) len=(\d+) lit=(\d+) dis=(\d+)', line)
        if m and cur is not None:
            cur['counts']={'tok':int(m.group(1)),'len':int(m.group(2)),'lit':int(m.group(3)),'dis':int(m.group(4))}
            continue
        m=re.match(r'\s*BYTEREGION len=(\d+) BITREGION len=(\d+)', line)
        if m and cur is not None:
            cur['byte_len']=int(m.group(1)); cur['bit_len']=int(m.group(2))
            continue
        m=re.match(r'\s*SUB (lit|tok|len|dis) (RAW|REPEAT|HUFFMAN|RESV\d) count=(\d+)', line)
        # distinct only for RAW
        if m and cur is not None:
            sub=m.group(1); mode=m.group(2); count=int(m.group(3))
            # try distinct
            dm=re.search(r'distinct=(\d+)', line)
            distinct=int(dm.group(1)) if dm else ('1' if mode=='REPEAT' else '')
            # repeat byte?
            bm=re.search(r'byte=([0-9a-fA-F]+)', line)
            cur['subs'].append((sub,mode,count,distinct))
            continue
    if cur: blocks.append(cur)
    return blocks

if __name__=='__main__':
    encdump='./encdump'
    files=sorted(glob.glob('in.*'))
    print('file,sel,block,type,sub,mode,count,distinct,bitlen,bytelen,flags')
    for f in files:
        for sel in ['e00','e05']:
            try:
                blocks=parse_one(encdump, sel, f)
            except Exception as e:
                print(f"# err {f} {sel} {e}", file=sys.stderr)
                continue
            for b in blocks:
                if b['type']=='RAW':
                    print(f"{f},{sel},{b['block']},RAW,-,-,-,-,-,-,-")
                else:
                    for (sub,mode,count,distinct) in b['subs']:
                        print(f"{f},{sel},{b['block']},COMP,{sub},{mode},{count},{distinct},{b.get('bit_len','')},{b.get('byte_len','')},{b.get('flags','')}")
