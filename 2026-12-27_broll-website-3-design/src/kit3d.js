/* Kit 3D bersama untuk design B dan C. Semua gerakan ialah fungsi masa t (boleh dirender bingkai demi bingkai). */
import * as T from './lib/three.module.js';
export { T };
export const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), lerp = (a, b, x) => a + (b - a) * x, seg = (t, a, b) => cl((t - a) / (b - a));
export const E = {
  outC: x => 1 - Math.pow(1 - cl(x), 3), inC: x => Math.pow(cl(x), 3), out5: x => 1 - Math.pow(1 - cl(x), 5), in4: x => Math.pow(cl(x), 4),
  io: x => { x = cl(x); return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2 }, io5: x => { x = cl(x); return x < .5 ? 16 * x ** 5 : 1 - Math.pow(-2 * x + 2, 5) / 2 },
  back: x => { x = cl(x); const c = 1.9; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2) }, outE: x => x >= 1 ? 1 : 1 - Math.pow(2, -10 * cl(x)),
};
export const hash = n => { const s = Math.sin(n * 127.1 + 11.7) * 43758.5453; return s - Math.floor(s) };
export const img = u => new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = () => no(new Error('gambar ' + u)); i.src = u });
export const seq = async (dir, n) => Promise.all(Array.from({ length: n }, (_, i) => img(`${dir}/${String(i).padStart(3, '0')}.jpg`)));
export const cv = (w, h, f) => { const c = document.createElement('canvas'); c.width = w; c.height = h; f(c.getContext('2d'), w, h); return c };
export const rr = (g, x, y, w, h, r) => { g.beginPath(); g.roundRect(x, y, w, h, r) };
export const FONT = (px, w = 900) => `${w} expanded ${px}px Archivo`;

export async function kit({ canvas, W, H, mb = 0 }) {
  await Promise.all([400, 600, 700, 800, 900].map(w => document.fonts.load(`${w} expanded 40px Archivo`, 'Ag'))); await document.fonts.ready;
  const [glyphs, logo] = await Promise.all(['assets/glyphs.json', 'assets/logo.json'].map(u => fetch(u).then(r => r.json())));
  const V = H > W, R = new T.WebGLRenderer({ canvas, antialias: false, alpha: false, preserveDrawingBuffer: true });
  R.setPixelRatio(1); R.setSize(W, H, false); R.toneMapping = T.NoToneMapping; R.outputColorSpace = T.LinearSRGBColorSpace; R.autoClear = false;
  const scene = new T.Scene(), fov = 30, D = H / 200 / Math.tan(fov / 2 * Math.PI / 180), cam = new T.PerspectiveCamera(fov, W / H, .3, 400); cam.position.set(0, 0, D);
  const K = { T, R, scene, cam, D, W, H, V, w: W / 100, h: H / 100, logo, glyphs };

  /* ---- tekstur ---- */
  K.tex = (src, premul) => { const t = new T.Texture(src); t.colorSpace = T.SRGBColorSpace; t.premultiplyAlpha = !!premul; t.anisotropy = 8; t.generateMipmaps = true; t.minFilter = T.LinearMipmapLinearFilter; t.needsUpdate = true; return t };
  K.plane = (src, w, h, o = {}) => { const m = new T.Mesh(new T.PlaneGeometry(w, h), new T.MeshBasicMaterial({ map: K.tex(src, true), transparent: true, depthWrite: false, side: o.side ?? T.DoubleSide, blending: T.CustomBlending, blendSrc: T.OneFactor, blendDst: T.OneMinusSrcAlphaFactor })); fade(m.material, o.mul ?? 1); m.userData.w = w; m.userData.h = h; if (o.add) scene.add(m); return m };
  /* opasiti yang betul untuk alfa pradarab */
  function fade(mat, mul = 1) { mat.userData.a = { value: 1 }; mat.userData.m = { value: mul }; mat.onBeforeCompile = s => { s.uniforms.uA = mat.userData.a; s.uniforms.uM = mat.userData.m; s.fragmentShader = s.fragmentShader.replace('void main() {', 'uniform float uA,uM;\nvoid main() {').replace('#include <map_fragment>', '#include <map_fragment>\ndiffuseColor*=uA;diffuseColor.rgb*=uM;') } }
  K.op = (o, a) => { o.traverse ? o.traverse(m => { if (m.material) { if (m.material.userData.a) m.material.userData.a.value = a; else if (m.material.transparent) m.material.opacity = a } }) : 0; o.visible = a > .003 };
  /* teks 2D tajam (px pada bingkai) */
  K.text = (s, { px = 60, w = 800, col = '#fff', ls = 0, grad, font, max = V ? 9.3 : 16.6 } = {}) => {
    { const m = document.createElement('canvas').getContext('2d'); m.font = font || FONT(px, w); m.letterSpacing = ls + 'px'; const q = m.measureText(s).width / 100; if (q > max) { px *= max / q; ls *= max / q } }
    const S = Math.min(2.5, 3000 / Math.max(1, px * s.length * .8)) , P = px * .3; const F = font || FONT(px * S, w); const m = document.createElement('canvas').getContext('2d'); m.font = F; m.letterSpacing = ls * S + 'px'; const tw = m.measureText(s).width / S - ls, W0 = tw + P * 2, H0 = px * 1.45;
    const c = cv(Math.ceil(W0 * S), Math.ceil(H0 * S), (g, a, b) => { g.font = F; g.letterSpacing = ls * S + 'px'; g.textBaseline = 'alphabetic'; if (grad) { const q = g.createLinearGradient(0, b * .15, 0, b * .85); grad.forEach((k, i) => q.addColorStop(i / (grad.length - 1), k)); g.fillStyle = q } else g.fillStyle = col; g.fillText(s, P * S, b * .735) });
    const M = K.plane(c, W0 / 100, H0 / 100); M.userData.tw = tw / 100; return M
  };
  K.card = (w, h, f, S = 1.6, o) => K.plane(cv(w * S, h * S, g => { g.scale(S, S); f(g, w, h) }), w / 100, h / 100, o);
  /* gambar serahan / foto dalam bingkai bulat */
  K.photo = (im, w, h, { r = 26, bd = '#FFC65C', bw = 5 } = {}) => K.card(w, h, g => { rr(g, bw / 2, bw / 2, w - bw, h - bw, r); g.save(); g.clip(); const s = Math.max(w / im.width, h / im.height); g.drawImage(im, (w - im.width * s) / 2, (h - im.height * s) / 2, im.width * s, im.height * s); g.restore(); if (bw) { g.lineWidth = bw; g.strokeStyle = bd; g.stroke() } });
  /* kereta dengan pantulan lantai */
  K.car = (im, w) => {
    const h = w * im.height / im.width, G = new T.Group(), m = K.plane(im, w, h); m.position.y = h / 2; const rm = m.material.clone(); rm.map = m.material.map; rm.onBeforeCompile = s => { s.uniforms.uA = rm.userData.a; s.fragmentShader = s.fragmentShader.replace('void main() {', 'uniform float uA;\nvoid main() {').replace('#include <map_fragment>', '#include <map_fragment>\ndiffuseColor*=uA*.42*pow(max(0.,1.-vMapUv.y*2.1),1.6);') }; rm.userData.a = { value: 1 };
    const r = new T.Mesh(m.geometry, rm); r.scale.y = -1; r.position.y = -h / 2 + h * .035; r.renderOrder = -1;
    const sh = K.glow('#000000', w * 1.04, w * .13, 1, false); sh.position.y = h * .03; sh.renderOrder = -1; G.add(r, sh, m); G.userData = { h, w, m, r, sh, set(i) { const t = m.material.map; if (t.image !== i) { t.dispose(); t.image = i; t.needsUpdate = true; const hh = w * i.height / i.width; m.scale.y = hh / h; m.position.y = hh / 2; r.scale.y = -hh / h; r.position.y = -hh / 2 + hh * .035 } } }; return G
  };
  const gTex = K.tex(cv(256, 256, g => { const q = g.createRadialGradient(128, 128, 0, 128, 128, 128); for (let i = 0; i <= 10; i++) { const x = i / 10; q.addColorStop(x, `rgba(255,255,255,${Math.pow(1 - x, 2.2)})`) } g.fillStyle = q; g.fillRect(0, 0, 256, 256) }));
  K.glow = (col, w, h, k = 1, add = true) => { const m = new T.Mesh(new T.PlaneGeometry(w, h), new T.MeshBasicMaterial({ map: gTex, color: new T.Color(col).multiplyScalar(k), transparent: true, depthWrite: false, blending: add ? T.AdditiveBlending : T.NormalBlending })); return m };
  /* jalur cahaya di sepanjang lengkung */
  K.streak = (pts, col, r = .05, k = 3) => {
    const c = new T.CatmullRomCurve3(pts.map(p => new T.Vector3(...p))), u = { h: { value: 0 }, l: { value: .3 }, c: { value: new T.Color(col).multiplyScalar(k) }, r: { value: r }, o: { value: 1 } };
    const m = new T.Mesh(new T.TubeGeometry(c, 220, r, 6, false), new T.ShaderMaterial({ uniforms: u, transparent: true, depthWrite: false, blending: T.AdditiveBlending, vertexShader: 'uniform float h,l,r;varying float v;void main(){float q=(uv.x-(h-l))/l;v=q;float k=(q>0.&&q<1.)?pow(q,.7)*smoothstep(1.,.985,q):0.;vec3 p=position-normal*r*(1.-k);gl_Position=projectionMatrix*modelViewMatrix*vec4(p,1.);}', fragmentShader: 'uniform vec3 c;uniform float o;varying float v;void main(){if(v<0.||v>1.)discard;float a=pow(v,1.8);gl_FragColor=vec4(mix(c,vec3(max(c.r,max(c.g,c.b))),smoothstep(.8,1.,v)*.75)*a*o,1.);}' }));
    m.frustumCulled = false; m.userData.u = u; m.userData.curve = c; return m
  };
  /* cincin letupan */
  K.ring = (col, k = 2) => { const u = { p: { value: 0 }, c: { value: new T.Color(col).multiplyScalar(k) } }; const m = new T.Mesh(new T.PlaneGeometry(1, 1), new T.ShaderMaterial({ uniforms: u, transparent: true, depthWrite: false, depthTest: false, blending: T.AdditiveBlending, vertexShader: 'varying vec2 v;void main(){v=uv*2.-1.;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: 'uniform float p;uniform vec3 c;varying vec2 v;void main(){float d=length(v),r=p*.96;float a=atan(v.y,v.x);float n=.5+.5*sin(a*31.+p*9.)*sin(a*17.-p*5.);float w=.015+.12*(1.-p);float k=exp(-pow((d-r)/w,2.))*(.7+.6*n)+exp(-pow((d-r*.93)/(w*3.),2.))*.25;gl_FragColor=vec4(c*k*pow(1.-p,1.2)*smoothstep(0.,.02,p),1.);}' })); m.userData.u = u; return m };
  /* zarah */
  K.dust = (n, col, box, size = .05) => { const g = new T.BufferGeometry(), p = new Float32Array(n * 3); for (let i = 0; i < n; i++) for (let j = 0; j < 3; j++) p[i * 3 + j] = (hash(i * 3 + j) - .5) * box[j]; g.setAttribute('position', new T.BufferAttribute(p, 3)); return new T.Points(g, new T.PointsMaterial({ map: gTex, color: new T.Color(col), size, transparent: true, depthWrite: false, blending: T.AdditiveBlending })) };

  /* ---- bahan & cahaya ---- */
  K.env = (stops, boxes, dark = []) => { const c = cv(1024, 512, g => { const q = g.createLinearGradient(0, 0, 0, 512); stops.forEach((s, i) => q.addColorStop(i / (stops.length - 1), s)); g.fillStyle = q; g.fillRect(0, 0, 1024, 512); for (const [x, y, w, h, k] of boxes) { g.fillStyle = k || '#fff'; g.fillRect(x, y, w, h) } g.fillStyle = '#050506'; for (const x of dark) g.fillRect(x, 0, 46, 512) }); const t = new T.CanvasTexture(c); t.mapping = T.EquirectangularReflectionMapping; t.colorSpace = T.SRGBColorSpace; const e = new T.PMREMGenerator(R).fromEquirectangular(t).texture; scene.environment = e; return e };
  const mk = (color, roughness, metalness, e = 1, o = {}) => new T.MeshStandardMaterial({ color, roughness, metalness, envMapIntensity: e, ...o });
  K.mk = mk;
  K.M = { gold: [mk(0xffb836, .24, .55, 1.25, { emissive: 0xffa51f, emissiveIntensity: .32 }), mk(0xa86c16, .3, .8, 1.2, { emissive: 0x7a4300, emissiveIntensity: .25 })], white: [mk(0xffffff, .3, .05, 1, { emissive: 0xffffff, emissiveIntensity: .42 }), mk(0x747883, .35, .6, 1)], ink: [mk(0x15161c, .25, .3, 1), mk(0x2b2d36, .3, .8, 1)], red: [mk(0xe3122a, .25, .2, 1), mk(0x6e0613, .35, .4, 1)] };
  const shape = o => { const s = new T.Shape(o.p.map(q => new T.Vector2(q[0], q[1]))); for (const h of o.h) s.holes.push(new T.Path(h.map(q => new T.Vector2(q[0], q[1])))); return s };
  const gc = {};
  /* perkataan 3D bertimbul. size = tinggi em dalam unit (100px) */
  K.word = (txt, { size = 2, depth = size * .22, mat = 'gold', tr = -.01, max = V ? 9.1 : 16 } = {}) => {
    { const q = [...txt].reduce((a, c) => a + (glyphs.g[c].w + tr) * size, 0); if (q > max) { depth *= max / q; size *= max / q } }
    const G = new T.Group(), w = [...txt].reduce((a, c) => a + (glyphs.g[c].w + tr) * size, -tr * size); let x = -w / 2; G.userData = { w, L: [], cap: glyphs.cap * size };
    for (const c of txt) { const cw = glyphs.g[c].w * size; if (c !== ' ') { const k = c + size + '_' + depth; if (!gc[k]) { const g = new T.ExtrudeGeometry(glyphs.g[c].s.map(shape), { depth: depth / size, bevelEnabled: true, bevelThickness: .02, bevelSize: .012, bevelOffset: -.004, bevelSegments: 3, curveSegments: 1 }); g.scale(size, size, size); g.translate(-cw / 2, -glyphs.cap * size / 2, -depth / 2); gc[k] = g } const m = new T.Mesh(gc[k], Array.isArray(mat) ? mat : K.M[mat]); m.position.x = m.userData.x = x + cw / 2; G.add(m); G.userData.L.push(m) } x += cw + tr * size }
    /* masuk: huruf berputar naik satu demi satu */
    G.userData.in = (t, t0, st = .03, d = .34) => G.userData.L.forEach((m, i) => { const p = (t - t0 - i * st) / d, e = E.back(p), o = E.outC(p); m.visible = p > 0; m.rotation.x = (1 - e) * -1.8; m.position.y = (1 - e) * -size * .7; m.position.z = (1 - o) * size * 1.4; m.scale.setScalar(Math.max(.001, .3 + .7 * e)) });
    return G
  };
  /* logo 3D: mark sahaja atau penuh. lebar mark = w unit */
  K.logo3d = (w, { full = false, dark = 'white', depth = 60 } = {}) => {
    const G = new T.Group(), s = w / 889; G.userData.P = [];
    logo.filter(o => full || o.g === 'mark').forEach(o => { const fl = p => p.map(q => [(q[0] - 648.7) * s, -(q[1] - (full ? 620 : 489)) * s]); const th = { mark: depth, salam: depth * .5, auto: depth * .22, tag: 6 }[o.g] * s, b = { mark: 4, salam: 2.4, auto: 1, tag: .4 }[o.g] * s; const g = new T.ExtrudeGeometry(shape({ p: fl(o.p), h: o.h.map(fl) }), { depth: th, bevelEnabled: true, bevelThickness: b, bevelSize: b * .5, bevelOffset: -b * .5, bevelSegments: 3, curveSegments: 1 }); g.computeBoundingBox(); const q = g.boundingBox, cx = (q.min.x + q.max.x) / 2, cy = (q.min.y + q.max.y) / 2; g.translate(-cx, -cy, -th / 2); const m = new T.Mesh(g, K.M[o.c === 'gold' ? 'gold' : dark]); m.position.set(cx, cy, 0); m.userData = { cx, cy, g: o.g, x: (o.x - 122) / 1010 }; G.add(m); G.userData.P.push(m) });
    G.userData.in = (t, t0, bt = .4) => G.userData.P.forEach(m => { const d = m.userData, at = t0 + (d.g === 'mark' ? d.x * .16 : d.g === 'salam' ? bt * .7 + d.x * .25 : d.g === 'auto' ? bt * 1.3 + d.x * .2 : bt * 1.8 + d.x * .25), p = (t - at) / .42, e = E.back(p), o = E.outC(p); m.visible = p > 0; m.position.set(d.cx, d.cy - (d.g === 'mark' ? 0 : (1 - e) * w * .06), (1 - o) * w * (d.g === 'mark' ? .9 : .3)); m.rotation.y = d.g === 'mark' ? (1 - o) * 1.3 : 0; m.rotation.x = d.g === 'mark' ? 0 : (1 - e) * -1.4 });
    return G
  };
  /* kotak bucu bulat */
  K.box = (w, h, d, r, mat, bev = .04) => { const s = new T.Shape(), a = w / 2, b = h / 2; s.moveTo(-a + r, -b); s.lineTo(a - r, -b); s.absarc(a - r, -b + r, r, -Math.PI / 2, 0); s.lineTo(a, b - r); s.absarc(a - r, b - r, r, 0, Math.PI / 2); s.lineTo(-a + r, b); s.absarc(-a + r, b - r, r, Math.PI / 2, Math.PI); s.lineTo(-a, -b + r); s.absarc(-a + r, -b + r, r, Math.PI, Math.PI * 1.5); const g = new T.ExtrudeGeometry(s, { depth: d, bevelEnabled: bev > 0, bevelThickness: bev, bevelSize: bev, bevelOffset: -bev, bevelSegments: 4, curveSegments: 16 }); g.translate(0, 0, -d / 2); return new T.Mesh(g, mat) };
  K.screen = (w, h, r) => { const s = new T.Shape(), a = w / 2, b = h / 2; s.moveTo(-a + r, -b); s.lineTo(a - r, -b); s.absarc(a - r, -b + r, r, -Math.PI / 2, 0); s.lineTo(a, b - r); s.absarc(a - r, b - r, r, 0, Math.PI / 2); s.lineTo(-a + r, b); s.absarc(-a + r, b - r, r, Math.PI / 2, Math.PI); s.lineTo(-a, -b + r); s.absarc(-a + r, -b + r, r, Math.PI, Math.PI * 1.5); const g = new T.ShapeGeometry(s, 16), p = g.attributes.position, u = g.attributes.uv; for (let i = 0; i < p.count; i++) u.setXY(i, p.getX(i) / w + .5, p.getY(i) / h + .5); const t = new T.Texture(); t.colorSpace = T.SRGBColorSpace; t.generateMipmaps = true; t.minFilter = T.LinearMipmapLinearFilter; t.anisotropy = 8; const m = new T.Mesh(g, new T.MeshBasicMaterial({ map: t })); m.userData.set = i => { if (t.image !== i) { t.image = i; t.needsUpdate = true } }; return m };
  const sheen = (w, h) => { const m = K.card(200, 200 * h / w, (g, a, b) => { const q = g.createLinearGradient(0, 0, a, b); q.addColorStop(0, 'rgba(255,255,255,.16)'); q.addColorStop(.34, 'rgba(255,255,255,.03)'); q.addColorStop(.345, 'rgba(255,255,255,0)'); g.fillStyle = q; g.fillRect(0, 0, a, b) }); m.scale.set(w / 2, w / 2, 1); return m };
  K.phone = (h = 9) => { const G = new T.Group(), w = h * .485, r = h * .062; const f = K.box(w, h, h * .034, r, mk(0xb98a3a, .22, 1, 1.3), h * .006), b = K.box(w * .985, h * .992, h * .036, r * .96, mk(0x08080a, .2, .3, 1), h * .004), s = K.screen(w * .945, w * .945 * 892 / 412, r * .8); s.position.z = h * .0235; const isl = K.box(w * .2, h * .013, .01, h * .006, mk(0x000000, .3, 0, .3), 0); isl.position.set(0, h * .462, h * .025); G.add(f, b, s, isl); G.userData = { s, w, h, set: s.userData.set }; return G };
  K.laptop = (w = 12) => {
    const G = new T.Group(), h = w * .605, al = mk(0x3a3d46, .34, .9, 1.1), base = K.box(w, w * .66, w * .012, w * .02, al, w * .004); base.rotation.x = -Math.PI / 2; base.position.set(0, 0, w * .33);
    const kb = K.card(1000, 660, (g, a, b) => { g.fillStyle = '#0a0b0e'; rr(g, 60, 40, 880, 340, 14); g.fill(); for (let r = 0; r < 6; r++) { const n = [14, 14, 14, 13, 12, 9][r]; const cw = 868 / n; for (let c = 0; c < n; c++) { g.fillStyle = '#1d2027'; let x = 66 + c * cw, ww = cw - 6; rr(g, x, 47 + r * 55, ww, 49, 7); g.fill(); g.fillStyle = 'rgba(255,214,140,.55)'; g.fillRect(x + ww / 2 - 5, 47 + r * 55 + 22, 10, 4) } } g.strokeStyle = 'rgba(255,255,255,.10)'; g.lineWidth = 2; rr(g, 320, 410, 360, 220, 14); g.stroke() }); kb.scale.setScalar(w / 10); kb.rotation.x = -Math.PI / 2; kb.position.set(0, w * .0115, w * .33);
    const L = new T.Group(), back = K.box(w, h, w * .008, w * .02, al, w * .003), bz = K.box(w * .985, h * .975, w * .004, w * .016, mk(0x050507, .25, .2, .7), 0), s = K.screen(w * .955, w * .955 * 9 / 16, w * .008); back.position.y = bz.position.y = s.position.y = h / 2; bz.position.z = w * .0065; s.position.z = w * .0092; L.add(back, bz, s); L.position.y = w * .008; G.add(base, kb, L); G.userData = { s, w, h, L, set: s.userData.set, open: a => { L.rotation.x = lerp(Math.PI / 2, -.16, a) } }; return G
  };
  /* tetikus / jari */
  K.cursor = (px = 120) => K.card(100, 120, g => { g.shadowColor = 'rgba(0,0,0,.5)'; g.shadowBlur = 10; g.shadowOffsetY = 5; g.fillStyle = '#fff'; g.strokeStyle = '#111'; g.lineWidth = 5; g.lineJoin = 'round'; const p = new Path2D('M34 14c6 0 10 5 10 11v27l2-1c4-3 11-1 12 4 4-3 11-1 12 4 5-2 11 1 11 8v18c0 15-9 25-24 25H52c-9 0-15-4-20-11L15 75c-4-6 3-13 9-9V25c0-6 4-11 10-11z'); g.stroke(p); g.fill(p) }, 3 * px / 120);

  K.lock = (o, x, y, f = .6, s = 1) => { o.position.set(x * f, y * f, -D * f).applyQuaternion(cam.quaternion).add(cam.position); o.quaternion.copy(cam.quaternion); o.scale.setScalar(f * s) };
  K.shards = (im, w, nx = 16) => {
    const h = w * im.height / im.width, ny = Math.max(4, Math.round(nx * h / w)), g = new T.BufferGeometry(), po = [], uv = [], ce = [], rn = [], ix = []; let n = 0;
    for (let i = 0; i < nx; i++) for (let j = 0; j < ny; j++) { const x0 = i / nx, x1 = (i + 1) / nx, y0 = j / ny, y1 = (j + 1) / ny, cx = (x0 + x1) / 2, cy = (y0 + y1) / 2, a = hash(i * 7.3 + j * 3.1), b = hash(i * 1.7 + j * 9.1), c = hash(i * 5.9 + j * 2.3); for (const [x, y] of [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]) { po.push((x - cx) * w, (y - cy) * h, 0); uv.push(x, y); ce.push((cx - .5) * w, cy * h, cx); rn.push(a, b, c) } ix.push(n, n + 1, n + 2, n, n + 2, n + 3); n += 4 }
    g.setAttribute('position', new T.Float32BufferAttribute(po, 3)); g.setAttribute('uv', new T.Float32BufferAttribute(uv, 2)); g.setAttribute('ce', new T.Float32BufferAttribute(ce, 3)); g.setAttribute('rn', new T.Float32BufferAttribute(rn, 3)); g.setIndex(ix);
    const u = { t: { value: K.tex(im, true) }, p: { value: 0 }, f: { value: 0 }, b: { value: 1 }, o: { value: 1 } }, mat = f => new T.ShaderMaterial({ uniforms: { ...u, f: { value: f } }, transparent: true, depthWrite: false, side: T.DoubleSide, blending: T.CustomBlending, blendSrc: T.OneFactor, blendDst: T.OneMinusSrcAlphaFactor, vertexShader: `attribute vec3 ce,rn;uniform float p;varying vec2 v;varying float k,yy;void main(){v=uv;float q=clamp((p*1.7-ce.z*.45-rn.x*.25)/1.0,0.,1.);k=1.-pow(1.-q,4.);float r=1.-k;vec3 l=position*(1.-r*.35);float a=r*(rn.y-.5)*9.,b=r*(rn.z-.5)*11.;l.yz=mat2(cos(a),sin(a),-sin(a),cos(a))*l.yz;l.xz=mat2(cos(b),sin(b),-sin(b),cos(b))*l.xz;vec3 s=vec3((rn.x-.5)*16.,2.+rn.y*11.,(rn.z-.2)*13.);vec3 z=vec3(ce.xy,0.)+l+s*r;yy=z.y;gl_Position=projectionMatrix*modelViewMatrix*vec4(z,1.);if(q<=0.)gl_Position=vec4(2.,2.,2.,1.);}`, fragmentShader: `uniform sampler2D t;uniform float f,b,o;varying vec2 v;varying float k,yy;void main(){vec4 c=texture2D(t,v);c.rgb*=b;c.rgb+=vec3(1.,.55,.18)*c.a*pow(1.-k,1.)*1.6;float m=f>.5?.4*pow(max(0.,1.-yy*.42),1.7):1.;gl_FragColor=c*m*o;}` });
    const G = new T.Group(), a = new T.Mesh(g, mat(0)), r = new T.Mesh(g, mat(1)); r.scale.y = -1; r.position.y = h * .035; r.renderOrder = -1; a.frustumCulled = r.frustumCulled = false; const sh = K.glow('#000000', w * 1.04, w * .13, 1, false); sh.position.y = h * .03; sh.renderOrder = -1; G.add(r, sh, a); G.userData = { h, w, set: (p, b = 1, o = 1) => { u.p.value = p; u.b.value = b; u.o.value = o; sh.material.opacity = cl(p * 1.5 - .4) * o } }; return G
  };
  /* ---- pasca-proses: bloom, kabur arah, zum, aberasi, kilat, vinyet, bintik ---- */
  const hf = { type: T.HalfFloatType, depthBuffer: false }, A = new T.WebGLRenderTarget(W, H, { type: T.HalfFloatType, samples: 4 }), q = (d) => new T.WebGLRenderTarget(Math.round(W / d), Math.round(H / d), hf), b1 = q(4), b2 = q(4), c1 = q(14), c2 = q(14);
  if (mb) { A.depthTexture = new T.DepthTexture(W, H); A.depthTexture.type = T.UnsignedIntType }
  const os = new T.Scene(), oc = new T.OrthographicCamera(-1, 1, 1, -1, 0, 1), oq = new T.Mesh(new T.PlaneGeometry(2, 2)); oq.frustumCulled = false; os.add(oq); const vs = 'varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}';
  const sm = (u, f) => new T.ShaderMaterial({ uniforms: u, vertexShader: vs, fragmentShader: 'varying vec2 v;' + f, depthTest: false, depthWrite: false });
  const br = sm({ t: { value: null }, th: { value: .96 }, px: { value: new T.Vector2(1 / W, 1 / H) } }, 'uniform sampler2D t;uniform float th;uniform vec2 px;void main(){vec3 c=vec3(0.);for(int x=0;x<2;x++)for(int y=0;y<2;y++)c+=min(texture2D(t,v+(vec2(x,y)*2.-1.)*px).rgb,vec3(8.));c*=.25;float l=max(c.r,max(c.g,c.b));gl_FragColor=vec4(c*smoothstep(th,th+.5,l),1.);}');
  const bl = sm({ t: { value: null }, d: { value: new T.Vector2() } }, 'uniform sampler2D t;uniform vec2 d;void main(){vec3 c=texture2D(t,v).rgb*.2;float s=.2;for(int i=1;i<6;i++){float w=exp(-float(i*i)/11.)*.2;c+=(texture2D(t,v+d*float(i)).rgb+texture2D(t,v-d*float(i)).rgb)*w;s+=2.*w;}gl_FragColor=vec4(c/s,1.);}');
  const P = K.P = { bloom: .75, wide: .5, dx: 0, dy: 0, zoom: 0, ab: 0, flash: 0, fc: new T.Color(1, .93, .8), vig: .55, dark: 0, shx: 0, shy: 0 };
  const fu = { t: { value: A.texture }, b: { value: b1.texture }, c: { value: c1.texture }, k: { value: new T.Vector4() }, m: { value: new T.Vector4() }, f: { value: new T.Vector4() }, n: { value: new T.Vector4() }, sh: { value: new T.Vector2() }, dT: { value: mb ? A.depthTexture : null }, rp: { value: new T.Matrix4() }, df: { value: new T.Vector4(10, 0, .05, 260) } };
  K.rp = fu.rp.value; K.df = fu.df.value;
  const fin = sm(fu, (mb ? '\n#define MB\n' : '') + `uniform sampler2D dT;uniform mat4 rp;uniform vec4 df;uniform sampler2D t,b,c;uniform vec4 k,m,f,n;uniform vec2 sh;float h(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}
  vec3 S(vec2 u){vec2 e=(u-.5)*m.w;return m.w>0.0001?vec3(texture2D(t,u+e).r,texture2D(t,u).g,texture2D(t,u-e).b):texture2D(t,u).rgb;}
  void main(){vec2 u=v+sh;vec3 o=vec3(0.);
#ifdef MB
  float z=texture2D(dT,u).r;for(int i=0;i<4;i++){float a=float(i)*1.5708+.8;z=min(z,texture2D(dT,u+vec2(cos(a),sin(a))*vec2(.008,.0045)).r);}
  vec4 q0=rp*vec4(u*2.-1.,z*2.-1.,1.);vec2 ve=clamp(u-(q0.xy/q0.w*.5+.5),-.11,.11);float ds=df.z*df.w/(df.w-texture2D(dT,u).r*(df.w-df.z)),co=min(abs(1./df.x-1./ds)*df.y,.013);float j=fract(52.9829249*fract(dot(gl_FragCoord.xy+5.588*mod(n.x,8.),vec2(.06711056,.00583715))));vec2 asp=vec2(1.,float(textureSize(t,0).x)/float(textureSize(t,0).y));
  float ws=0.;for(int i=0;i<24;i++){float q=(float(i)+j)/24.-.5,a=(float(i)+j)*2.39996,rr=sqrt((float(i)+j)/24.);float wt=1.-1.5*abs(q);ws+=wt;o+=wt*min(S((u-.5)*(1.-m.z*(q+.5))+.5+(m.xy+ve)*q+vec2(cos(a),sin(a))*rr*co*asp),vec3(3.));}o/=ws;
#else
  float mv=abs(m.x)+abs(m.y)+abs(m.z);if(mv>.0004){float j=h(gl_FragCoord.xy+n.x);for(int i=0;i<14;i++){float q=(float(i)+j)/14.-.5;o+=S((u-.5)*(1.-m.z*(q+.5))+.5+m.xy*q);}o/=14.;}else o=S(u);
#endif
  o+=texture2D(b,u).rgb*k.x+texture2D(c,u).rgb*k.y;vec2 p=v-.5;o*=1.-k.z*smoothstep(.25,.95,length(p)*1.25);o*=1.-k.w;
#ifdef MB
  o+=f.rgb*f.a*f.a*1.3;
#else
  o=mix(o,mix(vec3(1.,.42,.1),f.rgb,smoothstep(.15,.75,f.a)),f.a);
#endif

  o=mix(o,1.-exp(-(o-.92)*9.)*.08,step(.92,o));o=mix(o*12.92,1.055*pow(max(o,0.),vec3(1./2.4))-.055,step(.0031308,o));o+=(h(gl_FragCoord.xy*.7+n.x*17.)-.5)*.022;gl_FragColor=vec4(o,1.);}`);
  const pass = (m, rt) => { oq.material = m; R.setRenderTarget(rt); R.render(os, oc) };
  K.draw = (t) => {
    R.setRenderTarget(A); R.clear(); R.render(scene, cam); br.uniforms.t.value = A.texture; pass(br, b1);
    for (let i = 0; i < 2; i++) { bl.uniforms.t.value = b1.texture; bl.uniforms.d.value.set((1 + i) * 4 / W, 0); pass(bl, b2); bl.uniforms.t.value = b2.texture; bl.uniforms.d.value.set(0, (1 + i) * 4 / H); pass(bl, b1) }
    bl.uniforms.t.value = b1.texture; bl.uniforms.d.value.set(14 / W, 0); pass(bl, c2); bl.uniforms.t.value = c2.texture; bl.uniforms.d.value.set(0, 14 / H); pass(bl, c1); bl.uniforms.t.value = c1.texture; bl.uniforms.d.value.set(28 / W, 0); pass(bl, c2); bl.uniforms.t.value = c2.texture; bl.uniforms.d.value.set(0, 28 / H); pass(bl, c1);
    fu.k.value.set(P.bloom, P.wide, P.vig, P.dark); fu.m.value.set(P.dx, P.dy, P.zoom, P.ab); fu.f.value.set(P.fc.r, P.fc.g, P.fc.b, cl(P.flash)); fu.n.value.set(Math.round(t * 30) % 97, 0, 0, 0); fu.sh.value.set(P.shx, P.shy); pass(fin, null)
  };
  K.reset = () => Object.assign(P, { dx: 0, dy: 0, zoom: 0, ab: 0, flash: 0, dark: 0, shx: 0, shy: 0 });
  /* kamera digoncang pada hentakan bass */
  K.shake = (t, t0, a = .012, d = .35) => { const u = t - t0; if (u >= 0 && u < d) { const k = a * Math.pow(1 - u / d, 2); P.shx += Math.sin(u * 95) * k; P.shy += Math.cos(u * 78) * k; P.ab += k * 1.6 } };
  return K
}
