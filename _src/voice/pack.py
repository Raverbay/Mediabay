"""One file per consultant and language: 4 bytes of header length, a JSON list {line: [start, size]}, then the recordings."""
import json,os,struct,sys,subprocess
V='/home/claude/work/tts/voice/'; O=sys.argv[1]; wav=len(sys.argv)>2; os.makedirs(O,exist_ok=True); n=0
for l in ('it','en'):
    j=json.load(open(V+l+'.json')); R={}
    for k,(r,t,d) in j.items(): R.setdefault(r,[]).append(k)
    for r,ks in R.items():
        b=b''; h={}
        for k in ks:
            f=V+k+'.m4a'; x=subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-ar','8000','-f','wav','-'],capture_output=True).stdout if wav else open(f,'rb').read(); h[k]=[len(b),len(x)]; b+=x
        q=json.dumps(h,separators=(',',':')).encode(); open(f'{O}/{r}-{l}.bin','wb').write(struct.pack('<I',len(q))+q+b); n+=1
print(n,'files')
