"""Pack the room meshes for the network: values are stored as differences, split in byte planes, then gzipped. hall.js undoes it."""
import json,gzip,os,sys,numpy as np
d=sys.argv[1]; out=sys.argv[2]; ix=json.load(open(d+'/index.json')); a0=a1=0
def planes(x,n,bits):   # x: (count, comps) ints -> zigzag deltas, one byte plane at a time
    mod=1<<bits; dl=np.diff(x.astype(np.int64),axis=0,prepend=np.zeros((1,n),np.int64))%mod; dl=np.where(dl>=mod//2,dl-mod,dl); z=np.where(dl<0,-2*dl-1,2*dl).astype(np.uint32)
    return b''.join(((z[:,c]>>s)&255).astype(np.uint8).tobytes() for c in range(n) for s in range(0,bits,8))
for n,m in ix.items():
    b=open(f'{d}/{n}.bin','rb').read(); V=m['v']; o=V*8; s=planes(np.frombuffer(b,'<u2',V*4).reshape(-1,4)[:,:3],3,16)
    s+=planes(np.frombuffer(b,'<u2',V*2,o).reshape(-1,2),2,16) if m['uv'] else planes(np.frombuffer(b,'u1',V*4,o).reshape(-1,4)[:,:3],3,8); o+=V*4
    s+=planes(np.frombuffer(b,'<u4' if m['wide'] else '<u2',m['i'],o).reshape(-1,1),1,32 if m['wide'] else 16)
    z=gzip.compress(s,9,mtime=0); open(f'{out}/{n}.bin','wb').write(z); a0+=len(b); a1+=len(z)
print(a0//1024,'->',a1//1024,'KB')
