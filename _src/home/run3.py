import json,subprocess,sys,os
tag=sys.argv[1]; which=sys.argv[2]; n_=int(sys.argv[3]); J=json.load(open('/home/claude/work/real/out/track.json')); O=f'/home/claude/work/real/out/{tag}/'
F=[f for f in J['F'] if f['set']==which] if which in('tall','wide') else J['M'] if which=='meet' else J['C']
g={}
for f in F:
    if (os.path.exists(O+f['n']+'.png') or 'img' in f) and os.path.exists(O+f['n']+'-z.exr'): continue
    g.setdefault((f['rooms'],f['land'],f['hi']),[]).append(f['n'])
for (r,l,h),n in sorted(g.items(),key=lambda q:-q[0][2]):
    for i in range(0,len(n),n_):
        b=n[i:i+n_]; p=subprocess.run(['/home/claude/work/bl/bin/python','walk3.py',tag,','.join(b)],capture_output=True,text=True,errors='replace',cwd='/home/claude/work/real'); print('\n'.join(x for x in p.stdout.split('\n') if 'FINE' in x) or (b,p.stderr[-300:]),p.returncode,flush=True)
print('ALL',which,flush=True)
