import asyncio,base64,http.server,threading,functools
from playwright.async_api import async_playwright
for port,d in [(8142,'/home/claude/mediabay'),(8143,'/home/claude/work/t180/package')]:
    class H(http.server.SimpleHTTPRequestHandler):
        def log_message(s,*a): pass
        def end_headers(s): s.send_header('Access-Control-Allow-Origin','*'); super().end_headers()
    threading.Thread(target=http.server.ThreadingHTTPServer(('',port),functools.partial(H,directory=d)).serve_forever,daemon=True).start()
import os; O='/home/claude/mediabay/site/ar/'; os.makedirs(O,exist_ok=True)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"]); pg=await b.new_page(); pg.on('pageerror',lambda e:print('ERR',e)); await pg.goto('http://localhost:8142/privacy.html')
        await pg.set_content('<script type="importmap">{"imports":{"three":"http://localhost:8142/site/vendor/three.module.min.js"}}</script><script type="module">import * as T from "three";import {GLTFExporter} from "http://localhost:8143/examples/jsm/exporters/GLTFExporter.js";import {USDZExporter} from "http://localhost:8143/examples/jsm/exporters/USDZExporter.js";import {toCreasedNormals} from "http://localhost:8143/examples/jsm/utils/BufferGeometryUtils.js";window.X={T,GLTFExporter,USDZExporter,toCreasedNormals}</script>'); await pg.wait_for_function('window.X',timeout=60000)
        W={'rovere':('#b98a57',.55),'noce':('#5d3a22',.5),'nero':('#1b1b1c',.5)}; F={'verde':'#33473d','sabbia':'#b8a688','ruggine':'#7a3a21'}
        for w,(wc,wr) in W.items():
            for f,fc in F.items():
                r=await pg.evaluate("""async([wc,wr,fc])=>{const {T,GLTFExporter,USDZExporter,toCreasedNormals}=X,man=await fetch('http://localhost:8142/site/hall/index.json').then(r=>r.json());const mesh=async n=>{const m=man[n],b=await fetch(`http://localhost:8142/site/hall/${n}.bin`).then(r=>r.arrayBuffer()),q=new Uint16Array(b,0,m.v*4),p=new Float32Array(m.v*3);const c=[-1.95,.22,-(11.4*2+6.3)];for(let i=0;i<m.v;i++)for(let k=0;k<3;k++)p[i*3+k]=m.lo[k]+q[i*4+k]/65535*(m.hi[k]-m.lo[k])-c[k];const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(p,3));const o=m.v*12;g.setIndex(new T.BufferAttribute(m.wide?new Uint32Array(b.slice(o,o+m.i*4)):new Uint16Array(b.slice(o,o+m.i*2)),1));return toCreasedNormals(g,.8)};
                const S=new T.Scene(),g=new T.Group();g.add(new T.Mesh(await mesh('2-chairwood'),new T.MeshStandardMaterial({color:wc,roughness:wr})),new T.Mesh(await mesh('2-chairseat'),new T.MeshStandardMaterial({color:fc,roughness:.95})));S.add(g);S.updateMatrixWorld(true);const bb=new T.Box3().setFromObject(g);const b64=u=>{let t='';for(let i=0;i<u.length;i+=8192)t+=String.fromCharCode(...u.subarray(i,i+8192));return btoa(t)};return [b64(new Uint8Array(await new GLTFExporter().parseAsync(S,{binary:true}))),b64(await new USDZExporter().parseAsync(S,{quickLookCompatible:true})),[...bb.min.toArray(),...bb.max.toArray()].map(v=>+v.toFixed(3))]}""",[wc,wr,fc])
                for e,d in zip(('glb','usdz'),r): open(f'{O}nora-{w}-{f}.{e}','wb').write(base64.b64decode(d))
        print(r[2]); await b.close()
asyncio.run(main())
