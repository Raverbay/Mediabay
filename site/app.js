// Language, menu, the visitor's name and trade, and the request message. Nothing typed here leaves the browser until the visitor sends it.
(() => {
  const $ = (q, r = document) => r.querySelector(q), $$ = (q, r = document) => [...r.querySelectorAll(q)], root = document.documentElement;
  const get = (s, k) => { try { return s.getItem(k); } catch { return null; } }, put = (s, k, v) => { try { s.setItem(k, v); } catch {} };
  let lang = get(localStorage, 'mediabay-lang') || (/^it/i.test(navigator.language) ? 'it' : 'en'); const q = new URLSearchParams(location.search); if (['it', 'en'].includes(q.get('lang'))) lang = q.get('lang');
  const speak = l => { lang = l; root.lang = l; $$('[data-en]').forEach(e => { e._it ??= e.innerHTML; e.innerHTML = l === 'en' ? e.dataset.en : e._it; }); $$('[data-en-ph]').forEach(e => { e._ph ??= e.placeholder; e.placeholder = l === 'en' ? e.dataset.enPh : e._ph; }); $$('.lang i').forEach(i => i.textContent.toLowerCase() === l ? i.setAttribute('aria-current', 'true') : i.removeAttribute('aria-current')); window.MB?.lang(); };
  speak(lang); $('.lang').onclick = () => { speak(lang === 'it' ? 'en' : 'it'); put(localStorage, 'mediabay-lang', lang); };
  addEventListener('mb-ready', () => window.MB.lang(), { once: true });

  const head = $('header'), nav = $('header nav'), menu = $('#menu'), roll = () => head.classList.toggle('on', scrollY > innerHeight * .6 && !document.body.dataset.clear || nav.classList.contains('open')); addEventListener('scroll', roll, { passive: true }); roll();
  const toggle = o => { nav.classList.toggle('open', o); menu.setAttribute('aria-expanded', nav.classList.contains('open')); roll(); }; menu.onclick = () => toggle(); $$('a', nav).forEach(a => a.addEventListener('click', () => toggle(false))); addEventListener('keydown', e => e.key === 'Escape' && toggle(false));

  // one name, everywhere
  let me = { name: '', kind: 'negozio' }; try { me = { ...me, ...JSON.parse(get(sessionStorage, 'mb') || '{}') }; } catch {}
  const live = $('#name'), biz = $('#biz'), save = () => put(sessionStorage, 'mb', JSON.stringify(me));
  const named = (v, from) => { me.name = v.slice(0, 40); save(); if (live && from !== live) live.value = me.name; if (biz && from !== biz) biz.value = me.name; window.MB?.name(me.name); };
  if (live) live.value = me.name; if (biz) biz.value = me.name; [live, biz].forEach(i => i?.addEventListener('input', () => named(i.value, i)));
  $$('[name=kind]').forEach(r => { r.checked = r.value === me.kind; r.addEventListener('change', () => { me.kind = r.value; save(); window.MB?.kind(me.kind); r.parentNode.scrollIntoView({ block: 'nearest', inline: 'center', behavior: 'smooth' }); }); });
  $('#try')?.addEventListener('submit', e => { e.preventDefault(); live.blur(); if (!me.name.trim()) return live.focus(); $('[data-s="1"]').scrollIntoView(); });

  // the request
  const form = $('#ask'); if (!form) return; const plan = form.elements.plan, asked = q.get('plan') || location.hash.split('plan=')[1]; if (asked) plan.value = asked; if (!plan.value) plan.selectedIndex = 0;
  $$('[data-plan]').forEach(a => a.addEventListener('click', () => { plan.value = a.dataset.plan; }));
  const text = () => { const f = form.elements, L = (a, b) => lang === 'en' ? b : a, kind = $(`[name=kind][value="${me.kind}"]+span`)?.textContent, rows = [[L('Attività', 'Business'), f.biz.value], [L('Tipo', 'Type'), me.name && kind], [L('Piano', 'Plan'), plan.selectedOptions[0].textContent], [L('Nome', 'Name'), f.who.value], [L('Contatto', 'Contact'), f.contact.value], [L('Sito o social', 'Site or social'), f.link.value], [L('Cosa mi serve', 'What I need'), f.msg.value]]; return L('Ciao MediaBay, vorrei vedere la prima versione per la mia attività.', 'Hi MediaBay, I would like to see a first version for my business.') + '\n\n' + rows.filter(r => r[1]?.trim()).map(r => r[0] + ': ' + r[1].trim()).join('\n'); };
  form.addEventListener('submit', e => { e.preventDefault(); const mail = e.submitter?.value === 'mail', body = encodeURIComponent(text()); $('#done').hidden = false; if (mail) location.href = `mailto:info@mediabay.it?subject=${encodeURIComponent('MediaBay · ' + form.elements.biz.value)}&body=${body}`; else { const u = 'https://wa.me/393518472396?text=' + body; location.href = u; } });
})();
