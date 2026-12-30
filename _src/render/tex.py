import asyncio,base64,io
from PIL import Image
from playwright.async_api import async_playwright
def b64(im): f=io.BytesIO(); im.save(f,'JPEG',quality=93); return 'data:image/jpeg;base64,'+base64.b64encode(f.getvalue()).decode()
h=Image.open('out/hero-tall.png').convert('RGB'); hero=b64(h.crop((120,250,1080,1616)))
F=base64.b64encode(open('/home/claude/mediabay/site/vendor/archivo.woff2','rb').read()).decode()
CSS="<style>@font-face{font-family:A;src:url(data:font/woff2;base64,%s);font-weight:100 900;font-stretch:62%% 125%%}*{margin:0;box-sizing:border-box}body{font-family:A;letter-spacing:-.02em}</style>"%F
flute=lambda c,n=19:''.join(f'<rect x="{18+i*9.6-.6}" y="58" width="1.3" height="176" fill="{c}"/>' for i in range(n))
draw=lambda c:f'<svg viewBox="0 0 210 330" style="width:100%"><g fill="none" stroke="{c}" stroke-width="1.6"><circle cx="105" cy="13" r="6"/><path d="M8 52C16 30 56 20 105 20s89 10 97 32z"/><rect x="18" y="58" width="174" height="176"/><rect x="8" y="238" width="194" height="13" rx="6"/><path d="M2 256h206v52a8 8 0 0 1-8 8H10a8 8 0 0 1-8-8z"/></g>{flute(c)}</svg>'
P={'poster':(1040,1480,f'<body style="background:#e9e4da;color:#1a2a30"><div style="position:absolute;inset:44px 44px 330px;background:url({hero}) 50% 78%/cover"></div><div style="position:absolute;left:44px;right:44px;bottom:44px;display:flex;justify-content:space-between;align-items:flex-end"><b style="font-size:250px;font-weight:480;line-height:.74;letter-spacing:-.06em">Faro</b><span style="font-size:29px;line-height:1.3;text-align:right;letter-spacing:-.01em">Lampada da tavolo<br>in pietra, ottone e vetro</span></div>'),
'pack':(900,1620,f'<body style="background:#12333c;color:#e8dcc3"><div style="position:absolute;left:250px;right:250px;top:400px">{draw("#d9b773")}</div><b style="position:absolute;left:70px;top:64px;font-size:150px;font-weight:480;line-height:.8;letter-spacing:-.055em">Faro</b><span style="position:absolute;left:74px;bottom:74px;font-size:34px;line-height:1.35;letter-spacing:-.01em">Lampada da tavolo<br>Travertino e ottone</span>'),
'pack-side':(900,1620,'<body style="background:#0f2c34;color:#d9c9a6"><div style="position:absolute;left:74px;right:74px;bottom:74px;font-size:34px;line-height:1.5;letter-spacing:-.01em">Altezza 42 cm<br>Base in travertino<br>Vetro opalino rigato<br>Sorgente LED</div><b style="position:absolute;left:70px;top:64px;font-size:70px;font-weight:480">Faro</b>'),
'card':(850,550,'<body style="background:#f0ece3;color:#12333c"><b style="position:absolute;left:52px;top:44px;font-size:120px;font-weight:480;line-height:.8;letter-spacing:-.055em">Faro</b><span style="position:absolute;left:54px;bottom:48px;font-size:30px;line-height:1.4;letter-spacing:0">Luce da tavolo</span>'),
'card-b':(850,550,f'<body style="background:#12333c"><div style="position:absolute;left:320px;top:95px;width:210px">{draw("#d9b773")}</div>')}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for n,(w,hh,x) in P.items(): pg=await b.new_page(viewport={'width':w,'height':hh}); await pg.set_content('<html><head>'+CSS+'</head>'+x); await pg.evaluate("document.fonts.load('480 50px A')"); await pg.wait_for_timeout(500); await pg.screenshot(path=n+'.png'); await pg.close()
        await b.close()
asyncio.run(main())
