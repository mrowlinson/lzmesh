import sys; sys.path.insert(0,'.')
from parse import walk_stream
from m5_decode import decode_block
enc=open('v_out_alpha4.lzmesh','rb').read()
blocks,end=walk_stream(enc)
for i,blk in enumerate(blocks):
    if blk['kind']!='comp': continue
    r=decode_block(enc,blk); S=r['syms']
    toks=S['tok']; lens=S['len']
    print('blk',i,'ntok',len(toks),'lens',list(lens),'nlit',len(S['lit']),'dc',len(r['dists']))
    for t in toks[-3:]:
        nd=(t>>5)&1
        if nd: print('  tok 0x%02x run=%d NEW len5=%d'%(t,t>>6,t&31))
        else: print('  tok 0x%02x run=%d REP%d len3=%d'%(t,t>>6,(t>>3)&3,t&7))
