import json,subprocess,sys,os
tag,w,s,wh,sh=sys.argv[1:6]; J=json.load(open('/home/claude/work/real/out/track.json')); F=J['F']+J['M']+J['C']; only=sys.argv[6].split(',') if len(sys.argv)>6 else None; O=f'/home/claude/work/real/out/{tag}/'
g={}
for f in F:
    if only and f['n'] not in only or os.path.exists(O+f['n']+'.png') and os.path.exists(O+f['n']+'-z.exr'): continue
    g.setdefault((f['rooms'],f['land']),[]).append(f['n'])
for (r,l),n in g.items():
    st=1
    for i in range(0,len(n),st):
        p=subprocess.run(['/home/claude/work/bl/bin/python','walk.py',tag,w,s,wh,sh,','.join(n[i:i+st])],capture_output=True,text=True,errors='replace',cwd='/home/claude/work/real'); print('\n'.join(x for x in p.stdout.split('\n') if 'FINE' in x) or p.stderr[-600:]+p.stdout[-300:],p.returncode,flush=True)
print('ALL',flush=True)
