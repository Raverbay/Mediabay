# converts renders for the web, measures the phone, builds the shop page shown on the laptop
import asyncio,json,os,numpy as np,http.server,threading,functools
from PIL import Image
from playwright.async_api import async_playwright
I='/home/claude/mediabay/site/img/'; O='/home/claude/work/render/out/'; os.makedirs(I+'seq',exist_ok=True)
def fade(im,kx=.13,ky=.10): # shadows melt into the page instead of stopping at the picture's edge
    a=np.array(im).astype(np.float32); h,w=a.shape[:2]; f=lambda n,k:np.clip(np.minimum(np.arange(n),np.arange(n)[::-1])/(n*k),0,1); m=np.minimum.outer(np.ones(h),f(w,kx)); m*=f(h,ky)[:,None]; m=m*m*(3-2*m); a[...,3]*=m; return Image.fromarray(a.astype(np.uint8))
def w(n,q=84,size=None,dst=None):
    p=O+n+'.png'
    if not os.path.exists(p): print('missing',n); return
    im=Image.open(p); im=im.resize(size,Image.LANCZOS) if size else im; im=fade(im,.05,.03) if n=='laptop' else fade(im) if n[:2] in ('v-','se') else im; im.save(I+(dst or n)+'.webp',quality=q,method=6,alpha_quality=90)
for n in ('hero','hero-tall','room-a','room-b','line','brand'): w(n,92)
for n in ('phone',): w(n,88)
for s in ('travertino','ardesia','terracotta'):
    for m in ('ottone','acciaio','nero'): w(f'v-{s}-{m}',86)
for i in range(28): w(f'seq{i:02d}',80,None,f'seq/{i:02d}')
a=np.array(Image.open(O+'phone.png'))[...,3]>128; ys=np.where(a.any(1))[0]; xs=np.where(a[300:350].any(0))[0]; H,W=a.shape
sc={'line':json.load(open(O+'line.json')),'laptop':[round(v,3) for v in json.load(open(O+'laptop.json'))],'phone':[xs[0]/W,ys[0]/H]}; w('laptop',88); json.dump(sc,open('/home/claude/mediabay/_src/scene.json','w')); print(sc)
CSS="""@font-face{font-family:A;src:url(/site/vendor/archivo.woff2);font-weight:100 900}*{margin:0;box-sizing:border-box}body{font:430 21px/1.5 A;color:#10232a;background:#eceeec;letter-spacing:-.01em}nav{display:flex;justify-content:space-between;align-items:center;padding:26px 56px;font-size:19px;font-weight:520}nav b{font-size:30px;font-weight:520;letter-spacing:-.05em}nav span{display:flex;gap:38px}.h{position:relative;height:730px;overflow:hidden;color:#fff}.h img{position:absolute;width:100%;top:-40px}.h div{position:absolute;left:56px;top:150px;width:620px}h1{font-size:104px;font-weight:480;line-height:.92;letter-spacing:-.05em;margin-bottom:26px}h2{font-size:58px;font-weight:480;letter-spacing:-.04em;line-height:1.04}.b{display:inline-block;background:#10232a;color:#fff;border-radius:6px;padding:17px 30px;font-weight:560}.p{display:grid;grid-template-columns:1fr 1fr;gap:70px;padding:90px 56px;align-items:center}.p img{width:100%}.o{display:flex;gap:10px;margin:14px 0 26px}.o i{font-style:normal;border:1px solid #10232a55;border-radius:6px;padding:10px 20px}.o i.s{background:#10232a;color:#fff}.g{display:grid;grid-template-columns:repeat(3,1fr);gap:26px;padding:0 56px 90px}.g div{background:#dfe3e1;padding:20px 24px 26px;font-weight:560}.g img{width:100%}.r img{width:100%;display:block}.f{display:grid;grid-template-columns:repeat(3,1fr);gap:40px;padding:70px 56px 90px}.f b{display:block;font-weight:600;margin-bottom:6px}"""
PAGE=f"""<html><head><base href="http://localhost:8190/"><style>{CSS}</style></head><body><nav><b>Faro</b><span><i style="font-style:normal">Lampada</i><i style="font-style:normal">Materiali</i><i style="font-style:normal">Assistenza</i><i style="font-style:normal">Carrello (1)</i></span></nav><div class="h"><img src="/site/img/hero.webp"><div><h1>Una luce da portare ovunque.</h1><p style="margin-bottom:30px;font-size:24px">Pietra, ottone e vetro opalino.<br>Fatta per restare.</p><span class="b" style="background:#fff;color:#10232a">Scegli la tua</span></div></div>
<div class="p"><img src="/site/img/v-travertino-ottone.webp"><div><h2>Faro</h2><p style="margin:18px 0 30px">Lampada da tavolo in pietra naturale, con diffusore in vetro rigato. Altezza 42 cm.</p><b style="font-weight:600">Base</b><div class="o"><i class="s">Travertino</i><i>Ardesia</i><i>Terracotta</i></div><b style="font-weight:600">Metallo</b><div class="o"><i class="s">Ottone</i><i>Acciaio</i><i>Nero</i></div><p style="font-size:34px;margin:8px 0 22px">480 €</p><span class="b">Aggiungi al carrello</span></div></div>
<div class="g"><div><img src="/site/img/v-ardesia-ottone.webp">Ardesia e ottone</div><div><img src="/site/img/v-terracotta-nero.webp">Terracotta e nero</div><div><img src="/site/img/v-travertino-acciaio.webp">Travertino e acciaio</div></div><div class="r"><img src="/site/img/room-b.webp"></div><div class="f"><p><b>Spedizione</b>Consegna assicurata, con imballo riciclabile.</p><p><b>Assistenza</b>Ricambi disponibili per ogni componente.</p><p><b>Resi</b>Trenta giorni per ripensarci.</p></div></body></html>"""
class HH(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
threading.Thread(target=http.server.ThreadingHTTPServer(('',8190),functools.partial(HH,directory='/home/claude/mediabay')).serve_forever,daemon=True).start()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1300,'height':846}); await pg.goto('http://localhost:8190/404.html'); await pg.set_content(PAGE); await pg.wait_for_timeout(2500); await pg.screenshot(path=O+'shop.png',full_page=True); await b.close()
asyncio.run(main()); w('shop',84); os.system(f'du -sh {I}; ls -la {I} | awk "{{print \\$5,\\$9}}"')
