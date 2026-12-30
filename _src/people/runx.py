exec(open('/home/claude/work/people/export.py').read())
CAST={'hall':'Business_Female_01','0':'Business_Male_06','1':'Male_Adult_08','2':'Female_Adult_14','3':'Male_Adult_14','4':'Female_Adult_05','5':'Wood_Male_01','6':'Business_Male_03'}
ix={'people':{}}
for k,n in CAST.items(): ix['people'][k]=character(n,'p'+k); ix['people'][k]['g']='f' if 'Female' in n else 'm'
names=ix['people']['hall']['bones']; assert all(sorted(p['bones'])==sorted(names) for p in ix['people'].values()),[len(p['bones']) for p in ix['people'].values()]
ix['clips']={}
for g in 'fm':
    s=b''; L={}
    for c,f in (('idle','idle_breathe_01'),('talk','gestic_talk_neutral_01'),('talk2','gestic_talk_relaxed_01'),('wave','wave_01'),('show','gestic_presentation_left_01')):
        q,p=clip(f'{g}_{f}',names,15,0,14 if c in('idle','talk','talk2') else 7); L[c]=len(q); s+=planes(np.round(q.reshape(len(q),-1)*32767).astype(int)%65536,q.shape[1]*4,16)+planes(np.round(p*8000).astype(int)%65536,3,16)
    open(OUT+'clips-'+g+'.bin','wb').write(gzip.compress(s,9,mtime=0)); ix['clips'][g]=L
ix['names']=names; ix['fps']=15; json.dump(ix,open(OUT+'people.json','w'),separators=(',',':'))
