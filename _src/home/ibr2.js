window.Hall = { set(b, q) { begun = b; power = q; }, person: r => faces[r], talk(r) { talkTo = r; if (r) { facing = r; tend(); } }, jump() { u = want(); uv = 0; begun = 9; power = 1; for (let i = 0; i < 60; i++) fly(); step(1); step(1); }, measure, at: () => u, pose, K, coarsen, toF, toU, loaded, awake: () => { const i = near(); return !!(seq[i].tex && (seq[i + 1]?.tex ?? true)); } };
addEventListener('mb-lang', () => { for (const s of [tablet, totem, bench, home, board, label, desk, dir, ...art, ...labels]) s.s = ''; first4(); }); await document.fonts.load('600 40px Archivo').catch(() => {}); first4(); size(); new ResizeObserver(size).observe(canvas); addEventListener('load', measure); u = want(); cover(frameOf()); new ResizeObserver(measure).observe(document.body);
const bar = $('#load i'), tell = () => { const k = loaded(); if (bar) bar.style.transform = `scaleX(${k})`; dispatchEvent(new CustomEvent('mb-load', { detail: k * .99 })); };
if (root.classList.contains('no3d')) throw new Error('late');
// the text follows the scroll from here on, whatever the network does
fly(); root.classList.add('run'); requestAnimationFrame(t => { before = t; frame(t); });
const show = () => requestAnimationFrame(() => requestAnimationFrame(() => root.classList.add('live')));
if (u < -.97) await shoot().then(show); else { shoot().catch(() => {}); await Promise.all(seq.slice(near(), near() + 2).map(async f => { await pack(f); await wake(f); })); show(); }
if (!PH.set) await shoot();
// the chair of the configurator is the only real object: it turns on its screen
(async () => { for (const [n, k] of [['5-chairwood', 'wood'], ['5-chairseat', 'seat']]) { const [g, t] = await Promise.all([again(() => mesh(n)), again(() => get(`hall/${n}${lite}.webp`, 'blob')).then(toTex)]); g.translate(1.95, -.22, 62 + 6.3); t.colorSpace = T.SRGBColorSpace; const m = tint[k]; m.map = t; m.side = T.DoubleSide; m.needsUpdate = true; chair.add(new T.Mesh(g, m)); } chairS.add(chair); })().catch(e => console.warn(e));
// pictures arrive in walking order, four at a time, always starting from where the visitor is going
let lost = 0, teams = 0; const dist = f => { const k = (f.u ?? ROOMS.indexOf(f.who) + .5) - want(); return k < -.2 ? 4 - k : Math.abs(k) + (f.u == null ? .6 : 0); }, pulling = new Set();
const haul = () => { for (let n = teams; n < 4; n++) { teams++; (async () => { for (;;) { const l = FR.filter(f => !f.raw && !pulling.has(f.pk[0])); if (!l.length || lost > 6) break; const f = l.reduce((a, b) => dist(b) < dist(a) ? b : a); pulling.add(f.pk[0]); const o = FR.filter(q => q.pk[0] === f.pk[0]); try { await pack(f); await Promise.all(o.map(pack)); } catch (e) { console.warn(e); lost++; } pulling.delete(f.pk[0]); lastI = -1; tell(); } teams--; })(); } }; window.Hall.haul = haul; haul();
await new Promise((k, no) => { const f = () => loaded() > .999 ? k() : lost > 6 ? no(new Error('pictures')) : setTimeout(f, 80); f(); });
root.classList.add('all'); await new Promise(k => { const f = () => power > .985 || u > -.6 || document.hidden ? k() : setTimeout(f, 60); f(); }); root.classList.add('loaded'); dispatchEvent(new Event('hall-ready'));
