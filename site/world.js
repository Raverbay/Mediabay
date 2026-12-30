// MediaBay: a whole town the colour of the sky. Shops are invisible until MediaBay paints them.
// The first one is the visitor's: name and trade change it live. A bicycle leads the scroll down the street to the sea.
import * as T from './vendor/three.module.min.js';

const canvas = document.getElementById('world'), root = document.documentElement;
const LOGO = 'M168 360C175 359 189 352 266 315C325 286 329 284 333 274C337 266 337 62 333 54C327 42 313 35 301 39C298 40 291 44 285 48C279 52 260 64 244 74C229 84 210 96 203 101L190 109L156 84C102 45 71 23 63 17C52 9 46 7 38 7C25 7 15 13 9 24C6 30 6 30 6 182C6 357 5 342 14 351C22 360 25 360 53 360C76 360 76 360 80 356L84 352L84 246C85 128 84 135 91 133C96 131 98 132 135 155C154 168 187 189 207 202C257 234 257 230 208 259C192 268 166 283 150 291C122 307 117 311 117 315C116 331 117 336 120 341C128 357 148 365 168 360Z';
const LIME = '#c3fb1c', INK = '#11160a', FOV = 32, GAP = 30, still = matchMedia('(prefers-reduced-motion:reduce)').matches;
const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v)), lerp = (a, b, k) => a + (b - a) * k, smooth = k => (k = clamp(k), k * k * (3 - 2 * k)), PI = Math.PI;
let seed = 7; const rnd = (a = 0, b = 1) => { seed = (seed * 16807) % 2147483647; return a + (b - a) * (seed / 2147483647); }, pick = a => a[Math.floor(rnd(0, a.length))];
const lang = () => root.lang === 'en' ? 1 : 0;

const renderer = new T.WebGLRenderer({ canvas, antialias: true, powerPreference: 'high-performance' });
renderer.toneMapping = T.NoToneMapping; renderer.shadowMap.enabled = true; renderer.shadowMap.type = T.PCFSoftShadowMap;
await Promise.all([document.fonts.load('900 80px Archivo'), document.fonts.load('600 30px Archivo')]).catch(() => {});

const scene = new T.Scene(), cam = new T.PerspectiveCamera(FOV, 1, 1, 260), sky = new T.Color(LIME), SKY2 = new T.Color('#bfeaff'), LIMEC = new T.Color(LIME), DAY = new T.Color(LIME), NIGHT = new T.Color('#080d24'), CAMO = new T.Color('#2b3d6b');
scene.background = sky; scene.fog = new T.Fog(sky, 40, 120);
{ const room = new T.Scene(); room.background = new T.Color('#8f9a78');
  for (const [x, y, z, w, h, k] of [[-5, 6, 5, 5, 6, 7], [6, 5, 3, 3, 7, 5], [0, 8, -5, 9, 3, 4]]) { const m = new T.Mesh(new T.PlaneGeometry(w, h), new T.MeshBasicMaterial({ color: new T.Color(k, k, k), side: T.DoubleSide })); m.position.set(x, y, z); m.lookAt(0, 0, 0); room.add(m); }
  const p = new T.PMREMGenerator(renderer); scene.environment = p.fromScene(room, .04).texture; scene.environmentIntensity = .42; p.dispose(); }
const hemi = new T.HemisphereLight('#ffffff', '#dfffa0', 1.25); scene.add(hemi);
const sun = new T.DirectionalLight('#fff6e0', 2.2); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.radius = 4; sun.shadow.bias = -.0006; sun.shadow.normalBias = .04;
Object.assign(sun.shadow.camera, { left: -24, right: 24, top: 24, bottom: -24, near: 1, far: 90 }); scene.add(sun, sun.target);

/* ---------- the paint: every surface is town-coloured until a wave of colour reaches it ---------- */
const SPL = 8, G = { uGO: { value: new T.Vector3(0, 0, 0) }, uG: { value: -3 }, uS: { value: Array.from({ length: SPL }, () => new T.Vector4(0, 0, 0, -3)) }, uLime: { value: LIMEC } };
const wave = () => ({ uO: { value: new T.Vector3() }, uR: { value: -3 } }), NEVER = wave(), ALWAYS = wave(); ALWAYS.uR.value = 1e4;
const paint = (w, o = {}, gloss) => { const m = new (gloss ? T.MeshPhysicalMaterial : T.MeshStandardMaterial)({ vertexColors: !o.map, roughness: gloss ? .32 : .82, ...(gloss ? { clearcoat: .8, clearcoatRoughness: .15 } : {}), ...o });
  m.onBeforeCompile = s => { Object.assign(s.uniforms, G, w);
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vW;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvW=(modelMatrix*vec4(transformed,1.)).xyz;');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>\nvarying vec3 vW;uniform vec3 uO,uGO,uLime;uniform float uR,uG;uniform vec4 uS[${SPL}];
float wet(vec3 o,float r,float n,inout float e){float d=distance(vW,o)+n;e=max(e,(1.-smoothstep(0.,.55,abs(d-r+.3)))*step(d,r+.4));return 1.-smoothstep(r-.45,r,d);}`)
      .replace('#include <color_fragment>', `#include <color_fragment>\n{float n=(sin(vW.x*2.3+vW.y)*sin(vW.y*2.1+vW.z*1.7)+1.)*.35,e=0.,k=wet(uO,uR,n,e);k=max(k,wet(uGO,uG,n*3.,e));for(int i=0;i<${SPL};i++)k=max(k,wet(uS[i].xyz,uS[i].w,n,e));
float l=dot(diffuseColor.rgb,vec3(.3,.59,.11));vec3 c=uLime*(.8+.2*l);diffuseColor.rgb=mix(mix(c,diffuseColor.rgb,k),vec3(1.),e*step(uR,1e3)*.85);}`); };
  m.customProgramCacheKey = () => 'mb' + !!gloss + !!o.map; return m; };

/* ---------- a builder that bakes many painted parts into one mesh ---------- */
const M4 = new T.Matrix4(), Q = new T.Quaternion(), E3 = new T.Euler(), V = (x = 0, y = 0, z = 0) => new T.Vector3(x, y, z), col = new T.Color();
class Bake { constructor() { this.p = []; this.n = []; this.c = []; }
  add(g, color, x = 0, y = 0, z = 0, rx = 0, ry = 0, rz = 0, sx = 1, sy = sx, sz = sx) { g = g.index ? g.toNonIndexed() : g.clone(); M4.compose(V(x, y, z), Q.setFromEuler(E3.set(rx, ry, rz)), V(sx, sy, sz)); g.applyMatrix4(M4); col.set(color);
    const p = g.attributes.position.array, n = g.attributes.normal.array; for (let i = 0; i < p.length; i += 3) { this.p.push(p[i], p[i + 1], p[i + 2]); this.n.push(n[i], n[i + 1], n[i + 2]); this.c.push(col.r, col.g, col.b); } return this; }
  mesh(mat, parent = scene, cast = true) { const g = new T.BufferGeometry(); for (const [k, a] of [['position', this.p], ['normal', this.n], ['color', this.c]]) g.setAttribute(k, new T.Float32BufferAttribute(a, 3)); const m = new T.Mesh(g, mat); m.castShadow = cast; m.receiveShadow = true; parent.add(m); return m; } }
const memo = {}, once = (k, f) => memo[k] ||= f(), box = (w, h, d) => once(`b${w},${h},${d}`, () => new T.BoxGeometry(w, h, d)), cyl = (a, b, h, s = 20) => once(`c${a},${b},${h},${s}`, () => new T.CylinderGeometry(a, b, h, s)), ball = (r, s = 20) => once(`s${r},${s}`, () => new T.SphereGeometry(r, s, Math.ceil(s * .6))), ring = (r, t, a = PI * 2, s = 28) => once(`t${r},${t},${a}`, () => new T.TorusGeometry(r, t, 10, s, a));
const soft = (w, h, d, r = .1) => once(`r${w},${h},${d},${r}`, () => { r = Math.min(r, w / 2, h / 2, d / 2); const g = new T.BoxGeometry(1, 1, 1, 5, 5, 5), p = g.attributes.position, n = g.attributes.normal, S = [w / 2, h / 2, d / 2];
  const map = (v, s) => { const i = Math.round((v + .5) * 5); return [-s, -s + .3 * r, -s + r, s - r, s - .3 * r, s][i]; }, a = V(), c = V();
  for (let i = 0; i < p.count; i++) { a.set(map(p.getX(i), S[0]), map(p.getY(i), S[1]), map(p.getZ(i), S[2])); c.set(clamp(a.x, -S[0] + r, S[0] - r), clamp(a.y, -S[1] + r, S[1] - r), clamp(a.z, -S[2] + r, S[2] - r)); a.sub(c).normalize(); n.setXYZ(i, a.x, a.y, a.z); a.multiplyScalar(r).add(c); p.setXYZ(i, a.x, a.y, a.z); } return g; });
const lathe = pts => new T.LatheGeometry(pts.map(([x, y]) => new T.Vector2(x, y)), 36);
const rod = (b, c, r, a, z, s = 10) => { const d = V().subVectors(z, a), l = d.length(); Q.setFromUnitVectors(V(0, 1, 0), d.normalize()); E3.setFromQuaternion(Q); const e = [E3.x, E3.y, E3.z]; b.add(cyl(r, r, 1, s), c, (a.x + z.x) / 2, (a.y + z.y) / 2, (a.z + z.z) / 2, ...e, 1, l, 1); };

/* ---------- lettering ---------- */
const tex = (w, h, draw, k = 150) => { const c = document.createElement('canvas'); c.width = Math.round(w * k); c.height = Math.round(h * k); const x = c.getContext('2d'), t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; t.anisotropy = 8; t.redraw = () => { x.clearRect(0, 0, c.width, c.height); draw(x, c.width, c.height); t.needsUpdate = true; }; t.redraw(); return t; };
const font = (x, s, w = 900, wide = true) => { x.font = `${w} ${s}px Archivo, Arial`; x.fontStretch = wide ? 'expanded' : 'normal'; x.letterSpacing = wide ? `${-.02 * s}px` : '0px'; };
const wrap = (x, text, max) => { const out = []; let l = ''; for (const w of text.split(' ')) { const n = l ? l + ' ' + w : w; if (l && x.measureText(n).width > max) { out.push(l); l = w; } else l = n; } out.push(l); return out; };
const fit = (x, text, cx, cy, w, h, color, { lines = 2, weight = 900, align = 'center', lead = 1.02 } = {}) => { let s = h, rows; do { s *= .94; font(x, s, weight); rows = wrap(x, text, w); } while (s > 8 && (rows.length > lines || rows.length * s * lead > h || rows.some(r => x.measureText(r).width > w))); x.fillStyle = color; x.textAlign = align; x.textBaseline = 'middle'; rows.forEach((r, i) => x.fillText(r, cx, cy + (i - (rows.length - 1) / 2) * s * lead + s * .05)); return s; };
const panel = (w, h, draw, mat = ALWAYS, k) => { const m = new T.Mesh(new T.PlaneGeometry(w, h), paint(mat, { map: tex(w, h, draw, k), transparent: true, roughness: .7, polygonOffset: true, polygonOffsetFactor: -2 })); m.redraw = () => m.material.map.redraw(); return m; };

/* ---------- trades ---------- */
const KIND = {
  negozio: { wall: '#ff9d86', trim: '#fff4ee', aw: ['#ee2f1c', '#ffffff'], sign: ['#c81e0e', '#ffffff'], door: '#7a1409', name: ['La tua attività', 'Your business'] },
  bar: { wall: '#ffe08a', trim: '#fffaf0', aw: ['#0b7a57', '#ffffff'], sign: ['#075840', '#ffffff'], door: '#0b4a36' },
  ristorante: { wall: '#ff8a3c', trim: '#fff1df', aw: ['#b3131b', '#ffffff'], sign: ['#8c0c14', '#fff3d6'], door: '#5c1310' },
  bellezza: { wall: '#ff9fca', trim: '#ffffff', aw: ['#5a24d6', '#ffffff'], sign: ['#4518ac', '#ffffff'], door: '#32107f' },
  palestra: { wall: '#8fb4ff', trim: '#f3f7ff', aw: ['#141a2c', '#ffc917'], sign: ['#141a2c', '#ffc917'], door: '#141a2c' },
  casa: { wall: '#7fd6f5', trim: '#ffffff', aw: ['#1546e0', '#ffffff'], sign: ['#ffffff', '#1546e0'], door: '#1546e0' },
  artigiano: { wall: '#e27a4c', trim: '#ffeedd', aw: ['#12605f', '#ffe3b8'], sign: ['#0d4746', '#ffe3b8'], door: '#0d4746' },
  vuota: { wall: '#c9cdc4', trim: '#eef0ea', aw: ['#9aa093', '#e3e6de'], sign: ['#ffffff', '#c81e0e'], door: '#5d6470' },
  studio: { wall: '#f4f1ff', trim: '#ffffff', aw: ['#2436d9', '#dfe4ff'], sign: ['#1a27a8', '#ffffff'], door: '#1a27a8' }
};
const ROOF = {
  negozio(b) { b.add(soft(2.5, 2.7, 1.2, .1), '#ee2f1c', 0, 1.35, 0).add(box(2.52, .5, 1.22), '#ffffff', 0, 1.2, 0); for (const z of [-.42, .42]) b.add(ring(.62, .08, PI), '#ffffff', 0, 2.62, z); },
  bar(b) { b.add(lathe([[0, 0], [.75, 0], [.8, .1], [.95, .3], [1.32, 1.5], [1.36, 1.9], [1.26, 1.9], [1.18, 1.5], [0, 1.45]]), '#ffffff', 0, .22, 0).add(cyl(1.22, 1.22, .06, 36), '#5a2a12', 0, 1.95, 0).add(cyl(1.75, 1.4, .16, 36), '#0b7a57', 0, .16, 0).add(ring(.5, .14), '#ffffff', 1.5, 1.25, 0); for (const [x, y, s] of [[-.3, 2.7, .3], [.1, 3.15, .24], [-.15, 3.6, .17]]) b.add(ball(1), '#ffffff', x, y, 0, 0, 0, 0, s); },
  ristorante(b) { const c = [1.7, 0, .15]; b.add(cyl(1.75, 1.75, .26, 40), '#e8a04a', 0, 1.75, 0, PI / 2 - .16).add(cyl(1.52, 1.52, .3, 40), '#d8301e', 0, 1.75, .03, PI / 2 - .16); for (const [x, y, r] of [[-.6, .7, .36], [.55, .75, .32], [0, -.05, .4], [-.8, -.35, .3], [.75, -.4, .34], [.05, -.95, .3]]) b.add(cyl(1, 1, .08, 20), '#fff6df', x, 1.75 + y, .2 + y * .16, PI / 2 - .16, 0, 0, r, 1, r); for (const [x, y, a] of [[-.1, .55, .4], [.35, -.4, 2], [-.45, -.75, 1]]) b.add(ball(.2), '#1f8a3a', x, 1.75 + y, .27 + y * .16, 0, 0, a, 1.3, .7, .3); b.add(soft(1.5, .3, .9, .06), '#8c0c14', 0, .12, 0); },
  bellezza(b) { for (const s of [-1, 1]) { b.add(ring(.42, .13), '#5a24d6', s * .62, .62, 0).add(soft(.26, 2.7, .12, .05), '#eef0f6', -s * .22, 2.05, s * .07, 0, 0, s * .34); } b.add(cyl(.14, .14, .4, 16), '#ffc917', 0, 1.45, 0, PI / 2); },
  palestra(b) { b.add(cyl(.2, .2, 3.2, 20), '#dfe5f2', 0, 1.15, 0, 0, 0, PI / 2); for (const s of [-1, 1]) b.add(cyl(1.12, 1.12, .36, 32), '#ffc917', s * .95, 1.15, 0, 0, 0, PI / 2).add(cyl(.86, .86, .32, 32), '#141a2c', s * 1.32, 1.15, 0, 0, 0, PI / 2); },
  casa(b) { const n = 12; for (let i = 0; i < n; i++) b.add(once('um' + i, () => new T.ConeGeometry(1.95, 1, 2, 1, false, i / n * PI * 2, PI * 2 / n)), i % 2 ? '#ffffff' : '#ff4a2e', 0, 2.75, 0, .12, 0, -.14); b.add(cyl(.09, .09, 2.9, 12), '#ffffff', -.12, 1.45, 0, .12, 0, -.14).add(ball(.15), '#ffc917', .1, 3.32, .06).add(soft(1.9, .2, .8, .08), '#1546e0', .9, .35, .5, 0, .2, .1).add(soft(.9, .2, .8, .08), '#1546e0', 1.75, .75, .3, 0, .2, .9); },
  artigiano(b) { b.add(lathe([[0, 0], [.6, 0], [.72, .12], [1.18, .9], [1.2, 1.4], [.85, 2.05], [.46, 2.4], [.5, 2.75], [.68, 2.95], [.56, 2.95], [.36, 2.7], [0, 2.6]]), '#12605f', 0, 0, 0); for (const [y, r] of [[.95, 1.2], [1.3, 1.215], [1.65, 1.1]]) b.add(ring(r, .06), '#ffe3b8', 0, y, 0, PI / 2); for (const s of [-1, 1]) b.add(ring(.42, .09, PI), '#ffe3b8', s * .82, 2.12, 0, 0, 0, -s * PI / 2 + s * .4); },
  studio(b) { const a = -.6, at = (d, g, c) => b.add(g, c, Math.sin(-a) * d - .7, .45 + Math.cos(a) * d, 0, 0, 0, a); at(1.7, cyl(.34, .34, 2.4, 6), '#ffc917'); at(.28, cyl(.34, .08, .46, 6), '#ffe3b8'); at(.03, cyl(.1, .01, .14, 6), INK); at(3.05, cyl(.36, .36, .3, 20), '#dfe4ff'); at(3.35, cyl(.33, .33, .35, 20), '#ff6f91'); b.add(soft(2.6, .22, 1.3, .06), '#ffffff', 0, .12, 0); }
};
ROOF.vuota = b => { b.add(soft(3.4, 1.9, .2, .08), '#ffffff', 0, 1.75, 0).add(cyl(.07, .07, 1, 10), '#5d6470', -1.2, .5, 0).add(cyl(.07, .07, 1, 10), '#5d6470', 1.2, .5, 0); for (let i = 0; i < 3; i++) b.add(box(2.6 - i * .5, .2, .06), i ? '#9aa093' : '#c81e0e', 0, 2.3 - i * .5, .1); };
const GOODS = { vuota() {}, // what stands in the window
  negozio(b) { for (const [x, c] of [[-2.4, '#1546e0'], [-1.35, '#ffc917'], [-.3, '#0b7a57']]) b.add(soft(.62, .85, .28, .08), c, x, 1.75, -.5).add(box(.9, .2, .24), c, x, 2.05, -.5).add(cyl(.04, .04, .8, 8), '#ffffff', x, 1.05, -.5); b.add(cyl(.03, .03, 3.6, 8), INK, -1, 2.5, -.5, 0, 0, PI / 2); },
  bar(b) { for (let i = 0; i < 6; i++) b.add(cyl(.17, .12, .3, 14), pick(['#ffffff', '#ee2f1c', '#1546e0']), -2.55 + i * .58, .97, -.35); b.add(soft(1.5, .85, .5, .1), '#c9d2d8', -1.8, 2.05, -.8).add(box(3.6, .07, .6), '#5a2a12', -1, 1.6, -.7); for (let i = 0; i < 3; i++) b.add(cyl(.1, .1, .5, 10), pick(['#0b7a57', '#b3131b']), .1 + i * .3, 1.88, -.7); },
  ristorante(b) { for (const x of [-2.2, -.3]) b.add(cyl(.55, .55, .06, 24), '#ffffff', x, 1.25, -.5).add(cyl(.06, .06, .55, 8), INK, x, .95, -.5).add(cyl(.3, .3, .04, 20), '#d8301e', x, 1.3, -.5); for (const x of [-2.2, -1.25, -.3]) b.add(once('lampc', () => new T.ConeGeometry(.32, .32, 20, 1, true)), '#ffc917', x, 2.6, -.5); },
  bellezza(b) { for (const x of [-2.3, -1, .3]) b.add(cyl(.5, .5, .06, 28), '#e8f3ff', x, 2.1, -.85, PI / 2).add(ring(.5, .05), '#ffc917', x, 2.1, -.8).add(soft(.6, .7, .5, .12), '#5a24d6', x, 1.05, -.55); },
  palestra(b) { for (let i = 0; i < 3; i++) for (let j = 0; j < 2; j++) { const x = -2.3 + i * 1.3, y = 1.05 + j * .75; b.add(cyl(.05, .05, .8, 8), '#dfe5f2', x, y, -.5, 0, 0, PI / 2); for (const s of [-.33, .33]) b.add(cyl(.22, .22, .16, 18), ['#ee2f1c', '#ffc917'][j], x + s, y, -.5, 0, 0, PI / 2); } },
  casa(b) { b.add(soft(2.3, .4, .7, .1), '#ffffff', -1.2, 1, -.55).add(soft(.6, .25, .5, .1), '#ffc917', -2, 1.28, -.5).add(box(.16, 1.1, .7), '#5a2a12', -2.4, 1.3, -.55).add(cyl(.3, .3, .5, 16), '#ff4a2e', .4, .95, -.5); for (const a of [-.5, 0, .5]) b.add(ball(.2), '#1f8a3a', .4 + a * .5, 1.65, -.5, 0, 0, -a, .5, 2, .4); },
  artigiano(b) { for (const [i, c] of ['#12605f', '#ffe3b8', '#1546e0', '#ffc917', '#ffffff'].entries()) { const x = -2.5 + i * .72; b.add(lathe([[0, 0], [.16, 0], [.26, .3], [.1, .5], [.15, .6]]), c, x, .85, -.45).add(cyl(.22, .16, .16, 16), c, 3.6 - 6 + (4 - i) * .72 + -.1, 1.8, -.7); } b.add(box(3.6, .06, .5), '#7a4a2a', -1, 1.7, -.7); },
  studio(b) { b.add(box(3.6, .06, .5), '#1a27a8', -1, 1.75, -.7); for (let i = 0; i < 12; i++) b.add(box(.16, rnd(.45, .7), .34), pick(['#ee2f1c', '#ffc917', '#2436d9', '#0b7a57']), -2.6 + i * .27, 2.1, -.7); b.add(soft(1, .66, .06, .04), INK, -1.7, 1.25, -.4).add(ball(.24), '#ffc917', -.1, 1.35, -.45).add(cyl(.04, .04, .5, 8), INK, -.1, 1, -.45); }
};

const QR = '1111111001001100101111111|1000001000110001001000001|1011101010011010101011101|1011101011101110001011101|1011101011001010001011101|1000001010111011101000001|1111111010101010101111111|0000000010111001000000000|1011111001100000101111100|0011100100110100100100010|1000011001001111111101011|0001010110010101011110001|0101011000101011011010111|1100010000000000100101010|1001111101011001011111011|1011110001110010001110001|1010111010110001111110100|0000000010101111100011000|1111111000000110101010111|1000001011001100100011010|1011101010101011111110101|1011101010000000011011111|1011101011011001000001101|1000001001010011100111001|1111111010110000011111111'.split('|');
const code = (c, x, y, q) => { const s = q / QR.length; c.fillStyle = '#fff'; c.fillRect(x - s * 2, y - s * 2, q + s * 4, q + s * 4); c.fillStyle = INK; QR.forEach((r, j) => [...r].forEach((v, i) => +v && c.fillRect(Math.floor(x + i * s), Math.floor(y + j * s), Math.ceil(s), Math.ceil(s)))); };
const paper = (c, w, h) => { c.fillStyle = LIME; c.fillRect(0, 0, w, h); c.strokeStyle = INK; c.lineWidth = w * .03; c.strokeRect(0, 0, w, h); fit(c, ['Gioca', 'Play'][lang()], w / 2, h * .16, w * .84, h * .2, INK, { lines: 1 }); code(c, w * .19, h * .31, w * .62); font(c, h * .062, 700, false); c.textAlign = 'center'; c.fillStyle = INK; c.fillText(['20 secondi', '20 seconds'][lang()], w / 2, h * .9); };

/* ---------- a shop ---------- */
const shop = (x, kind, name) => { const S = { x, kind, name, w: wave(), on: 0, open: 0, shut: 0, g: new T.Group(), hop: 0 }; S.w.uO.value.set(x, 1.4, 1); S.g.position.x = x; scene.add(S.g);
  S.build = () => { for (const c of [...S.g.children]) { S.g.remove(c); c.traverse(m => { if (m.isMesh) { m.geometry.dispose(); m.material.map?.dispose(); m.material.dispose(); } }); }
    const K = KIND[S.kind], b = new Bake(), g = new Bake(), wall = K.wall, tr = K.trim;
    b.add(box(7, 7.1, 3.7), wall, 0, 3.55, -3.15).add(box(7, 3.8, 1.35), wall, 0, 5.2, -.66); // body, with the ground floor hollow
    b.add(box(.5, 3.4, 1.3), wall, -3.25, 1.7, -.65).add(box(.55, 3.4, 1.3), wall, 1.28, 1.7, -.65).add(box(.55, 3.4, 1.3), wall, 3.22, 1.7, -.65).add(box(4, .72, 1.2), tr, -1, .36, -.58);
    b.add(box(4, 2.6, .05), '#ffd98f', -1, 2, -1.24).add(box(4, .06, 1.1), '#8a5a34', -1, .75, -.65); GOODS[S.kind](b);
    b.add(box(1.45, 2.95, .1), K.door, 2.25, 1.48, -.62).add(box(1.0, 1.7, .04), '#dff4ff', 2.25, 1.9, -.55).add(ball(.08), '#ffc917', 1.72, 1.4, -.5).add(box(1.9, .12, .9), tr, 2.25, .06, .15);
    for (const [px, w] of [[-3.0, .08], [1.0, .08]]) b.add(box(w, 2.7, .1), K.door, px, 2, -.02);
    b.add(box(3.95, .08, .1), K.door, -1, .74, -.02).add(box(.06, 2.6, .08), K.door, -1, 2, -.02);
    g.add(soft(6.7, 1.06, .22, .08), K.sign[0], 0, 4.02, .13); // sign
    const n = 10, sw = 6.8 / n; for (let i = 0; i < n; i++) { const c = K.aw[i % 2], ax = -3.4 + sw * (i + .5); b.add(box(sw * .995, .07, 1.36), c, ax, 3.17, .66, .42).add(cyl(sw / 2, sw / 2, .06, 16), c, ax, 2.87, 1.28, PI / 2).add(box(sw * .995, .14, .06), c, ax, 2.92, 1.28); }
    for (const wx of [-2.3, 0, 2.3]) { b.add(box(1.16, 1.66, .1), tr, wx, 5.72, .02).add(box(.92, 1.42, .1), '#33556b', wx, 5.72, .05).add(box(.05, 1.42, .12), tr, wx, 5.72, .06).add(box(.92, .05, .12), tr, wx, 5.95, .06); for (const s of [-1, 1]) { b.add(box(.46, 1.5, .08), K.door, wx + s * .83, 5.72, .07); for (let i = 0; i < 6; i++) b.add(box(.36, .05, .04), tr, wx + s * .83, 5.17 + i * .22, .12); } b.add(box(1.0, .2, .3), '#c4623a', wx, 4.86, .2); for (let i = 0; i < 5; i++) b.add(ball(.15, 10), i % 2 ? '#1f8a3a' : K.aw[0], wx - .38 + i * .19, 5.02, .22 + (i % 2) * .06); }
    b.add(box(7.35, .24, 5.4), tr, 0, 7.12, -2.42).add(box(7.1, .26, 5.15), wall, 0, 7.36, -2.42).add(box(6.7, .02, 4.8), tr, 0, 7.5, -2.42);
    for (const px of [-3.65, 3.9]) { b.add(cyl(.34, .26, .55, 18), '#c4623a', px, .27, 1); for (const [dx, dy, s] of [[0, .95, .42], [.16, 1.35, .32], [-.1, 1.65, .22]]) b.add(ball(1, 12), '#1f8a3a', px + dx, dy, 1, 0, 0, 0, s); }
    b.mesh(paint(S.w), S.g); g.mesh(paint(S.w, {}, true), S.g);
    const glass = new T.Mesh(new T.PlaneGeometry(3.9, 2.55), new T.MeshPhysicalMaterial({ color: '#fff', roughness: .05, transparent: true, opacity: .13, envMapIntensity: 3 })); glass.position.set(-1, 2.02, -.03); S.g.add(glass);
    S.sign = panel(6.4, .9, (c, w, h) => fit(c, S.label(), w / 2, h / 2, w * .95, h * .86, K.sign[1]), S.w, 190); S.sign.position.set(0, 4.02, .245); S.g.add(S.sign);
    const sh = new Bake(); for (let i = 0; i < 13; i++) sh.add(cyl(.11, .11, 3.95, 8), i % 2 ? '#d5dbe0' : '#bcc5cc', -1, -.1 - i * .2, 0, 0, 0, PI / 2); S.roll = new T.Group(); S.roll.position.set(0, 3.3, .03); S.g.add(S.roll); sh.mesh(paint(S.w), S.roll);
    S.paper = panel(1.45, 1.95, paper, S.w, 200); S.paper.position.set(-2.1, 1.5, .17); S.g.add(S.paper);
    S.top = new T.Group(); S.top.position.set(0, 7.5, -1.7); S.g.add(S.top); const r = new Bake(); ROOF[S.kind](r); r.mesh(paint(S.w, {}, true), S.top); S.top.scale.setScalar(1.12);
  };
  S.label = () => Array.isArray(S.name) ? S.name[lang()] : S.name; S.build(); return S; };

let mine = { name: '', kind: 'negozio' }; if (window.MB_ME) mine = { ...mine, ...window.MB_ME }; else try { mine = { ...mine, ...JSON.parse(sessionStorage.getItem('mb') || '{}') }; } catch {}
if (!KIND[mine.kind]) mine.kind = 'negozio';
const YOURS = ['La tua attività', 'Your business'], myName = () => mine.name.trim() || YOURS[lang()];
const shops = [shop(0, mine.kind, YOURS), shop(GAP, 'bar', ['Bar della Piazza', 'Corner Bar']), shop(GAP * 2, 'bellezza', ['Forbici d’oro', 'Golden Scissors']), shop(GAP * 3, 'artigiano', ['Terra & Forno', 'Clay & Kiln']), shop(GAP * 4, 'ristorante', ['Pizzeria Marina', 'Marina Pizza']), shop(GAP * 5, 'vuota', ['Affittasi', 'To let'])];
const hero = shops[0]; hero.label = myName; hero.sign.redraw();

/* ---------- the town, the hill, the bay ---------- */
const END = GAP * 5.4;
{ const b = new Bake(), P = ['#ffd0a8', '#ffb199', '#fff0cf', '#f7a98c', '#ffe08a', '#f3c1d6', '#cfe6f2', '#ffffff'], D = ['#0b7a57', '#1546e0', '#7a4a2a', '#8c0c14', '#33556b'];
  const house = (x, z, w, h, base = 0) => { const c = pick(P), s = pick(D), d = 5; b.add(box(1, 1, 1), c, x, base + h / 2, z - d / 2, 0, 0, 0, w - .06, h, d);
    const cols = Math.max(2, Math.round(w / 1.7)), rows = Math.floor((h - 3.2) / 2.1); for (let r = 0; r < rows; r++) for (let i = 0; i < cols; i++) { const wx = x + (i - (cols - 1) / 2) * (w / cols), y = base + 4.5 + r * 2.1; b.add(box(.8, 1.3, .1), '#33556b', wx, y, z + .03); for (const k of [-1, 1]) b.add(box(.34, 1.36, .1), s, wx + k * .58, y, z + .07); if (rnd() < .22) { b.add(box(1.5, .1, .6), '#ffffff', wx, y - .75, z + .3); for (let q = 0; q < 6; q++) b.add(box(.05, .6, .05), '#33556b', wx - .65 + q * .26, y - .42, z + .56); b.add(box(1.5, .06, .07), '#33556b', wx, y - .1, z + .56); } }
    if (z > -3) { b.add(box(1.3, 2.7, .12), s, x - w * .22, 1.35, z + .03).add(box(1.5, 1.7, .12), '#33556b', x + w * .2, 1.7, z + .03); if (rnd() < .6) for (let i = 0; i < 4; i++) b.add(box(.45, .07, 1), i % 2 ? '#ffffff' : s, x + w * .2 - .68 + i * .45, 2.95, z + .45, .4); }
    if (rnd() < .55) { b.add(once('gable', () => { const q = new T.Shape(); q.moveTo(-.5, 0); q.lineTo(.5, 0); q.lineTo(0, 1); return new T.ExtrudeGeometry(q, { depth: 1, bevelEnabled: false }).rotateY(PI / 2).translate(-.5, 0, 0); }), '#d2683c', x, base + h, z - d / 2, 0, 0, 0, w + .3, 1.3, d + .6); } else b.add(box(1, 1, 1), '#ffffff', x, base + h + .1, z - d / 2, 0, 0, 0, w + .2, .22, d + .3); };
  for (let i = -3; i < 5; i++) { const w = (GAP - 7.6) / 4; for (let k = 0; k < 4; k++) house(i * GAP + 3.8 + w * (k + .5), 0, w, rnd(6, 9.4)); if (i < 0) house(i * GAP, 0, 7.6, rnd(6, 9)); }
  for (let x = GAP * 4 + 6.65; x < END - 3; x += x < 144 && x > 143 ? 12.75 : 5.7) house(x, 0, 5.7, rnd(6, 9));
  for (const [z, a, c, e] of [[-11, 9, 13, 0], [-20, 13, 17, 0], [-31, 18, 23, 0]]) for (let x = -72; x < END - 6 + z * .3; ) { const w = rnd(4.4, 7.2); house(x + w / 2, z, w, rnd(a, c), e); x += w; }
  for (const [x, z, h] of [[-9, -31, 31], [44, -31, 33], [98, -31, 30]]) { b.add(box(4, h, 4), '#fff0cf', x, h / 2, z - 2).add(box(4.6, .6, 4.6), '#ffffff', x, h, z - 2).add(cyl(1.6, 1.6, 2.6, 8), '#fff0cf', x, h + 1.5, z - 2).add(ball(1.8), '#0b7a57', x, h + 2.8, z - 2); }
  b.add(cyl(5, 5, 6, 28), '#fff0cf', 72, 24, -36).add(ball(5.2, 30), '#1f8a86', 72, 27, -36).add(cyl(.9, .9, 2, 12), '#ffffff', 72, 33, -36);
  const L = END + 110; b.add(box(L, 1, 4.4), '#f1e6d2', END - L / 2, -.5, 2.2).add(box(L, 1, 9), '#5d6470', END - L / 2, -.68, 8.6).add(box(L, 1, 130), '#f1e6d2', END - L / 2, -.5, 78).add(box(L, 1, 50), '#f1e6d2', END - L / 2, -.52, -25); // pavement, road, square
  for (let x = -60; x < END - 3; x += 3) b.add(box(1.5, .02, .16), '#ffffff', x, -.17, 8.6);
  for (let x = -45; x < END; x += GAP) for (const [px, pz] of [[x + 0, 4]]) { b.add(cyl(.07, .11, 4.6, 10), '#1c3b33', px, 2.3, pz).add(ball(.32), '#fff6cf', px, 4.8, pz).add(cyl(.24, .3, .3, 12), '#1c3b33', px, .15, pz); }
  const palm = (x, z, h, base = 0) => { for (let i = 0; i < 6; i++) b.add(cyl(.17, .22, h / 6 + .05, 9), '#a8703e', x + Math.sin(i * .28) * .5, base + h / 6 * (i + .5), z, 0, 0, -.09); const tx = x + .5; for (let i = 0; i < 9; i++) { const a = i / 9 * PI * 2; for (const [q, y, t] of [[.75, .16, -.1], [1.7, -.12, -.5]]) b.add(soft(1.15, .07, .42, .03), i % 2 ? '#1f8a3a' : '#2ba84a', tx + Math.cos(a) * q, base + h + y, z - Math.sin(a) * q, 0, a, t); } };
  for (const x of [-15, 15.4, 44, 74, 104, 131]) palm(x, 14.5, rnd(5, 6.4)); for (let i = 0; i < 4; i++) palm(END - 2.5, 16 - i * 7, 6 + i % 2);
  b.add(box(1.2, 1.2, 230), '#ffffff', END - .3, -.35, 28); for (let i = 0; i < 9; i++) b.add(cyl(.22, .28, .6, 12), '#1c3b33', END - .4, .5, 22 - i * 5);
  // far shore and lighthouse
  b.add(ball(1, 26), '#3f7f52', END + 62, -2, -62, 0, 0, 0, 34, 13, 14).add(ball(1, 26), '#4f9160', END + 22, -2, -74, 0, 0, 0, 30, 9, 12).add(soft(9, 2, 6, .5), '#d9c9a8', END + 38, .2, -24);
  for (let i = 0; i < 5; i++) b.add(cyl(1.25 - i * .13, 1.38 - i * .13, 2.2, 24), i % 2 ? '#ee2f1c' : '#ffffff', END + 38, 2.2 + i * 2.2, -24); b.add(cyl(1.1, 1.1, .3, 24), INK, END + 38, 12.3, -24).add(cyl(.55, .55, 1.2, 16), '#ffe08a', END + 38, 13, -24).add(once('lh', () => new T.ConeGeometry(.9, .8, 24)), '#ee2f1c', END + 38, 14, -24);
  b.mesh(paint(NEVER)); }
const sea0 = { value: 0 };
const sea = new T.Mesh(new T.PlaneGeometry(200, 300, 70, 100).rotateX(-PI / 2), (() => { const m = paint(NEVER, { vertexColors: false, color: '#1c5cff', flatShading: true }, true), f = m.onBeforeCompile; m.onBeforeCompile = s => { s.uniforms.uT = sea0; f(s); s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nuniform float uT;').replace('#include <begin_vertex>', '#include <begin_vertex>\ntransformed.y+=sin(position.x*.55+uT)*.16+sin(position.z*.7+position.x*.3-uT*1.3)*.16;'); }; m.customProgramCacheKey = () => 'sea'; return m; })());
sea.position.set(END + 100, -.9, 20); sea.receiveShadow = true; scene.add(sea);
const boats = [[12, 8, '#ee2f1c', 0], [24, -3, '#ffffff', 1], [19, -15, '#ffc917', 0], [44, -8, '#0b7a57', 1], [52, 10, '#ff6f91', 0]].map(([x, z, c, sail], i) => { const b = new Bake(), hull = once('hull', () => { const g = new T.SphereGeometry(1, 24, 12, 0, PI * 2, PI / 2, PI / 2); g.scale(2.6, 1, 1); return g; }); b.add(hull, c, 0, .7, 0).add(cyl(1, 1, .12, 24), '#ffffff', 0, .7, 0, 0, 0, 0, 2.66, 1, 1.06).add(cyl(1, 1, .1, 24), '#a8703e', 0, .74, 0, 0, 0, 0, 2.4, 1, .86);
  if (sail) { b.add(cyl(.07, .07, 6, 10), '#ffffff', 0, 3.6, 0); const s = new T.Shape(); s.moveTo(0, 0); s.lineTo(2.3, 0); s.quadraticCurveTo(1.4, 2.6, 0, 5); const q = new T.ExtrudeGeometry(s, { depth: .05, bevelEnabled: false }); b.add(q, '#ffffff', .15, 1.4, 0).add(q, c === '#ffffff' ? '#ee2f1c' : c, -.15, 1.4, 0, 0, PI, 0, .62, .85, 1); } else b.add(soft(1.1, .9, 1, .12), '#ffffff', -.7, 1.2, 0).add(box(1.12, .3, .7), '#33556b', -.68, 1.35, 0);
  const g = new T.Group(); b.mesh(paint(NEVER, {}, true), g); g.position.set(END + x, -.8, z); g.rotation.y = i * 1.3 + .4; scene.add(g); return g; });
const clouds = [...Array(9)].map((_, i) => { const b = new Bake(); for (let k = 0; k < 5; k++) b.add(ball(1, 16), '#ffffff', (k - 2) * 1.5, rnd(0, .8), rnd(-.5, .5), 0, 0, 0, rnd(1.1, 2)); const m = b.mesh(paint(NEVER, { roughness: 1 }), scene, false); m.receiveShadow = false; m.position.set(-45 + i * 27, 25 + (i % 3) * 5, -46); return m; });

/* ---------- the bicycle ---------- */
const bike = new T.Group(), on = o => paint(ALWAYS, {}, o); scene.add(bike);
const wheel = (r, x, z = 0) => { const g = new T.Group(), b = new Bake(); b.add(ring(r, .06), INK).add(cyl(.09, .09, .16, 14), '#dfe5f2', 0, 0, 0, PI / 2); for (let i = 0; i < 9; i++) b.add(box(.018, r * 2 - .05, .018), '#dfe5f2', 0, 0, 0, 0, 0, i / 9 * PI); b.mesh(on(true), g); g.position.set(x, r + .06, z); bike.add(g); g.r = r; return g; };
const wheels = [wheel(.62, 2.3), wheel(.62, .3), wheel(.42, -2.3, .62), wheel(.42, -2.3, -.62)], BB = V(1.12, .62, 0), HIP = V(.75, 1.62, 0);
{ const b = new Bake(), f = '#1546e0', R = (a, z, r = .055, c = f) => rod(b, c, r, V(...a), V(...z)), seat = [.66, 1.42, 0], bb = [1.12, .62, 0], hd = [2, 1.45, 0], rear = [.3, .68, 0], fr = [2.3, .68, 0];
  R(seat, bb); R(bb, hd); R([.72, 1.3, 0], hd); R(rear, bb); R(rear, [.72, 1.3, 0]); R(hd, fr); R(hd, [1.94, 1.72, 0]); R([1.94, 1.72, -.34], [1.94, 1.72, .34], .04, INK); b.add(soft(.5, .12, .28, .06), INK, .62, 1.5, 0); R(rear, [-1, .52, 0], .045, INK); R([-1, .52, 0], [-3.6, .52, 0], .06, INK); R([-2.3, .48, -.62], [-2.3, .48, .62], .05, INK);
  b.add(soft(3.3, 2.15, .22, .08), INK, -2.35, 1.78, 0); for (const x of [-3.4, -1.3]) R([x, .5, 0], [x, .8, 0], .05, INK);
  // rider
  b.add(soft(.62, .95, .6, .28), '#ff4a2e', .95, 2.05, 0, 0, 0, -.42).add(ball(.33), '#e9b48c', 1.35, 2.86, 0).add(once('cap', () => new T.SphereGeometry(.36, 24, 12, 0, PI * 2, 0, PI / 2)), LIME, 1.33, 2.92, 0, 0, 0, -.08).add(soft(.36, .06, .5, .03), LIME, 1.72, 2.9, 0, 0, 0, -.08); for (const z of [-.13, .13]) b.add(ball(.05, 10), INK, 1.65, 2.8, z); for (const z of [-.3, .3]) { R([1.18, 2.35, z], [1.6, 1.98, z], .09, '#ff4a2e'); R([1.6, 1.98, z], [1.92, 1.77, z], .07, '#e9b48c'); }
  b.mesh(on(true), bike); }
const ad = (c, w, h) => { c.fillStyle = LIME; c.fillRect(0, 0, w, h); const q = h * .56; code(c, w - q - h * .15, h * .15, q); fit(c, myName(), h * .1, h * .37, w - q - h * .42, h * .58, INK, { lines: 3, align: 'left' }); font(c, h * .115, 700, false); c.textAlign = 'left'; c.fillStyle = INK; c.fillText(['Inquadra e gioca', 'Scan and play'][lang()], h * .1, h * .86); };
const ads = [1, -1].map(s => { const m = panel(3.1, 1.95, ad, ALWAYS, 230); m.position.set(-2.35, 1.78, s * .125); if (s < 0) m.rotation.y = PI; bike.add(m); return m; });
const limb = (c, r) => { const b = new Bake(); b.add(cyl(r, r * .85, 1, 12), c); const m = b.mesh(on(false), bike); return m; }, legs = [1, -1].map(s => ({ s, a: limb('#25304a', .13), b: limb('#25304a', .1), f: (() => { const b = new Bake(); b.add(soft(.34, .14, .2, .06), '#ffffff'); return b.mesh(on(true), bike); })(), c: limb('#dfe5f2', .03) }));
const span = (m, a, z) => { const d = V().subVectors(z, a), l = d.length(); m.position.addVectors(a, z).multiplyScalar(.5); m.scale.y = l; m.quaternion.setFromUnitVectors(V(0, 1, 0), d.divideScalar(l)); };
let pedal = 0; const ride = () => { for (const L of legs) { const a = -pedal + (L.s > 0 ? 0 : PI), z = L.s * .17, p = V(BB.x + Math.cos(a) * .3, BB.y + Math.sin(a) * .3, z), h = V(HIP.x, HIP.y, z), an = p.clone().add(V(-.04, .1, 0)), d = an.distanceTo(h), u = .66, w = .66, k = Math.min(1, d / (u + w)), mid = h.clone().add(an).multiplyScalar(.5), o = Math.sqrt(Math.max(0, u * u - d * d / 4)) * (k < 1 ? 1 : 0), dir = V(-(an.y - h.y), an.x - h.x, 0).normalize(); if (dir.x < 0) dir.negate(); const kn = mid.addScaledVector(dir, o); span(L.a, h, kn); span(L.b, kn, an); L.f.position.copy(p).add(V(.05, .03, 0)); span(L.c, V(BB.x, BB.y, z * .8), p.clone().setZ(z * .8)); } };

/* ---------- what each service brings to its shop ---------- */
const slab = (w, h, d, c, parent, gloss = true, r = .16) => { const b = new Bake(); b.add(soft(w, h, d, r), c); return b.mesh(on(gloss), parent); };
const phone = new T.Group(); scene.add(phone); slab(3.1, 6.2, .3, INK, phone, true, .15);
const pics = {}, pic = kind => { if (pics[kind]) return pics[kind]; const i = new Image(); i.src = new URL(`./ar/${kind}.png`, import.meta.url).href; i.onload = () => screen.redraw(); return pics[kind] = i; };
const screen = panel(2.86, 5.94, (c, w, h) => { const en = lang(), i = pic(mine.kind); c.save(); c.beginPath(); c.roundRect(0, 0, w, h, w * .07); c.clip(); c.fillStyle = '#b9d9e8'; c.fillRect(0, 0, w, h); for (const [x, y, q, k] of [[0, .24, .3, '#d8cdbd'], [.28, .16, .3, '#c9b9a6'], [.56, .27, .22, '#e2d8c9'], [.76, .2, .26, '#cdbfae']]) { c.fillStyle = k; c.fillRect(w * x, h * y, w * q, h * .5); c.fillStyle = '#77838a'; for (let a = 0; a < 3; a++) for (let b = 0; b < 2; b++) c.fillRect(w * (x + .045 + b * q * .45), h * (y + .05 + a * .1), w * .055, h * .045); } c.fillStyle = '#a7a59f'; c.fillRect(0, h * .62, w, h * .38); c.fillStyle = '#8f8d88'; for (let a = 0; a < 5; a++) c.fillRect(0, h * (.66 + a * a * .018), w, h * .004);
  c.fillStyle = '#0003'; c.beginPath(); c.ellipse(w * .5, h * .7, w * .32, h * .028, 0, 0, 7); c.fill(); if (i.complete && i.naturalWidth) c.drawImage(i, w * .1, h * .7 - w * .77, w * .8, w * .8);
  c.strokeStyle = '#fff'; c.lineWidth = w * .014; for (const [x, y, dx, dy] of [[.08, .22, 1, 1], [.92, .22, -1, 1], [.08, .76, 1, -1], [.92, .76, -1, -1]]) { c.beginPath(); c.moveTo(w * (x + dx * .1), h * y); c.lineTo(w * x, h * y); c.lineTo(w * x, h * (y + dy * .05)); c.stroke(); }
  c.fillStyle = INK; c.beginPath(); c.roundRect(w * .1, h * .83, w * .8, h * .09, h * .016); c.fill(); fit(c, ['Fai una foto', 'Take a picture'][en], w / 2, h * .876, w * .7, h * .05, '#fff', { lines: 1, weight: 750 }); fit(c, myName(), w / 2, h * .09, w * .84, h * .08, INK, { lines: 1 }); c.restore(); }, ALWAYS, 200); screen.position.z = .16; phone.add(screen);

const say = (w, h, bg, fg, texts, tail) => { texts = [...texts]; const g = new T.Group(); slab(w, h, .24, bg, g, true, .12); if (tail) { const b = new Bake(); b.add(once('tail', () => new T.ConeGeometry(.3, .6, 4)), bg, tail * (w / 2 - .6), -h / 2 - .15, 0, 0, 0, PI + tail * .3); b.mesh(on(true), g); } const p = panel(w - .3, h - .16, (c, cw, ch) => fit(c, texts[lang()], cw / 2, ch / 2, cw * .95, ch * .9, fg, { weight: 750, lead: 1.15, lines: h > 1.3 ? 2 : 1 }), ALWAYS, 170); p.position.z = .125; g.add(p); g.redraw = p.redraw; g.texts = texts; scene.add(g); return g; };
const chat = [say(4.6, 1.15, '#ffffff', INK, ['C’è posto domani?', 'Any room tomorrow?'], -1), say(5.2, 1.5, '#5a24d6', '#ffffff', ['Sì, alle dieci e mezza. Ti segno?', 'Yes, half past ten. Shall I book you?'], 1), say(4.4, 1.15, '#ffffff', INK, ['Segnami.', 'Book me in.'], -1)];
const tale = say(5.4, 1.5, '#ffffff', INK, ['Ciao. Mi ha fatto Elena, a mano, martedì.', 'Hello. Elena made me, by hand, on Tuesday.'], -1);
const speech = say(5.6, 1.5, '#ffffff', INK, ['', ''], 1); speech.visible = false;
const closed = say(1.5, .7, INK, '#ffffff', ['Chiuso', 'Closed']);
const parcels = [...Array(6)].map((_, i) => { const b = new Bake(), s = [1, .8, .92][i % 3]; b.add(soft(1.15 * s, .85 * s, .95 * s, .05), '#d99a5b').add(box(.24, .86 * s, .96 * s), LIME).add(box(.4 * s, .3 * s, .01), '#ffffff', -.3 * s, 0, .48 * s); const m = b.mesh(on(false)); m.k = i / 6; return m; });
const rain = [...Array(7)].map((_, i) => { const g = new T.Group(), b = new Bake(); ROOF.bar(b); b.mesh(on(true), g); g.scale.setScalar(.42); g.k = i / 7; scene.add(g); return g; });
const board = new T.Group(); scene.add(board); slab(4.1, 3.0, .14, LIME, board, false, .05); const boardText = panel(3.9, 2.85, (c, w, h) => { code(c, w * .57, h * .14, h * .5); fit(c, ['Gioca qui.', 'Play here.'][lang()], w * .05, h * .39, w * .46, h * .52, INK, { lines: 2, align: 'left' }); fit(c, ['Lo sconto è qui accanto →', 'The discount is next door →'][lang()], w * .05, h * .84, w * .9, h * .15, INK, { lines: 1, align: 'left', weight: 750 }); }, ALWAYS, 190); boardText.position.z = .08; board.add(boardText);
const photos = [['#ffc917', 'ristorante'], ['#5a24d6', 'bar'], ['#ee2f1c', 'casa']].map(([bg, k]) => { const g = new T.Group(); slab(2.5, 2.9, .12, '#ffffff', g, false, .06); const b = new Bake(); b.add(box(2.15, 2.15, .04), bg, 0, .2, .06); b.mesh(on(false), g); const o = new Bake(), i = new T.Group(); ROOF[k](o); o.mesh(on(true), i); i.scale.set(.52, .52, .12); i.position.set(0, -.6, .12); g.add(i); scene.add(g); return g; });

/* ---------- light thrown on walls ---------- */
const beam = words => { const t = tex(7, 7.2, (c, w, h) => { c.fillStyle = '#000'; c.fillRect(0, 0, w, h); fit(c, words(), w / 2, h * .5, w * .88, h * .62, '#fff', { lines: 4 }); }, 90), u = { t: { value: 0 }, k: { value: 0 }, m: { value: t } };
  const m = new T.Mesh(new T.PlaneGeometry(7, 7.2), new T.ShaderMaterial({ uniforms: u, transparent: true, depthWrite: false, blending: T.AdditiveBlending, vertexShader: 'varying vec2 v;void main(){v=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: `varying vec2 v;uniform float t,k;uniform sampler2D m;
void main(){vec2 p=v-.5;float w=texture2D(m,v+vec2(sin(v.y*9.+t*1.4)*.006,0.)).r;float a=atan(p.y,p.x),d=length(p);float s=sin(d*26.-t*3.+sin(a*3.+t)*1.6),q=sin(p.x*13.+p.y*9.+t*1.7);
vec3 c=mix(vec3(.05,.12,.9),vec3(1.,.05,.42),smoothstep(-.3,.3,s));c=mix(c,vec3(.55,1.,.02),smoothstep(.55,.75,q));c=mix(c*.62,vec3(1.),w);float e=smoothstep(0.,.03,v.x)*smoothstep(1.,.97,v.x)*smoothstep(0.,.02,v.y)*smoothstep(1.,.98,v.y);gl_FragColor=vec4(c*e*k*step(v.y,k*1.05),1.);}` })); m.visible = false; m.renderOrder = 5; scene.add(m); return { m, u, redraw: t.redraw }; };
const beamHero = beam(myName), beamEmpty = beam(() => ['Stasera succede qui', 'It happens here tonight'][lang()]); beamHero.m.position.set(0, 3.65, 1.62); beamEmpty.m.position.set(GAP * 5, 3.65, 1.62);

/* ---------- one thing from the roof, in any size ---------- */
const thing = kind => { const g = new T.Group(), b = new Bake(); ROOF[kind](b); b.mesh(on(true), g); g.visible = false; scene.add(g); return g; };
let big = null, shower = [], bigKind = ''; const bring = () => { if (bigKind === mine.kind) return; bigKind = mine.kind; for (const g of [big, ...shower]) if (g) { scene.remove(g); g.children[0].geometry.dispose(); } big = thing(mine.kind); shower = [...Array(9)].map(() => thing(mine.kind)); };
const flyer = thing('ristorante');

/* ---------- the route ---------- */
const wide = () => innerWidth / innerHeight > 1;
// target x,y,z · height and width that must fit · yaw · pitch · shift right, up (part of the screen) · bicycle x
const ROUTE = [
  { t: [0, 4.9, 0], H: 15, W: 9.4, yaw: -.3, p: .05, sx: .21, sy: -.045, b: 9.5, m: { H: 24, W: 9.2, sy: -.075, yaw: -.22 } },
  { t: [.9, 5.1, 1], H: 13.4, W: 12, yaw: .32, p: .04, sx: .21, b: 13, m: { t: [1.4, 5.2, 1], H: 21 , W: 10} },
  { t: [GAP, 5.6, 0], H: 14.6, W: 10, yaw: -.28, p: .02, sx: -.21, b: GAP + 17 },
  { t: [GAP * 2 + .3, 4.9, 1], H: 13, W: 10.5, yaw: .25, p: .05, sx: .21, b: GAP * 2 + 10 },
  { t: [GAP * 3 + .6, 4.8, 1], H: 13.4, W: 12, yaw: -.2, p: .13, sx: -.2, b: GAP * 3 + 19 },
  { t: [GAP * 4, 5.1, 1], H: 13, W: 11, yaw: .3, p: .04, sx: .21, b: GAP * 4 + 12 },
  { t: [GAP * 5, 4.9, 1], H: 13, W: 11, yaw: -.26, p: .05, sx: -.2, b: GAP * 5 + 14 },
  { t: [GAP * 2.6, 3, -4], H: 50, W: 76, yaw: -.42, p: .36, sx: 0, sy: .07, b: GAP * 3.4, m: { t: [GAP * 3, 3, -4], H: 70, W: 36, sy: .16 } },
  { t: [END + 10, 4.2, -6], H: 24, W: 20, yaw: -.5, p: .13, sx: 0, sy: -.06, b: END - 3 },
  { t: [END + 30, 5.2, -14], H: 27, W: 18, yaw: -.25, p: .07, sx: 0, sy: -.05, b: END - 3 }
];
const secs = [...document.querySelectorAll('[data-s]')], fixed = document.body.dataset.fixed; let marks = [];
const measure = () => { marks = secs.map(e => { const r = e.getBoundingClientRect(); return { s: +e.dataset.s, y: r.top + scrollY + r.height / 2 }; }); };
const where = () => { if (fixed != null) return +fixed; const m = scrollY + innerHeight / 2; if (!marks.length || m <= marks[0].y) return marks[0]?.s ?? 0; for (let i = 0; i < marks.length - 1; i++) { const a = marks[i], z = marks[i + 1]; if (m < z.y) return lerp(a.s, z.s, smooth(((m - a.y) / (z.y - a.y) - .22) / .56)); } return marks.at(-1).s; };
const P = i => { const r = ROUTE[i]; return wide() ? { sy: 0, ...r } : { ...r, sx: 0, sy: .165, ...(r.m || {}), H: r.m?.H || r.H * 1.68 }; };
const pose = t => { const i = Math.min(Math.floor(t), ROUTE.length - 2), k = t - i, a = P(i), b = P(i + 1), o = {}; for (const f of ['yaw', 'p', 'sx', 'sy', 'b']) o[f] = lerp(a[f] || 0, b[f] || 0, k); const asp = innerWidth / innerHeight, T2 = 2 * Math.tan(FOV * PI / 360), D = q => Math.max(q.H / T2, q.W / (T2 * asp * (wide() ? .5 : .96))); o.d = lerp(D(a), D(b), k); if (!wide() && t < 5.5) o.b += 4; o.t = [0, 1, 2].map(j => lerp(a.t[j], b.t[j], k)); return o; };

let W = 0, H = 0, ratio = Math.min(devicePixelRatio, 2); const size = () => { const w = innerWidth, h = canvas.clientHeight || innerHeight; if (w !== W || Math.abs(h - H) > 1) { W = w; H = h; renderer.setPixelRatio(ratio); renderer.setSize(W, H, false); cam.aspect = W / H; } measure(); };
addEventListener('resize', size); new ResizeObserver(measure).observe(document.body); size();
const mouse = { x: 0, y: 0, sx: 0, sy: 0 }; addEventListener('pointermove', e => { if (e.pointerType === 'mouse') { mouse.x = e.clientX / W - .5; mouse.y = e.clientY / H - .5; } }, { passive: true });

/* ---------- touching the town ---------- */
const ray = new T.Raycaster(); let drop = 0; const drops = [];
addEventListener('click', e => { if (e.target.closest('a,button,input,textarea,select,label,summary,.sheet,.solid,header,footer')) return; if (play.hold || getSelection()?.toString()) return; ray.setFromCamera(new T.Vector2(e.clientX / W * 2 - 1, 1 - e.clientY / H * 2), cam); const h = ray.intersectObjects(scene.children, true).find(q => q.object.visible && !q.object.material.transparent); if (!h) return;
  for (const s of shops) if (h.object.parent === s.g || h.object.parent?.parent === s.g) s.hop = 1; const v = G.uS.value[1 + drop++ % (SPL - 1)]; v.set(h.point.x, h.point.y, h.point.z, 0); drops.push({ v, to: 5.5, r: 0 }); });

/* ---------- the game: things fall from the roof, twenty seconds, one basket; every catch paints more of the town ---------- */
const FZ = 3.7, play = { on: false, k: 0, left: 0, score: 0, x: 0, tx: 0, next: 0, n: 0, key: 0, items: [], glow: 0, hold: false };
const basket = new T.Group(); basket.visible = false; basket.position.set(0, 0, FZ); scene.add(basket);
play.start = () => { act1.type = ''; play.stop(); const K = KIND[mine.kind], b = new Bake(); b.add(soft(2.3, .16, 1.5, .06), INK, 0, .1, 0); for (const z of [-.72, .72]) b.add(soft(2.5, .95, .13, .05), K.aw[0], 0, .6, z).add(box(2.52, .16, .15), '#ffffff', 0, .72, z); for (const x of [-1.2, 1.2]) b.add(soft(.13, .95, 1.5, .05), K.aw[0], x, .6, 0); b.mesh(on(true), basket);
  const p = new Bake(); ROOF[mine.kind](p); const proto = p.mesh(on(true), new T.Group()); proto.geometry.computeBoundingBox(); const c = proto.geometry.boundingBox.getCenter(V()), z = proto.geometry.boundingBox.getSize(V()); proto.geometry.translate(-c.x, -c.y, -c.z); const size = 1.35 / Math.max(z.x, z.y), gold = new T.MeshPhysicalMaterial({ color: '#ffc917', roughness: .2, metalness: .35, clearcoat: 1 });
  play.items = [...Array(16)].map(() => { const m = new T.Mesh(proto.geometry, proto.material); m.castShadow = true; m.visible = false; m.scale.setScalar(size); scene.add(m); return { m, live: 0, plain: proto.material, gold }; }); Object.assign(play, { on: true, hold: true, left: 20, score: 0, next: .9, n: 0, x: 0, tx: 0, size }); basket.visible = true; scrollTo({ top: 0, behavior: 'instant' }); };
play.stop = () => { for (const i of play.items) scene.remove(i.m); play.items[0]?.m.geometry.dispose(); play.items = []; for (const c of [...basket.children]) { basket.remove(c); c.geometry.dispose(); } basket.visible = false; play.on = play.hold = false; };
play.step = dt => { play.k = ease(play.k, play.hold ? 1 : 0, dt, 4); play.glow = ease(play.glow, play.hold ? 7 + play.score * 1.7 : 0, dt, 3); G.uS.value[0].set(0, 3, 2, play.glow < .1 ? -3 : play.glow); if (!play.hold) return; if (play.key) play.tx = clamp(play.tx + play.key * dt * 11, -4, 4); play.x = lerp(play.x, play.tx, 1 - Math.exp(-dt * 18)); basket.position.x = play.x; basket.rotation.z = clamp((play.x - play.tx) * .09, -.25, .25); basket.scale.y = ease(basket.scale.y, 1, dt, 9);
  if (play.on) { play.left -= dt; play.next -= dt; const hard = 1 - play.left / 20; if (play.next <= 0 && play.left > 1.3) { const i = play.items.find(q => !q.live); if (i) { const g = ++play.n % 7 === 0; Object.assign(i, { live: 1, x: (Math.random() - .5) * 7.4, y: 12.6, v: 4.4 + hard * 3.6 + (g ? 1.4 : 0), g, w: Math.random() * 4 - 2, s: 1 }); i.m.material = g ? i.gold : i.plain; i.m.visible = true; } play.next = lerp(.78, .4, hard); } if (play.left <= 0) { play.on = false; play.left = 0; dispatchEvent(new CustomEvent('mb-end', { detail: play.score })); } }
  for (const i of play.items) { if (!i.live) continue; if (i.live === 1) { i.y -= i.v * dt; if (i.y < 1.15 && i.y > .35 && Math.abs(i.x - play.x) < 1.35) { i.live = 3; play.score += i.g ? 3 : 1; basket.scale.y = .72; hero.hop = Math.max(hero.hop, .3); navigator.vibrate?.(12); dispatchEvent(new CustomEvent('mb-catch', { detail: play.score })); } else if (i.y < .35) { i.live = 2; i.v = -4; } } else if (i.live === 2) { i.v += 15 * dt; i.y -= i.v * dt; i.s -= dt * 1.8; } else { i.x = lerp(i.x, play.x, .3); i.y = lerp(i.y, .7, .25); i.s -= dt * 5; } if (i.s <= .02) { i.live = 0; i.m.visible = false; continue; } i.m.position.set(i.x, i.y, FZ); i.m.rotation.set(0, i.w * i.y * .35, i.w * .12 * Math.sin(i.y)); i.m.scale.setScalar(play.size * i.s * (i.g ? 1.15 : 1)); }
  dispatchEvent(new CustomEvent('mb-tick', { detail: play.left })); };
const aim = e => { if (!play.hold) return; ray.setFromCamera(new T.Vector2(e.clientX / W * 2 - 1, 1 - e.clientY / H * 2), cam); const d = ray.ray, u = (FZ - d.origin.z) / d.direction.z; play.tx = clamp(d.origin.x + d.direction.x * u, -4, 4); };
addEventListener('pointermove', aim, { passive: true }); addEventListener('pointerdown', aim, { passive: true }); for (const [ev, v] of [['keydown', 1], ['keyup', 0]]) addEventListener(ev, e => { const d = { ArrowLeft: -1, ArrowRight: 1 }[e.key]; if (d && play.hold) { play.key = v ? d : 0; e.preventDefault(); } });

/* ---------- stunts: what an idea looks like in front of the visitor's shop ---------- */
const act1 = { type: document.body.dataset.stunt || '', k: {}, dark: 0, t: 0 }, K1 = (n, dt) => act1.k[n] = ease(act1.k[n] || 0, act1.type === n && !play.hold ? 1 : 0, dt, 3);
const perform = (dt, f) => { act1.t += dt; if (act1.type) bring(); const ar = K1('ar', dt), rainK = K1('gioco', dt), vo = K1('voce', dt), ob = K1('oggetti', dt), fi = K1('film', dt), lu = K1('luce', dt), ci = K1('citta', dt), dark = Math.max(lu, act[6]);
  act1.dark = dark; sun.intensity = lerp(2.2, .16, dark); hemi.intensity = lerp(1.25, .3, dark); scene.environmentIntensity = lerp(.42, .1, dark); LIMEC.lerpColors(DAY, CAMO, dark); root.classList.toggle('night', dark > .5);
  for (const [b, k] of [[beamHero, lu], [beamEmpty, act[6]]]) { b.m.visible = k > .02; b.u.t.value = f; b.u.k.value = k; }
  if (big) { big.visible = ar + fi > .02; const s = ar > fi ? 1.75 * pop(ar) : 1.35 * fi * smooth(((act1.t * .11 + .12) % 1) * 9) * smooth((1 - (act1.t * .11 + .12) % 1) * 9); if (ar > fi) { big.position.set(wide() ? -2.6 : -1.2, .02, 6.2); big.rotation.set(0, .3 + Math.sin(f * .7) * .25, 0); } else { const u = (act1.t * .11 + .12) % 1; big.position.set(wide() ? lerp(-5.5, 12, u) : lerp(-9, 9, u), 6.2 + Math.sin(u * PI) * 3.4, 4 - u * 2); big.rotation.set(Math.sin(f) * .2, f * .7, Math.sin(f * .8) * .35); } big.scale.setScalar(Math.max(1e-4, s)); }
  shower.forEach((g, i) => { const u = (i / 9 + f * .22) % 1; g.visible = rainK > .05; g.position.set(-3.8 + (i * 3.1) % 7.8, 12.8 - u * 12.4, 2.4 + (i % 3) * .7); g.rotation.set(Math.sin(i + f) * .5, f + i, Math.sin(f * 1.3 + i * 2) * .5); g.scale.setScalar(.44 * rainK * smooth(u * 8) * smooth((1 - u) * 9) + 1e-4); });
  speech.visible = vo > .02; speech.scale.setScalar(pop(vo) * (wide() ? 1 : .92)); speech.position.set(wide() ? -1.2 : 0, 8.4 + Math.sin(f) * .06, 2.4); speech.rotation.y = -.12; hero.talk = vo > .3 ? .5 + .5 * Math.sin(f * 11) * Math.sin(f * 3.1) : 0; shops[2].talk = act[3] > .5 ? .45 + .45 * Math.sin(f * 10) * Math.sin(f * 2.7) : 0;
  if (ob > .02 || act1.ob) { act1.ob = ob > .02; parcels.forEach((p, i) => { const u = (p.k + f * .16) % 1; p.visible = act1.ob; p.position.set(2.2 + Math.sin(i * 2.4) * 3.4 * u, .8 + Math.sin(u * PI) * 5.2, .6 + u * 5); p.rotation.set(u * 5, u * 4 + i, 0); p.scale.setScalar(1.15 * ob * smooth(u * 7) * smooth((1 - u) * 7) + 1e-4); }); }
  if (ci > .02) { G.uS.value[0].w = Math.max(G.uS.value[0].w, ci * 26); } };

/* ---------- the page talks to the town ---------- */
let swap = 0, pendingKind = null; const repaint = () => { beamHero.redraw(); hero.sign.redraw(); ads.forEach(a => a.redraw()); screen.redraw(); };
window.MB = {
  stunt(type, words) { act1.type = type || ''; act1.t = 0; if (words) { speech.texts.splice(0, 2, words, words); speech.redraw(); } if (type) bring(); hero.hop = 1; }, parts(kind) { const b = new Bake(); ROOF[kind](b); return { p: b.p, n: b.n, c: b.c }; },
  name(n) { mine.name = n; repaint(); hero.hop = Math.max(hero.hop, .35); }, kind(k) { if (!KIND[k] || k === mine.kind) return; mine.kind = k; pendingKind = k; swap = 1; screen.redraw(); },
  lang() { for (const s of shops) s.sign.redraw(); repaint(); shops.forEach(q => q.paper.redraw()); boardText.redraw(); tale.redraw(); beamEmpty.redraw(); chat.forEach(c => c.redraw()); closed.redraw(); }, renderer, scene, cam, play: play.start, stop: play.stop, state: play, at: () => T0, skip(t) { for (let i = 0; i < t * 30; i++) step(1 / 30); } // skip: jump ahead, for screenshots
};
const FIX = document.body.dataset.paint; // 404: nothing gets painted
let T0 = where(), clock = 0, last = 0, act = ROUTE.map(() => 0), bx = -16, glob = 0, slow = 0, frames = 0; const ease = (a, b, dt, s) => still ? b : lerp(a, b, 1 - Math.exp(-dt * s)), pop = k => { k = clamp(k); return k === 0 ? 1e-4 : 1 + 2.2 * (k - 1) ** 3 + 1.2 * (k - 1) ** 2; };
const step = dt => {
  clock += dt; const goal = where(); T0 = Math.abs(goal - T0) > 2.5 && still ? goal : ease(T0, goal, dt, 5); act = act.map((a, i) => ease(a, Math.abs(T0 - i) < .5 ? 1 : 0, dt, 3.2));
  const o = pose(T0); if (play.k > .002) { const q = wide() ? { t: [0, 5.4, 1], d: Math.max(14.6 / .5735, 10 / (.5735 * W / H)), sy: 0 } : { t: [0, 5.7, 1], d: Math.max(17.5 / .5735, 9.5 / (.5735 * W / H)), sy: -.03 }, k = smooth(play.k); o.t = o.t.map((v, i) => lerp(v, q.t[i], k)); o.d = lerp(o.d, q.d, k); o.sy = lerp(o.sy, q.sy, k); o.sx = lerp(o.sx, 0, k); o.yaw = lerp(o.yaw, 0, k); o.p = lerp(o.p, .03, k); mouse.x *= 1 - k; mouse.y *= 1 - k; } if (T0 < .5) { if (!wide() && act1.type && !play.hold) act1.up = ease(act1.up || 0, 1, dt, 3); else act1.up = ease(act1.up || 0, 0, dt, 3); o.sy = lerp(o.sy, .2, act1.up); o.d *= 1 + act1.up * .16; const q = Math.max(act1.k.ar || 0, act1.k.film || 0, act1.k.voce || 0, act1.k.gioco || 0); o.d *= 1 + q * .1; } mouse.sx = ease(mouse.sx, mouse.x, dt, 3); mouse.sy = ease(mouse.sy, mouse.y, dt, 3); const yaw = o.yaw - mouse.sx * .16, pit = o.p + mouse.sy * .05, tg = V(...o.t);
  cam.position.set(tg.x + Math.sin(yaw) * Math.cos(pit) * o.d, tg.y + Math.sin(pit) * o.d, tg.z + Math.cos(yaw) * Math.cos(pit) * o.d); cam.lookAt(tg); cam.setViewOffset(W, H, -o.sx * W, o.sy * H, W, H); cam.far = o.d + 170; cam.updateProjectionMatrix(); scene.fog.near = o.d + 8; scene.fog.far = o.d + 95;
  sun.target.position.copy(tg); sun.position.set(tg.x - 17, tg.y + 30, tg.z + 26); const sc = clamp(o.d * .62, 16, 62); if (Math.abs(sc - sun.shadow.camera.right) > 1.5) { Object.assign(sun.shadow.camera, { left: -sc, right: sc, top: sc, bottom: -sc }); sun.shadow.camera.updateProjectionMatrix(); }
  // shops take colour as the bicycle arrives
  shops.forEach((s, i) => { const st = i === 0 ? 0 : i + 1,  want = FIX === 'none' ? 0 : i === 0 ? 1 : T0 > st - .42 ? 1 : 0; if (i === 0 && swap) { if (s.on < .03) { s.kind = pendingKind; s.build(); s.open = 0; swap = 0; } s.on = still ? 0 : Math.max(0, s.on - dt * 3.4); } else s.on = still ? want : clamp(s.on + (want ? dt * .75 : -dt * 1.6)); s.w.uR.value = s.on <= 0 ? -3 : smooth(s.on) * 15 - .4; const up = i === 2 || i === 5 ? 0 : s.on > .3 ? 1 : 0; s.open = ease(s.open, up, dt, 4); s.roll.scale.y = s.talk ? lerp(1, .12, s.talk) : lerp(1, .06, s.open); s.hop = ease(s.hop, 0, dt, 3); const j = s.hop * Math.sin(s.hop * 14) * .22; s.top.scale.set(1.12 * (1 - j), 1.12 * (1 + j), 1.12 * (1 - j)); s.top.rotation.y = Math.sin(clock * .7 + i) * .16 + s.hop * 2; });
  for (const d of drops) { d.r = ease(d.r, d.to, dt, 2.6); d.v.w = d.r; }
  const gw = fixed != null ? (+fixed >= 7 ? 1 : 0) : smooth((T0 - 6.25) / .75); glob = still ? gw : ease(glob, gw, dt, 2.2); G.uGO.value.set(GAP * 3, 0, 4); G.uG.value = glob < .004 ? -3 : glob * glob * 330; sky.lerpColors(DAY, SKY2, smooth((glob - .25) * 1.5)).lerp(NIGHT, act1.dark); scene.fog.color.copy(sky);
  // bicycle
  const nb = ease(bx, o.b, dt, 1.9), v = nb - bx; bx = nb; const rest = Math.abs(v) < .004; bike.position.set(bx, 0, 6.6); bike.rotation.z = 0; wheels.forEach(w => w.rotation.z -= v / w.r); pedal += v * .75; ride(); bike.position.y = rest ? 0 : Math.abs(Math.sin(bx * 1.7)) * .03 - .16; if (rest) bike.position.y = -.16;
  // extras
  const f = still ? 0 : clock, one = fixed != null ? +fixed : null, k1 = pop(act[1] * 1.15); phone.visible = act[1] > .01; phone.position.set(wide() ? 5.0 : 3.1, lerp(-7, 3.35, clamp(k1, 0, 1.1)) + Math.sin(f * 1.3) * .07, wide() ? 3.4 : 4.6); phone.rotation.set(-.03, .16 + Math.sin(f * .6) * .07, -.03);
  const k2 = act[2]; rain.forEach((g, i) => { const u = (g.k + f * .2) % 1; g.visible = k2 > .05; g.position.set(GAP - 3 + (i * 2.7) % 6.4, 12.5 - u * 12, 2.6 + (i % 3) * .5); g.rotation.set(Math.sin(i + f) * .5, f + i, Math.sin(f * 1.3 + i * 2) * .5); g.scale.setScalar(.42 * k2 * smooth(u * 8) * smooth((1 - u) * 9) + 1e-4); });
  const k3 = act[3]; chat.forEach((c, i) => { c.visible = k3 > .01; c.scale.setScalar(pop(k3 * 3.4 - .5 - i * .85)); c.position.set(GAP * 2 + [-1.1, 1.5, -1.2][i], [8.6, 6.75, 5.0][i] + Math.sin(f + i) * .06, 3.1 + i * .25); c.rotation.y = .14; }); closed.visible = k3 > .01; closed.position.set(GAP * 2 + 2.25, 1.9, .25); closed.rotation.z = Math.sin(f * 1.4) * .05; closed.scale.setScalar(.8);
  const k4 = act[4]; parcels.forEach((p, i) => { const u = (p.k + f * .16) % 1; p.visible = k4 > .3; p.position.set(GAP * 3 + 2.2 + Math.sin(i * 2.4) * 3.2 * u, .8 + Math.sin(u * PI) * 5.2, .6 + u * 5); p.rotation.set(u * 5, u * 4 + i, 0); p.scale.setScalar(clamp((k4 - .3) * 2) * smooth(u * 7) * smooth((1 - u) * 7) + 1e-4); });
  tale.visible = k4 > .01; tale.scale.setScalar(pop(k4 * 2 - .7)); tale.position.set(GAP * 3 + (wide() ? 1.4 : .4), 7.2 + Math.sin(f) * .06, 3.2); tale.rotation.y = -.12;
  const k5 = act[5]; flyer.visible = k5 > .02; { const u = (f * .1) % 1; flyer.position.set(GAP * 4 + lerp(17, -17, u), 6.5 + Math.sin(u * PI) * 3.2, 3.5); flyer.rotation.set(Math.sin(f) * .2, -f * .6, Math.sin(f * .8) * .3); flyer.scale.setScalar(1.25 * k5 + 1e-4); } photos.forEach((g, i) => { g.visible = k5 > .01; g.scale.setScalar(pop(k5 * 2.4 - .5 - i * .4)); g.position.set(GAP * 4 + [-3.1, -.3, 2.6][i], [2.3, 1.75, 6.5][i] + Math.sin(f * 1.1 + i * 2) * .12, 3.6 + i * .3); g.rotation.set(0, .15, [.13, -.08, .1][i]); });
  board.visible = shops[5].on > .02 && act[6] < .5; board.position.set(GAP * 5 - 1, 1.42, .34); board.scale.setScalar(.86 * pop(shops[5].on * 2 - .6)); shops[5].paper.visible = false; hero.paper.visible = !mine.screen; play.step(dt); perform(dt, f);
  sea0.value = f * 1.1; boats.forEach((b, i) => { b.position.y = -.75 + Math.sin(f * 1.1 + i * 2) * .14; b.rotation.z = Math.sin(f * .9 + i) * .05; b.rotation.x = Math.cos(f * .8 + i) * .05; }); clouds.forEach((c, i) => c.position.x = -45 + i * 27 + Math.sin(f * .05 + i) * 5);
};
let covered = false; const solids = [...document.querySelectorAll('.solid')];
const frame = now => { requestAnimationFrame(frame); if (document.hidden) { last = now; return; } if (canvas.dataset.off) return; const raw = (now - last) / 1000, dt = Math.min(.05, raw); last = now;
  if (++frames > 40 && raw < .4) { slow = lerp(slow, raw, .05); if (slow > .03 && ratio > .9 && frames % 45 === 0) { ratio = Math.max(.85, ratio * .82); renderer.setPixelRatio(ratio); renderer.setSize(W, H, false); } }
  if (frames % 12 === 0) covered = !play.hold && solids.some(e => { const r = e.getBoundingClientRect(); return r.top <= 0 && r.bottom >= innerHeight; }); if (covered) return;
  step(dt);
  renderer.render(scene, cam); if (frames === 3) { root.classList.add('gl'); dispatchEvent(new Event('mb-ready')); } };
requestAnimationFrame(t => { last = t; frame(t); });
