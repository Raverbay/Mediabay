L=open('/home/claude/work/hall-old.js').read().split('\n'); g=lambda a,b=None:'\n'.join(L[a-1:(b or a)])
def rep(s,*p):
    for a,b in zip(p[::2],p[1::2]):
        assert a in s,a[:90]; s=s.replace(a,b)
    return s
o=[]
o.append('''// One walk through a house by the sea. Every step is an architectural picture computed in Blender (see _src/home/) together with its distances;
// the browser stands the pictures up in space, walks between them and draws the screens, so the visitor really goes in through the door.
import * as T from './vendor/three.module.min.js';''')
s=g(4,7)
i=s.index("YS = ["); j=s.index("B = (x, y, z)"); s=s[:i]+s[j:]; s=rep(s,"antialias: true","antialias: false","new T.PerspectiveCamera(34, 1, .08, 3000)","new T.PerspectiveCamera(42, 1, .05, 30000)")
o.append(s)
# the normal map of the sea, the rings
s=next(x for x in L if x.startswith('{ var nor = { value: null }')); o.append('const time = { value: 0 }, rp = { value: Array.from({ length: 8 }, () => new T.Vector4(0, 0, 99, 0)) };'); o.append(s)
s=next(x for x in L if x.startswith('const TL = new T.TextureLoader()')); a=s.index('const tex = (n'); h=s.index("man = await again"); h2=s.index("lite = small"); s=s[:h]+"lite = small ? '-s' : '', [man, W] = await Promise.all([again(() => get('hall/index.json', 'json')), again(() => get('walk/walk.json', 'json'))]);"; o.append(s)
i=next(k for k,x in enumerate(L) if x.startswith('const mesh = async n =>')); o.append('\n'.join(L[i:i+6]).split('\nconst floorK')[0])
o.append('''const tint = { wood: new T.MeshBasicMaterial(), seat: new T.MeshBasicMaterial() }, chair = new T.Group(), goal0 = 0;

/* ---------- screens in the rooms ---------- */
// displays cover what the picture shows there; posters and boxes were photographed white and take their print here, keeping the real light
const SV = 'varying vec2 v;void main(){v=uv;vec4 p=modelViewMatrix*vec4(position,1.);p.xyz*=.972;gl_Position=projectionMatrix*p;}', mark = (o, n) => { const d = W.screens[n], X = B(...d.ex), U = B(...d.ey), Z = X.clone().cross(U); o.matrixAutoUpdate = false; o.matrix.makeBasis(X, U, Z).setPosition(B(...d.c)); o.frustumCulled = false; S.add(o); return o; };
const FN = 'Archivo, Arial', scr = (n, CW, CH) => { const k = Object.assign(document.createElement('canvas'), { width: CW, height: CH }), t = new T.CanvasTexture(k), d = W.screens[n]; t.colorSpace = T.NoColorSpace; t.anisotropy = 8; const m = new T.ShaderMaterial({ uniforms: { map: { value: t } }, vertexShader: SV, fragmentShader: `uniform sampler2D map;varying vec2 v;void main(){vec3 c=texture2D(map,v).rgb;gl_FragColor=vec4(${d.mul ? 'c*1.13' : 'c*.95'},1.);}`, transparent: true, depthWrite: false, blending: T.CustomBlending, blendEquation: T.AddEquation, blendSrc: d.mul ? T.DstColorFactor : T.OneFactor, blendDst: T.ZeroFactor, blendSrcAlpha: T.ZeroFactor, blendDstAlpha: T.OneFactor }); const o = mark(new T.Mesh(new T.PlaneGeometry(d.w, d.h), m), n); o.renderOrder = 5; return { k, x: k.getContext('2d'), t, o, s: '' }; };''')
o.append(g(69))
o.append("const INK = '#13262c', PAPER = '#eef0ed', SOFT = '#5d6f73';\nconst tablet = scr('tablet', 900, 1277), totem = scr('totem', 880, 1742), bench = scr('bench', 1500, 864), home = scr('home', 1500, 864), board = scr('board', 1500, 864), label = scr('label', 1330, 840), desk = scr('desk', 1250, 740), dir = scr('dir', 840, 1440), art = [0, 1, 2].map(i => scr('art' + i, 700, 1000));")
o.append(rep(g(72),"'visit', 'honey'","'kitchen-salvia', 'kitchen-bianco', 'kitchen-rovere', 'kitchen-blu', 'honey'"))
o.append(g(73,76))
s=g(77); a=s.index('{ const p = add('); s=s[:a]+"chairRT.texture.colorSpace = T.NoColorSpace; { const d = W.screens.bench, w = 700 / 1500 * d.w, m = new T.ShaderMaterial({ uniforms: { map: { value: chairRT.texture } }, vertexShader: SV, fragmentShader: 'uniform sampler2D map;varying vec2 v;void main(){vec3 c=max(texture2D(map,v).rgb,0.);c=mix(c*12.92,1.055*pow(c,vec3(.41666))-.055,step(.0031308,c));gl_FragColor=vec4(c*.95,1.);}', transparent: true, depthWrite: false, blending: T.CustomBlending, blendSrc: T.OneFactor, blendDst: T.ZeroFactor, blendSrcAlpha: T.ZeroFactor, blendDstAlpha: T.OneFactor }), g = new T.PlaneGeometry(w, d.h); g.translate(-(d.w - w) / 2, 0, 0); const o = mark(new T.Mesh(g, m), 'bench'); o.renderOrder = 6; }"; o.append(s)
o.append(g(78))
o.append('''// the house: the same kitchen, photographed in four finishes
let front = 'salvia'; const paintHome = () => draw(home, root.lang + front, (x, W, H) => { const m = pics['kitchen-' + front]; x.fillStyle = '#2b2622'; x.fillRect(0, 0, W, H); img(x, m, 0, 0, W, H); const g = x.createLinearGradient(0, H - 210, 0, H); g.addColorStop(0, '#0b151a00'); g.addColorStop(1, '#0b151ad9'); x.fillStyle = g; x.fillRect(0, H - 210, W, 210); tx(x, L('Casa 3, cucina', 'House 3, kitchen'), 52, H - 84, '600 52', '#fff'); tx(x, { salvia: L('Ante color salvia', 'Sage doors'), bianco: L('Ante bianche', 'White doors'), rovere: L('Ante in rovere', 'Oak doors'), blu: L('Ante blu', 'Blue doors') }[front], 52, H - 36, '460 36', '#e6e9e8'); });''')
o.append(g(80,88))
o.append(g(89)[g(89).index('paintDir = '):].join(['const ','']))
o.append("const labels = [['box0', 420, 560, 0], ['box0s', 420, 700, 1], ['box1', 420, 546, 0], ['box1s', 420, 607, 1]].map(([n, a, b, f]) => Object.assign(scr(n, a, b), { f }));")
s=g(91,93); i=s.index(" draw(brand, key"); s=s[:i]+" };"; s=rep(s,"x.clearRect(0, 0, W, H);","x.fillStyle = a; x.fillRect(0, 0, W, H);"); o.append(s)
o.append("const setTint = () => {}; const first4 = () => { paintDir(); paintTablet(0); paintTotem(0); paintBench(); paintHome(); paintBoard(0); paintLabel(0); paintStudio(); };")
o.append('''/* ---------- the walk ---------- */
// u | x, forward, height | on a wide screen: direction, tilt, lens | on a phone: direction, tilt, lens
const K = W.K, flat = K.map(k => k.slice(1)), us = K.map(k => k[0]);''')
s=g(110); s='const '+s[s.index('pose = u =>'):]; o.append(s)
o.append(g(111)); o.append(rep(g(112),"Math.hypot(b[3] - a[3], b[4] - a[4], b[5] - a[5])","Math.abs(b[3] - a[3]) * .12","n < 8","n < 9","(4 + Math.min(v, 90) ** .82)","(3.2 + Math.min(v, 60) ** .80)"))
o.append(rep(g(113),"const toU","const toU")) 
o.append(rep(g(114),"const full = new Set(); ","","lit = null, ",""))
o.append('''const size = () => { vw = canvas.clientWidth; vh = canvas.clientHeight; R.setPixelRatio(ratio); R.setSize(vw, vh, false); for (const t of RT) t.setSize(Math.round(vw * ratio), Math.round(vh * ratio)); cam.aspect = vw / vh; refit(); measure(); };
const RT = [0, 1].map(() => new T.WebGLRenderTarget(16, 16, { minFilter: T.LinearFilter, magFilter: T.LinearFilter, generateMipmaps: false }));''')
o.append(g(116,118).replace('so the browser can move through it, wake the sea and switch the lights on.','so the browser can wake the sea and switch the lights on.'))
o.append(rep(g(119,129),"uniforms.nor","uniforms.nor") if 0 else g(119,129).replace("nor: sea.material.uniforms.nor","nor"))
s=g(130); s=s.replace("PH.set = n; refit();","PH.set = n; cover(n); refit();"); o.append(s)
o.append('''const refit = () => { const f = FRAME[PH.set]; if (!f) return; const sa = vw / vh, U = PM.uniforms.s.value.set(sa > f.ia ? 1 : sa / f.ia, sa > f.ia ? f.ia / sa : 1), c = W.cover[PH.set], v = 2 * Math.atan(f.tf * U.y / 1.05) * 180 / Math.PI; flat[0] = [...c.p, c.y, c.t, v, c.y, c.t, v]; if (PH.set !== frameOf()) shoot().catch(() => {}); };''')
o.append(g(132).replace("const IN = -.055, ","const "))
o.append(g(133,136))
o.append('''const opening = dt => { PH.on = PH.set ? 1 - sm(-.9995, -.985, u) : 0; if (!PH.set) return; begun += dt; const goal = still || u > -.97 || root.classList.contains('all') ? 1 : loaded() * .62, sp = u > -.97 ? 1.6 : .30; power = still ? 1 : Math.min(goal, power + dt * sp * (begun > .7 ? 1 : 0)); const m = 1 - Math.exp(-dt * 3); orb += (orbT - orb) * m; tilt += (tiltT - tilt) * m; if (!grip) orbT *= Math.exp(-dt * .5); for (const r of rp.value) r.z += dt; if (!still && u < -.97 && (idle -= dt) < 0) { idle = 4 + Math.random() * 4; drop((Math.random() - .5) * 9, 11 + Math.random() * 7, .55); }
  const U = PM.uniforms, k = clamp((u + 1) * 40), I = still ? 0 : (1 - clamp(begun / 7)) ** 3 * (1 - k); U.pw.value = power; U.a.value = PH.on; U.lx.value = 0; U.zo.value = 1 + .10 * I; U.rise.value = -.012 * I; U.m.value.set(still ? 0 : (orb * .016 + tilt * .010 + mouse.a * .009 * (hover ? 1 : 0) + Math.sin(clock * .13) * .0035), still ? 0 : mouse.b * -.003 * (hover ? 1 : 0)).multiplyScalar(1 - k); };''')
o.append(open('/home/claude/work/ibr.js').read())
o.append(rep(g(146),"","") if 0 else g(146,147))
s=g(148); s=s.replace("u < last - .1 ?","u < last - .1 ?"); o.append(s)
o.append(rep(g(149,153),"setTimeout(() => { if (id === trip) veil.classList.remove('on'); }, home ? 160 : 90);","const t0 = performance.now(), lift = () => { if (id !== trip) return; if (window.Hall.awake() || performance.now() - t0 > 9000) { window.Hall.jump(); veil.classList.remove('on'); } else setTimeout(lift, 60); }; setTimeout(lift, home ? 160 : 90);")); o.append(rep(g(154,155),'1400, 6500))','1400, a.id === \'enter\' ? 9500 : 6500))'))
s=g(156); i=s.index("const hit = (x, y) =>"); j=s.index("canvas.addEventListener('click'"); s=s[:i]+"const hit = (x, y) => { if (talkTo || u < -.1) return null; const a = new T.Vector3(), b = new T.Vector3(); for (const id of Object.keys(W.people)) { const p = W.people[id]; if (!p.head) continue; a.copy(B(p.head[0], p.head[1], p.head[2] + .2)); if (a.distanceTo(cam.position) > 6.5) continue; b.copy(B(p.x, p.y, 1.55)); a.project(cam); b.project(cam); if (a.z > 1) continue; const top = (1 - a.y) / 2 * vh, bot = (1 - b.y) / 2 * vh, cx = (a.x + 1) / 2 * vw; if (y > top - 10 && y < bot && Math.abs(x - cx) < (bot - top) * .19) return id; } return null; }; "+s[j:]; s=s.replace("u > 5.9 && u < 6.95","u > 6.9 && u < 7.95"); o.append(s)
o.append(g(157).replace("front = v; }","front = v; paintHome(); }")); o.append(g(158))
o.append(g(159).replace("if (ready || PH.on) paint();","paint();").replace("live(dt); ","").replace("if (slow > 26 && ratio > .8)","if (slow > 26 && !coarse) { coarsen(); slow = 16; frames = -50; } else if (slow > 26 && ratio > .8)"))
o.append(open('/home/claude/work/ibr2.js').read())
open('/home/claude/mediabay/site/hall.js','w').write('\n'.join(o)+'\n')
