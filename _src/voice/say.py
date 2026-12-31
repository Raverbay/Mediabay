"""Consultants' voices. Kokoro v1.0 (Apache-2.0), phonemes from espeak-ng with our own corrections."""
import re,sys,json,os,time,hashlib,subprocess,numpy as np,onnxruntime as ort
exec(open('lines.py').read()); exec(open('ipa.py').read())
D='kokoro-multi-lang-v1_0/'; so=ort.SessionOptions(); so.intra_op_num_threads=2; S=ort.InferenceSession(D+'model.onnx',so,providers=['CPUExecutionProvider'])
m=S.get_modelmeta().custom_metadata_map; ID={k.split('->')[0]:int(k.split('->')[1]) for k in m['speaker2id'].split(',')}; V=np.fromfile(D+'voices.bin',np.float32).reshape(54,510,256); TK={}
for l in open(D+'tokens.txt',encoding='utf8'): l=l.rstrip('\n'); i=l.rfind(' '); TK[l[:i] if l[:i] else ' ']=int(l[i+1:])
mix=lambda **k:sum(V[ID[a]]*b for a,b in k.items())
VO={'it':{'hall':(mix(if_sara=1.0),1.0),'negozio':(mix(if_sara=.62,ff_siwis=.38),1.0),'studio':(mix(if_sara=.62,ef_dora=.38),1.06),'ristorante':(mix(im_nicola=1.0),1.0),'bar':(mix(im_nicola=.62,em_alex=.38),1.06),'bottega':(mix(im_nicola=.60,am_onyx=.40),.95),'laboratorio':(mix(im_nicola=.62,pm_alex=.38),1.0),'casa':(mix(im_nicola=.62,bm_george=.38),.98)},
 'en':{'hall':(mix(bf_emma=1.0),1.0),'negozio':(mix(bf_isabella=1.0),1.0),'studio':(mix(af_bella=.6,bf_emma=.4),1.03),'ristorante':(mix(bm_george=1.0),1.0),'bar':(mix(am_michael=1.0),1.03),'bottega':(mix(bm_lewis=1.0),1.0),'laboratorio':(mix(am_fenrir=.6,bm_george=.4),1.0),'casa':(mix(bm_fable=.6,bm_george=.4),1.0)}}
SP={'it':[(r'\bMediaBay\b','mˈidja bˈɛi'),(r'\be-commerce\b','ikˈɔmmers'),(r'\bE-commerce\b','ikˈɔmmers'),(r'\bWhatsApp\b','wˈɔtsap'),(r'\bGoogle\b','ɡˈuɡol'),(r'\bhall\b','ˈɔl'),(r'\bAI\b','ˌɛi ˈai'),(r'\b3D\b','trˈe dˈi'),(r'\bonline\b','onlˈain'),(r'\bapp\b','ˈapp'),(r'\bsoftware\b','sˈɔftwer'),(r'\bsi valuta\b','si valˈuta'),(r'\bricopia\b','rikˈɔpja'),(r'\bfile\b','fˈail'),(r'\bemail\b','imˈeil'),(r'\bsocial\b','sˈɔʃal'),(r'\blogo\b','lˈɔɡo')],'en':[(r'\bMediaBay\b','mˈiːdiə bˈA'),(r'\bWhatsApp\b','wˈɒtsap'),(r'\bAI\b','ˌAˈI')]}
def norm(t,l):
    t=t.replace('’',"'").replace('351 847 2396','tre cinque uno, otto quattro sette, due tre nove sei' if l=='it' else 'three five one, eight four seven, two three nine six').replace('+39 ','')
    return t.replace('Mercurio 2','Mercurio due' if l=='it' else 'Mercurio two')
def ipa(t,l):
    t=norm(t,l); parts=[t]
    for p,x in SP[l]:
        n=[]
        for q in parts:
            if isinstance(q,tuple): n.append(q); continue
            for k,c in enumerate(re.split('('+p+')',q)): n.append((x,) if k%2 else c)
        parts=n
    s=''
    for q in parts:
        if isinstance(q,tuple): s+=q[0]; continue
        if not q: continue
        if not re.search(r'\w',q): s+=q; continue
        a=phonemize([q],language='it' if l=='it' else 'en-gb',backend='espeak',with_stress=True,preserve_punctuation=True,tie=True)[0].strip(); a=re.sub(r'\(\w+\)','',a)
        s+=(' ' if q[0]==' ' else '')+a+(' ' if q[-1]==' ' else '')
    for a,b in (('d͡ʒ','ʤ'),('t͡ʃ','ʧ'),('d͡z','ʣ'),('t͡s','ʦ'),('t͡ʃː','ʧʧ'),('dʒ','ʤ'),('tʃ','ʧ'),('dz','ʣ'),('ts','ʦ'),('͡','')): s=s.replace(a,b)
    if l=='it': s=re.sub(r'(?<!\w)ˈiːn(?!\w)','in',s); s=re.sub(r'(?<!\w)sˈu(?!\w)','su',s).replace('ɪ','i').replace('ʊ','u')
    if l=='en':
        for a,b in (('aɪ','I'),('aʊ','W'),('eɪ','A'),('əʊ','Q'),('ɔɪ','Y')): s=s.replace(a,b)
    return re.sub(r' +',' ',s).strip()
def synth(text,room,l):
    st,sp=VO[l][room]; out=[]
    for sent in re.split(r'(?<=[.!?:])\s+',text):
        p=ipa(sent,l); tk=[TK[c] for c in p if c in TK]; miss={c for c in p if c not in TK}
        if miss: print('MISS',miss)
        a=S.run(None,{'tokens':np.array([[0,*tk,0]],np.int64),'style':st[min(len(tk),509)][None].astype(np.float32),'speed':np.array([sp],np.float32)})[0].reshape(-1); e=np.flatnonzero(np.abs(a)>.006); a=a[max(0,e[0]-600):e[-1]+1500]; out+=[a,np.zeros(int(24000*.20),np.float32)]
    a=np.concatenate(out); return a/max(.05,np.abs(a).max())*.86
def key(t,r):  # the same small hash as site/talk.js
    h=2166136261
    for c in (r+'|'+t).encode('utf8'): h=((h^c)*16777619)&0xffffffff
    return format(h,'08x')
def write(a,f): subprocess.run(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar','24000','-ac','1','-i','-','-af','loudnorm=I=-17:TP=-2:LRA=9','-ar','24000','-c:a','aac','-b:a','32k','-movflags','+faststart',f],input=a.astype(np.float32).tobytes(),check=True)
