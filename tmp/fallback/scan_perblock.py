#!/usr/bin/env python3
# per-block boundary: find COMP blocks where total > raw total (footer in [decoded-4, decoded-1])
# and RAW blocks just over threshold; also hunt single-COMP total in (inlen, inlen+6]
import subprocess, os, random
os.chdir('/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fallback')
def enc_raw(data):
    open('_p.bin','wb').write(data)
    r=subprocess.run(['./probe','e05','_p.bin'],capture_output=True,text=True)
    return r.stdout

def parse_blocks(out):
    blks=[]
    for line in out.splitlines():
        if 'walk: block#' in line and ('RAW' in line or 'COMP' in line):
            # parse numbers
            import re
            m=re.search(r'block#(\d+) (RAW|COMP) pos=(\d+) decoded_size=(\d+)(?: bitstream_off=(\d+) footer_off=(\d+))? totlen=(\d+)',line)
            if m:
                blks.append({k:v for k,v in zip(['idx','typ','pos','ds','bs','fo','tot'],m.groups())})
    # enclen/inlen
    import re
    m=re.search(r'inlen=(\d+) dstcap=(\d+) enclen=(\d+)',out)
    inlen, enclen = int(m.group(1)), int(m.group(3))
    return inlen,enclen,blks

random.seed(777)
found_over=[]
# sweep alph 165..185 tail region + various sizes to catch footer=decoded-k
for trial in range(60):
    size = random.choice([2000, 5000, 10000, 50000])
    alph = random.choice([165,168,170,172,175,178,180,182,185,190,200,224])
    data=bytes(random.randrange(alph) for _ in range(size))
    out=enc_raw(data)
    inlen,enclen,blks=parse_blocks(out)
    for b in blks:
        if b['typ']=='COMP':
            ds=int(b['ds']); fo=int(b['fo']); tot=int(b['tot'])
            raw_tot=ds+5
            over=tot-raw_tot
            # record if over >=0 (COMP larger than raw yet kept)
            if over>=0:
                found_over.append((size,alph,ds,fo,tot,raw_tot,over,enclen,inlen))
                print(f"OVER size={size} alph={alph} COMP ds={ds} fo={fo} tot={tot} raw_tot={raw_tot} over={over:+d} fo-ds={fo-ds:+d} total_in={inlen} total_out={enclen} diff={enclen-inlen:+d}")
print(f"=== total OVER cases: {len(found_over)} ===")
# hunt single-COMP with total in (inlen, inlen+6]
print("\n=== single-COMP total vs inlen ===")
for trial in range(40):
    # small sizes where single block likely
    size = random.choice([500,1000,2000,5000,8000,12000,16000])
    alph = random.choice([180,190,200,210,220,230,240,250,256])
    data=bytes(random.randrange(alph) for _ in range(size))
    out=enc_raw(data)
    inlen,enclen,blks=parse_blocks(out)
    if len(blks)==1 and blks[0]['typ']=='COMP':
        diff=enclen-inlen
        ds=int(blks[0]['ds']); fo=int(blks[0]['fo']); tot=int(blks[0]['tot'])
        print(f"singleCOMP size={size} alph={alph} ds={ds} fo={fo} tot={tot} enclen={enclen} diff={diff:+d} fo-ds={fo-ds:+d} over_raw={tot-(ds+5):+d}")
    elif len(blks)==1 and blks[0]['typ']=='RAW':
        diff=enclen-inlen
        # only print near-threshold (small sizes where COMP might have been attempted)
        if size<3000:
            print(f"singleRAW size={size} alph={alph} enclen={enclen} diff={diff:+d}")
