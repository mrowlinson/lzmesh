import sys, subprocess
sys.path.insert(0,'/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/batterycorpus')
import corpus_adapter as ca
man=ca.load_manifest('/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/batterycorpus/manifest.json')
recs={r['id']:r for r in man['inputs']}
for iid in ['s14-n000024-runs-v1','s01-n000043-zeros']:
    data=ca.regen(recs[iid])
    for sel in ['e00','e01','e05','e09']:
        o=subprocess.run(['../oracle_probe','enc',sel],input=data,capture_output=True).stdout
        p=subprocess.run(['./bin-port-r9-1709-128248','enc',sel],input=data,capture_output=True).stdout
        tag='IDENT' if o==p else 'DIFF'
        print(iid,sel,'n=%d'%len(data),'o=%d%s'%(len(o),o[:1].hex()),'p=%d%s'%(len(p),p[:1].hex()),tag)
