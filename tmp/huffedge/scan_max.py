import os,glob
from mut import parse_file,walk_headers
d="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/huffedge"
for f in sorted(glob.glob(os.path.join(d,"*.lzmesh"))):
    if "mut_" in f or "tmp_" in f: continue
    try:
        b,blks=parse_file(f)
    except: continue
    for bi,blk in enumerate(blks):
        if blk["tag"]!=1: continue
        try: recs,_=walk_headers(b,blk)
        except Exception as e:
            print(f"{os.path.basename(f)} blk{bi} walk fail {e}"); continue
        for r in recs:
            print(f"{os.path.basename(f)} blk{bi} {r['sub']} meta_max={r.get('meta_max')} main_max={r.get('main_max')} main_nz={r.get('main_nz')} msg={r.get('main_msg')} fail={r.get('fail')}")
