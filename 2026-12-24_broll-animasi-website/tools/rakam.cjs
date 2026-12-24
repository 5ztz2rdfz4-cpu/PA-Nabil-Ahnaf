/* Rakam laman web sebenar bingkai demi bingkai (masa dikawal), telefon (412x892) dan komputer (1280x752 + bar pelayar).
   guna: node rakam.cjs <folder laman> <config.json> <folder keluar> <babak,babak>
   Semua permintaan ke Google Sheet dipintas: harga live dibaca daripada config.json, tiada lead dihantar. */
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const [, , SITE, CFGF, OUT, only] = process.argv; const FPS = 30, CFG = fs.readFileSync(CFGF, 'utf8');
const cl = x => Math.max(0, Math.min(1, x)), io = x => { x = cl(x); return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2 }, lerp = (a, b, x) => a + (b - a) * x;
const M = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.webp': 'image/webp', '.png': 'image/png', '.jpg': 'image/jpeg' };
const BT = .46154;                                   // satu beat pada 130 BPM
async function page(b, pc, hash) {
  const p = await b.newPage(pc ? { viewport: { width: 1280, height: 752 }, deviceScaleFactor: 1.5 } : { viewport: { width: 412, height: 862 }, deviceScaleFactor: 2 });
  await p.route(/script\.google/, r => r.fulfill({ status: 200, headers: { 'access-control-allow-origin': '*' }, contentType: 'application/json', body: r.request().method() === 'POST' ? '{"ok":true}' : CFG }));
  await p.route('https://salamautomobile.github.io/**', r => { let f = path.join(SITE, decodeURIComponent(new URL(r.request().url()).pathname)); if (f.endsWith('/')) f += 'index.html'; fs.existsSync(f) ? r.fulfill({ status: 200, contentType: M[path.extname(f)] || 'application/octet-stream', body: fs.readFileSync(f) }) : r.fulfill({ status: 404, body: '' }) });
  await p.clock.install({ time: new Date('2026-12-24T10:00:00+08:00') });
  await p.goto(`https://salamautomobile.github.io/?lang=ms#${hash}`); await p.waitForTimeout(3500);
  await p.evaluate(async pc => {
    await document.fonts.ready; document.documentElement.style.scrollBehavior = 'auto';
    const s = document.createElement('style'); s.textContent = '::-webkit-scrollbar{display:none}*{caret-color:transparent!important}#__j{position:fixed;left:0;top:0;z-index:99;pointer-events:none;opacity:0}' + (pc ? '#__j{width:40px;height:52px;transform-origin:0 0}' : '#__j{width:54px;height:54px;margin:-27px 0 0 -27px;border-radius:50%;background:radial-gradient(circle,rgba(255,255,255,.95) 0 22%,rgba(255,198,92,.75) 24% 58%,rgba(255,198,92,.25) 60% 100%);box-shadow:0 4px 16px rgba(0,0,0,.45)}'); document.head.append(s);
    document.body.insertAdjacentHTML('beforeend', pc ? '<svg id="__j" viewBox="0 0 18 23" style="filter:drop-shadow(0 4px 6px rgba(0,0,0,.5))"><path d="M1.500 1.500v16.500l4.300-4 2.900 6.800 3.100-1.300-2.900-6.700h6z" fill="#fff" stroke="#111" stroke-width="1.400" stroke-linejoin="round"/></svg>' : '<i id="__j"></i>');
    const j = document.getElementById('__j'), seen = new WeakMap();
    window.__css = dt => { for (const a of document.getAnimations()) { if (!seen.has(a)) { a.pause(); seen.set(a, 1); if (a.currentTime == null) a.currentTime = 0 } const e = a.effect && a.effect.getComputedTiming().endTime, n = (+a.currentTime || 0) + dt; if (e != null && e !== Infinity && n >= e) a.finish(); else a.currentTime = n } };
    window.__jari = (x, y, o, s) => { j.style.opacity = o; j.style.transform = `translate(${x}px,${y}px) scale(${s})` };
    window.__set = (id, v) => { const e = document.getElementById(id); e.value = v; e.dispatchEvent(new Event('input', { bubbles: true })) };
    window.__box = q => { const r = document.querySelector(q).getBoundingClientRect(); return { x: r.left + r.width / 2, y: r.top + r.height / 2, l: r.left, t: r.top + scrollY, w: r.width, h: r.height } };
  }, pc);
  p.on('pageerror', e => console.log('ERR', e.message)); return p;
}
async function rec(p, id, dur, step, laju = 1) {
  const dir = `${OUT}/${id}`; fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir, { recursive: true }); const n = Math.round(dur * FPS);
  await p.clock.pauseAt(new Date(Date.now() + 864e5 * 400)).catch(() => { });
  for (let f = 0; f < n; f++) { const L = typeof laju === 'function' ? laju(f / FPS) : laju; await step(f / FPS, f); await p.clock.runFor(Math.round(33.333 * L)); await p.evaluate(d => __css(d), 33.333 * L); await p.screenshot({ path: `${dir}/${String(f).padStart(3, '0')}.jpg`, type: 'jpeg', quality: 92 }) }
  console.log(id, n, 'bingkai');
}
const once = () => { const d = new Set(); return (k, cond, fn) => { if (cond && !d.has(k)) { d.add(k); return fn() } } };
const J = (p, x, y, o, s = 1) => p.evaluate(a => __jari(...a), [x, y, o, s]), box = (p, q) => p.evaluate(q => __box(q), q), klik = (p, q) => p.evaluate(q => document.querySelector(q).click(), q), scr = (p, y) => p.evaluate(y => scrollTo(0, y), y);
const tekan = (t, tk, a, b) => { const u = io((t - tk + .3) / .28); return [lerp(a[0], b[0], u), lerp(a[1], b[1], u), 1, t > tk - .04 && t < tk + .1 ? .72 : 1] };
const slaid = v => { const g = document.getElementById('geser'); g.classList.remove('ajak'); g.style.setProperty('--p', v + '%'); document.getElementById('gs').value = v };
const siap = p => p.evaluate(() => document.querySelectorAll('.sorok').forEach(e => e.classList.remove('sorok')));
/* laman utama: tirai terbuka dahulu, kemudian kereta bertukar ikut beat */
async function utama(b, pc, id, dur, klikPada, laju, model) {
  const p = await page(b, pc, 'utama'); if (model) { await klik(p, `[data-k="${model}"]`); await p.waitForTimeout(2200) }
  await p.evaluate(async () => { const h = await (await fetch('/index.html')).text(); window.__tirai = new DOMParser().parseFromString(h, 'text/html').getElementById('buka').outerHTML }); const d = once(), N = await box(p, '#seterus');
  await rec(p, id, dur, async t => { await d('c', true, () => p.evaluate(() => document.body.insertAdjacentHTML('afterbegin', __tirai))); for (const x of klikPada) await d('n' + x, t >= x, () => klik(p, '#seterus')); const k = klikPada.find(x => t < x + .3) ?? klikPada.at(-1); await J(p, ...(t < klikPada[0] - .35 ? [0, 0, 0, 1] : tekan(t, k, [N.x - 60, N.y + 120], [N.x, N.y]))) }, laju); await p.close();
}
async function banding(b, pc, id, jenama, model, dur) {
  const p = await page(b, pc, 'perbezaan'); await p.evaluate(j => document.querySelector(`[data-hal=perbezaan] [data-b=${j}]`).click(), jenama); await p.waitForTimeout(500); await p.evaluate(m => document.querySelector(`[data-hal=perbezaan] [data-k="${m}"]`).click(), model); await p.waitForTimeout(500);
  await klik(p, '[data-t="kabin"]').catch(() => { }); await p.waitForTimeout(800); await siap(p); const L = await box(p, '.lawan'), G = await box(p, '#geser'), y = Math.max(0, L.t - (pc ? 84 : 76)); await scr(p, y); await p.waitForTimeout(300);
  await rec(p, id, dur, async t => { const u = t - .25, v = u < 0 ? 50 : u < .4 ? lerp(50, 10, io(u / .4)) : u < 1 ? lerp(10, 90, io((u - .4) / .6)) : lerp(90, 50, io((u - 1) / .5)); await p.evaluate(slaid, v); await J(p, G.l + G.w * v / 100, G.t + G.h * .6 - y, 1, u > 0 && u < 1.5 ? .85 : 1) }); await p.close();
}
async function kira(b, pc, id, dur) {
  const p = await page(b, pc, 'kira'); await siap(p); const D = await box(p, '#kd');
  await rec(p, id, dur, async t => { const u = t - .25, v = u < 0 ? 10 : u < .35 ? lerp(10, 0, io(u / .35)) : lerp(0, 30, io((u - .35) / .85)); await p.evaluate(v => __set('kd', Math.round(v)), v); await J(p, D.l + 10 + (D.w - 20) * v / 50, D.t + D.h / 2, 1, u > 0 ? .85 : 1) }); await p.close();
}
async function gaji(b, pc, id, dur) {
  const p = await page(b, pc, 'gaji'); await p.evaluate(() => __set('gj', '')); await siap(p); const d = once(), K = ['3', '30', '300', '3000'], I = await box(p, '#gj'), GL = await box(p, '#glist');
  await rec(p, id, dur, async t => { for (const [i, k] of K.entries()) await d(i, t >= .15 + i * .115, async () => { await p.evaluate(k => __set('gj', k), k); await siap(p) }); const y = lerp(0, Math.max(0, GL.t - (pc ? 250 : 300)), io((t - .8) / .6)); await scr(p, y); await J(p, I.l + (pc ? 220 : 150), I.y - y, cl(1 - (t - .7) / .2), t > .1 && t < .25 ? .75 : 1) }); await p.close();
}
/* gambar pegun untuk dinding telefon */
async function pegun(b) {
  const dir = `${OUT}/pegun`; fs.mkdirSync(dir, { recursive: true }); const snap = (p, n) => p.screenshot({ path: `${dir}/${n}.jpg`, type: 'jpeg', quality: 92 });
  let p = await page(b, false, 'utama'); for (const [m, w] of [['x50', 0], ['s70-rs', 0], ['saga', 0], ['x70', 0], ['emas7', 0], ['myvi', 1], ['alza', 1], ['ativa', 1]]) { if (w) await klik(p, '[data-hal=utama] [data-b=Perodua]'); await p.waitForTimeout(500); console.log(m, await p.evaluate(m => { const e = document.querySelector(`[data-hal=utama] [data-k="${m}"]`); if (e) e.click(); return !!e }, m)); await p.clock.runFor(3000); await p.waitForTimeout(1600); await snap(p, 'utama-' + m) } await p.close();
  for (const [h, n, sy] of [['perbezaan', 'banding', 0], ['kira', 'kira', 0], ['gaji', 'gaji', 0], ['kelayakan', 'semak', 0]]) { p = await page(b, false, h); await siap(p); await scr(p, sy); await p.waitForTimeout(500); await snap(p, n); await p.close() }
  console.log('pegun siap');
}
const SC = {
  't-utama': b => utama(b, false, 't-utama', 4.2, [2.2, 3.12], t => t < 1.3 ? 1.7 : 1), 't-banding': b => banding(b, false, 't-banding', 'Perodua', 'myvi', 2.4), 't-kira': b => kira(b, false, 't-kira', 2.4), 't-gaji': b => gaji(b, false, 't-gaji', 2.4),
  'k-utama': b => utama(b, true, 'k-utama', 4.4, [2.2, 3.12], t => t < 1.3 ? 1.7 : 1, 's70-rs'), 'k-banding': b => banding(b, true, 'k-banding', 'Proton', 'x50', 2.4), 'k-kira': b => kira(b, true, 'k-kira', 2.4), 'k-gaji': b => gaji(b, true, 'k-gaji', 2.4), pegun,
};
(async () => { const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] }); for (const k of only.split(',')) await SC[k](b); await b.close() })().catch(e => { console.error(e); process.exit(1) });
