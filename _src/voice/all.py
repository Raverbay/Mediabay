import sys
exec(open('say.py').read())
O='/home/claude/work/tts/voice/'; os.makedirs(O,exist_ok=True); l=sys.argv[1]; k=0 if l=='it' else 1; J=[(r,(a,b)[k]) for r,a,b in L]+[(r,x[k]) for r in ROOMS for x in X+G]; print(len(J),flush=True)
D2={}; f=O+l+'.json'; D2=json.load(open(f)) if os.path.exists(f) else {}
t0=time.time()
for n,(r,t) in enumerate(J):
    h=key(t,r); p=O+h+'.m4a'
    if h in D2 and os.path.exists(p): continue
    a=synth(t,r,l); write(a,p); D2[h]=[r,t,round(len(a)/24000,2)]; json.dump(D2,open(f,'w'),ensure_ascii=False)
    if n%20==0: print(n,round(time.time()-t0),flush=True)
print('DONE',len(D2),flush=True)
