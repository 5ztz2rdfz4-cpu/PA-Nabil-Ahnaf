import * as THREE from 'three';
import { Font } from 'three/addons/loaders/FontLoader.js';
import { SVGLoader } from 'three/addons/loaders/SVGLoader.js';
import { toCreasedNormals } from 'three/addons/utils/BufferGeometryUtils.js';
export { THREE };
/* ---------- masa: 130 BPM, drop di D0. n(k) = beat ke-k selepas drop ---------- */
export const B = .46154, D0 = 2.769, n = k => D0 + k * B, PI = Math.PI, TAU = PI * 2;
export const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), lerp = (a, b, u) => a + (b - a) * u;
export const E = {
  lin: x => x, in: x => x * x * x, in2: x => x * x, out: x => 1 - Math.pow(1 - x, 3), out5: x => 1 - Math.pow(1 - x, 5), io: x => x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2, sin: x => .5 - Math.cos(PI * x) / 2,
  expo: x => x >= 1 ? 1 : 1 - Math.pow(2, -10 * x), inx: x => x <= 0 ? 0 : Math.pow(2, 10 * x - 10), back: x => 1 + 2.7 * Math.pow(x - 1, 3) + 1.7 * Math.pow(x - 1, 2), spring: x => x <= 0 ? 0 : x >= 1 ? 1 : 1 - Math.exp(-6.5 * x) * Math.cos(11 * x)
};
export const seg = (t, a, b, e = 'out') => E[e](cl((t - a) / (b - a)));
export const K = (t, k) => { if (t <= k[0][0]) return k[0][1]; for (let i = 1; i < k.length; i++) if (t < k[i][0]) return lerp(k[i - 1][1], k[i][1], E[k[i][2] || 'io']((t - k[i - 1][0]) / (k[i][0] - k[i - 1][0]))); return k.at(-1)[1] };
export const rnd = i => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x) };
export const EMAS = 0xf2b244, ARANG = 0x1b1d22;
/* ---------- penyaji: sub-bingkai dikumpul (motion blur + anti-alias), bloom, gred akhir ---------- */
const VS = 'varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}';
export class Penyaji {
  constructor(canvas, W, H) {
    const R = this.R = new THREE.WebGLRenderer({ canvas, antialias: false, preserveDrawingBuffer: true, powerPreference: 'high-performance' }); R.setPixelRatio(1); R.setSize(W, H, false); R.autoClear = false; R.toneMapping = THREE.NoToneMapping;
    this.W = W; this.H = H; const rt = (w, h, o = {}) => new THREE.WebGLRenderTarget(w, h, { type: THREE.HalfFloatType, depthBuffer: false, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter, ...o });
    this.main = rt(W, H, { depthBuffer: true, samples: 0 }); this.acc = rt(W, H, { type: THREE.FloatType, minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter });
    this.b = [4, 8, 16, 32].map(d => [rt(W / d | 0, H / d | 0), rt(W / d | 0, H / d | 0)]);
    this.q = new THREE.Mesh(new THREE.PlaneGeometry(2, 2)); this.q.frustumCulled = false; this.qs = new THREE.Scene(); this.qs.add(this.q); this.qc = new THREE.Camera();
    const m = (fs, u, o = {}) => new THREE.ShaderMaterial({ vertexShader: VS, fragmentShader: 'precision highp float;varying vec2 v;' + fs, uniforms: Object.fromEntries(Object.entries(u).map(([k, x]) => [k, { value: x }])), depthTest: false, depthWrite: false, ...o });
    this.mAdd = m('uniform sampler2D a;uniform float k;void main(){gl_FragColor=vec4(min(texture2D(a,v).rgb,vec3(24.))*k,1.);}', { a: null, k: 1 }, { blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor, transparent: true });
    this.mPre = m('uniform sampler2D a;uniform vec2 p;void main(){vec3 s=vec3(0.);for(int i=-1;i<=1;i+=2)for(int j=-1;j<=1;j+=2){vec3 c=texture2D(a,v+p*vec2(float(i),float(j))).rgb;float l=max(c.r,max(c.g,c.b));s+=c*smoothstep(1.12,2.3,l);}gl_FragColor=vec4(min(s*.25,vec3(14.)),1.);}', { a: null, p: new THREE.Vector2(1 / W, 1 / H) });
    this.mBlur = m('uniform sampler2D a;uniform vec2 d;void main(){vec3 s=texture2D(a,v).rgb*.196;s+=(texture2D(a,v+d*1.41).rgb+texture2D(a,v-d*1.41).rgb)*.297;s+=(texture2D(a,v+d*3.29).rgb+texture2D(a,v-d*3.29).rgb)*.0945;s+=(texture2D(a,v+d*5.18).rgb+texture2D(a,v-d*5.18).rgb)*.0104;gl_FragColor=vec4(s,1.);}', { a: null, d: new THREE.Vector2() });
    this.mCopy = m('uniform sampler2D a;void main(){gl_FragColor=texture2D(a,v);}', { a: null });
    this.mFin = m(`uniform sampler2D a,b0,b1,b2,b3;uniform float A,T,bl,fl,ca,vg,sel,rg,rw,fd;uniform vec3 fc;uniform vec2 rc;
      float h(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}
      vec3 en(vec3 c){return mix(1.055*pow(max(c,vec3(0.)),vec3(1./2.4))-.055,c*12.92,step(c,vec3(.0031308)));}
      void main(){vec2 q=v-.5,p=vec2(q.x*A,q.y);vec2 rp=vec2((v.x-rc.x)*A,v.y-rc.y);float rl=length(rp),band=exp(-pow((rl-rg)/max(rw,.001),2.))*step(.001,rg);vec2 u=v-normalize(rp+1e-5)*vec2(1./A,1.)*band*.035;
        vec2 o=q*ca*(.35+dot(p,p)*2.);vec3 c=vec3(texture2D(a,u+o).r,texture2D(a,u).g,texture2D(a,u-o).b);
        vec3 bm=texture2D(b0,v).rgb*.55+texture2D(b1,v).rgb*.6+texture2D(b2,v).rgb*.7+texture2D(b3,v).rgb*.75;c+=bm*bl;c+=vec3(1.,.74,.36)*band*.9;
        if(sel>0.&&sel<1.){float G=(A>1.?22.:13.);vec2 g=vec2(v.x*G*(A>1.?1.:1.),v.y*G/A);vec2 id=floor(g),f=fract(g)-.5;float r=h(id),pr=sel*1.9-.45-length((id/vec2(G,G/A)-.5))*.25;float e=pr-r*.55;float on=smoothstep(0.,.10,e)*(1.-smoothstep(.22,.55,e));float bx=max(abs(f.x),abs(f.y));float body=smoothstep(.47,.43,bx);float rim=smoothstep(.36,.43,bx)*body;c=mix(c,c*.45+vec3(1.,.66,.2)*(.42+.9*rim),on*body);}
        c*=1.-vg*smoothstep(.25,1.05,length(q*vec2(1.,1.))*1.35);float fq=length(q*(A>1.?vec2(1.55,1.):vec2(1.,1.45)));float ff=exp(-fq*fq*(9.-6.5*fl));c=c*(1.+fl*1.8*(.35+ff))+mix(vec3(1.,.42,.06)*.5,mix(vec3(1.,.55,.14),vec3(1.,.86,.55),fl)*1.9,ff)*fl*fl*(.25+ff);
        vec3 k=vec3(.82);c=mix(c,k+(1.-k)*(1.-exp(-(c-k)/(1.-k)*.62)),step(k,c));c=en(clamp(c,0.,1.));c+=(h(v*vec2(917.,613.)+T)-.5)*.018;c*=1.-fd;gl_FragColor=vec4(c,1.);}`,
      { a: null, b0: null, b1: null, b2: null, b3: null, A: W / H, T: 0, bl: .55, fl: 0, ca: 0, vg: .35, sel: 0, rg: 0, rw: .05, fd: 0, fc: new THREE.Color(1, 1, 1), rc: new THREE.Vector2(.5, .5) });
  }
  pas(mat, target, set) { const u = mat.uniforms; for (const k in set) u[k].value !== null && u[k].value && u[k].value.isVector2 && !set[k].isVector2 ? u[k].value.set(...set[k]) : u[k].value = set[k]; this.q.material = mat; this.R.setRenderTarget(target); this.R.render(this.qs, this.qc) }
  /* lukis(t) : kemas kini dan pulangkan [{scene,cam}] ; post(t): seragam gred akhir */
  bingkai(t, N, shutter, lukis, post) {
    const { R, W, H } = this; R.setRenderTarget(this.acc); R.setClearColor(0, 1); R.clear();
    for (let i = 0; i < N; i++) {
      const ts = t + shutter * ((i + .5) / N - .5), L = lukis(ts, i); R.setRenderTarget(this.main); R.setClearColor(0, 1); R.clear();
      const jx = ((i * .7548776662 + .5) % 1) - .5, jy = ((i * .5698402910 + .5) % 1) - .5;
      for (const { scene, cam } of L) { if (cam.isPerspectiveCamera) cam.setViewOffset(W, H, jx, jy, W, H); R.clearDepth(); R.render(scene, cam) }
      this.pas(this.mAdd, this.acc, { a: this.main.texture, k: 1 / N });
    }
    let src = this.acc.texture; this.b.forEach(([a, c], i) => { this.pas(i ? this.mCopy : this.mPre, a, { a: src }); const w = a.width, h = a.height; for (let k = 0; k < 2; k++) { this.pas(this.mBlur, c, { a: a.texture, d: [(1 + k) / w, 0] }); this.pas(this.mBlur, a, { a: c.texture, d: [0, (1 + k) / h] }) } src = a.texture });
    this.pas(this.mFin, null, { a: this.acc.texture, b0: this.b[0][0].texture, b1: this.b[1][0].texture, b2: this.b[2][0].texture, b3: this.b[3][0].texture, T: (t * 30 % 97) * .137, ...post(t) });
  }
}
/* ---------- persekitaran pantulan studio ---------- */
export function studio(R) {
  const s = new THREE.Scene(); s.background = new THREE.Color(.05, .045, .04); const kotak = (x, y, z, w, h, c, i) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: new THREE.Color(c).multiplyScalar(i), side: 2 })); m.position.set(x, y, z); m.lookAt(0, 0, 0); s.add(m) };
  kotak(0, 9, 2, 12, 5, 0xfff4e0, 5.5); kotak(-9, 2, 5, 3, 11, 0xffffff, 6.5); kotak(9, 1, 4, 2.2, 11, 0xffd596, 5.5); kotak(5, 5, 8, 4, 1.6, 0xffffff, 5); kotak(0, -8, 3, 16, 5, 0xc27a1c, 1.4); kotak(-4, -1, 10, 1.2, 9, 0xffffff, 2.6); kotak(0, 1, -10, 18, 3, 0xffc65c, 2.2); kotak(3.4, 0, 10, .7, 10, 0xfff0d0, 2.4);
  const p = new THREE.PMREMGenerator(R), t = p.fromScene(s, .025).texture; p.dispose(); return t;
}
/* ---------- geometri ---------- */
export function rr(w, h, r) { const s = new THREE.Shape(), x = -w / 2, y = -h / 2; s.moveTo(x + r, y); s.lineTo(x + w - r, y); s.absarc(x + w - r, y + r, r, -PI / 2, 0); s.lineTo(x + w, y + h - r); s.absarc(x + w - r, y + h - r, r, 0, PI / 2); s.lineTo(x + r, y + h); s.absarc(x + r, y + h - r, r, PI / 2, PI); s.lineTo(x, y + r); s.absarc(x + r, y + r, r, PI, PI * 1.5); return s }
export function flat(w, h, r) { const g = new THREE.ShapeGeometry(rr(w, h, r), 14), p = g.attributes.position, uv = g.attributes.uv; for (let i = 0; i < p.count; i++) uv.setXY(i, p.getX(i) / w + .5, p.getY(i) / h + .5); return g }
export function slab(w, h, r, d, bv, cs = 12) { const g = new THREE.ExtrudeGeometry(rr(w - bv * 2, h - bv * 2, r), { depth: d - bv * 2, bevelEnabled: true, bevelThickness: bv, bevelSize: bv, bevelSegments: 3, curveSegments: cs }); g.translate(0, 0, -(d - bv * 2) / 2); return toCreasedNormals(g, .6) }
export const mesh = (g, m, x = 0, y = 0, z = 0) => { const o = new THREE.Mesh(g, m); o.position.set(x, y, z); return o };
export const std = o => new THREE.MeshStandardMaterial(o), asas = o => new THREE.MeshBasicMaterial({ toneMapped: false, ...o });
export const bahan = {
  emas: std({ color: EMAS, metalness: 1, roughness: .2 }), emasGelap: std({ color: 0xc07f1e, metalness: 1, roughness: .3 }), putih: std({ color: 0xf1f1f3, metalness: .05, roughness: .34, emissive: 0xffffff, emissiveIntensity: .1 }), arang: std({ color: 0x24272d, metalness: .75, roughness: .3 }), hitam: std({ color: 0x0b0c0e, metalness: .5, roughness: .35 }),
  mukaArang: std({ color: 0x15171b, metalness: .55, roughness: .24 }), mukaEmas: std({ color: 0xffc655, metalness: .72, roughness: .36, emissive: 0x7a4c08, emissiveIntensity: .75 })
};
/* huruf 3D: setiap huruf satu mesh, berpusat pada kotaknya sendiri */
let FON; const GL = new Map(); export const pasangFon = j => { FON = new Font(j) };
function glif(ch, size, depth) { const k = ch + size + '|' + depth; if (!GL.has(k)) { const sh = FON.generateShapes(ch, size); let g = new THREE.ExtrudeGeometry(sh, { depth, bevelEnabled: true, bevelThickness: size * .035, bevelSize: size * .018, bevelSegments: 2, curveSegments: 7 }); g = toCreasedNormals(g, .5); const adv = FON.data.glyphs[ch].ha * size / FON.data.resolution; g.translate(-adv / 2, -size * .35, -depth / 2); GL.set(k, [g, adv]) } return GL.get(k) }
export function teks(str, { size = 1, depth = size * .28, muka = bahan.putih, sisi = bahan.emas, rapat = 0, lebar, rata = 0 } = {}) {
  const lb = z => [...str].reduce((s, c) => s + (FON.data.glyphs[c]?.ha ?? 250) * z / FON.data.resolution + rapat * z, 0) - rapat * z; if (lebar) { size *= lebar / lb(size); depth = size * .28 }
  const G = new THREE.Group(), W = lb(size); let x = rata < 0 ? 0 : rata > 0 ? -W : -W / 2; G.huruf = []; for (const c of str) { const a = FON.data.glyphs[c]; if (c === ' ') { x += a.ha * size / FON.data.resolution + rapat * size; continue } const [g, adv] = glif(c, size, depth), m = mesh(g, [muka, sisi], x + adv / 2, 0, 0); m.x0 = x + adv / 2; m.adv = adv; G.add(m); G.huruf.push(m); x += adv + rapat * size } G.W = W; G.size = size; return G;
}
/* laluan SVG -> bentuk (paksi y dibalikkan, berpusat di cx, cy) */
/* kilauan logam bergerak pada muka emas dan putih, ikut kedudukan pandangan */
export const kilapT = { value: 0 };
for (const [m, k] of [[bahan.mukaEmas, `float kg=dot(vViewPosition.xy,vec2(.34,.62));float ks=.5+.5*sin(kg*.95+kT*.9),kn=pow(.5+.5*sin(kg*1.9-kT*1.3+1.1),10.);diffuseColor.rgb*=mix(.84,1.18,ks);totalEmissiveRadiance=totalEmissiveRadiance*mix(.75,1.6,ks)+vec3(1.,.74,.3)*kn*.34;`], [bahan.putih, `float kg=dot(vViewPosition.xy,vec2(.3,.7));diffuseColor.rgb*=mix(.74,1.,.5+.5*sin(kg*1.1+kT*.8));`]]) { m.onBeforeCompile = s => { s.uniforms.kT = kilapT; s.fragmentShader = 'uniform float kT;\n' + s.fragmentShader.replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n' + k) }; m.customProgramCacheKey = () => k }
export function bentuk(d, cx, cy, s, div = 20) {
  const P = new SVGLoader().parse(`<svg xmlns="http://www.w3.org/2000/svg"><path fill-rule="evenodd" d="${d}"/></svg>`).paths[0], out = [];
  for (const sh of SVGLoader.createShapes(P)) { const f = a => { const q = a.getPoints(div).map(p => new THREE.Vector2((p.x - cx) * s, -(p.y - cy) * s)); return q.filter((p, i) => !i || p.distanceTo(q[i - 1]) > .004) }, S = new THREE.Shape(f(sh)); S.holes = sh.holes.map(h => new THREE.Path(f(h))); out.push(S) } return out;
}
export const timbul = (sh, depth, bv) => { const g = new THREE.ExtrudeGeometry(sh, { depth, bevelEnabled: true, bevelThickness: bv, bevelSize: bv * .6, bevelSegments: 3, curveSegments: 1 }); g.translate(0, 0, -depth / 2); const q = toCreasedNormals(g, .45), p = q.attributes.position, N = q.attributes.normal, a = new THREE.Vector3(), b = new THREE.Vector3(), c = new THREE.Vector3(); for (let i = 0; i < p.count; i += 3) { a.fromBufferAttribute(p, i); b.fromBufferAttribute(p, i + 1).sub(a); c.fromBufferAttribute(p, i + 2).sub(a); b.cross(c).normalize(); if (Math.abs(b.z) > .999) for (let j = 0; j < 3; j++) N.setXYZ(i + j, 0, 0, Math.sign(b.z)) } return q };
/* garisan cahaya sepanjang laluan titik */
export function jalurCahaya(pts, w, warna = [1, .74, .32], tutup = true) {
  const P = tutup ? [...pts, pts[0]] : pts, L = [0]; for (let i = 1; i < P.length; i++) L.push(L[i - 1] + P[i].distanceTo(P[i - 1])); const T = L.at(-1), pos = [], uv = [], ix = [];
  P.forEach((p, i) => { const a = P[Math.max(0, i - 1)], b = P[Math.min(P.length - 1, i + 1)], dx = b.x - a.x, dy = b.y - a.y, l = Math.hypot(dx, dy) || 1; for (const s of [-1, 1]) { pos.push(p.x - dy / l * w * s, p.y + dx / l * w * s, p.z || 0); uv.push(L[i] / T, s) } if (i) { const k = i * 2; ix.push(k - 2, k - 1, k, k, k - 1, k + 1) } });
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(ix); return mesh(g, bahanSinar(warna));
}
export const bahanSinar = (warna = [1, .74, .32]) => new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: 2, blending: THREE.AdditiveBlending, uniforms: { h: { value: 0 }, e: { value: 0 }, L: { value: .25 }, I: { value: 1 }, k: { value: .25 }, c: { value: new THREE.Vector3(...warna) } }, vertexShader: 'varying vec2 v;void main(){v=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: 'varying vec2 v;uniform float h,e,L,I,k;uniform vec3 c;void main(){float on=step(v.x,h)*step(e,v.x);float g=exp(-max(h-v.x,0.)/L*3.);float p=exp(-v.y*v.y*5.);float core=exp(-v.y*v.y*60.);gl_FragColor=vec4((c*p+vec3(1.)*core)*I*on*(k+g*2.6),1.);}' });
/* palang cahaya lurus melintasi skrin: h kepala, e ekor */
export function palang(x, y, sudut, pj, w, warna) { const m = mesh(new THREE.PlaneGeometry(pj, w), bahanSinar(warna), x, y); const uv = m.geometry.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setY(i, uv.getY(i) * 2 - 1); m.rotation.z = sudut; return m }
/* cahaya lembut bulat */
let TG; export function cahaya(w, h, warna = 0xffc65c, op = 1) { if (!TG) { const c = document.createElement('canvas'); c.width = c.height = 256; const g = c.getContext('2d'), r = g.createRadialGradient(128, 128, 0, 128, 128, 128); r.addColorStop(0, 'rgba(255,255,255,1)'); r.addColorStop(.3, 'rgba(255,255,255,.42)'); r.addColorStop(.65, 'rgba(255,255,255,.09)'); r.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = r; g.fillRect(0, 0, 256, 256); TG = new THREE.CanvasTexture(c) } return mesh(new THREE.PlaneGeometry(w, h), asas({ map: TG, color: warna, transparent: true, opacity: op, blending: THREE.AdditiveBlending, depthWrite: false })) }
export function bayang(w, h, op = .5) { const m = cahaya(w, h, 0x000000, op); m.material.blending = THREE.NormalBlending; return m }
/* percikan: hentakan pada masa t0 */
export class Percik {
  constructor(N, warna = 0xffc04c) { this.N = N; this.m = new THREE.InstancedMesh(new THREE.PlaneGeometry(1, 1), asas({ color: new THREE.Color(warna).multiplyScalar(3.2), transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, side: 2 }), N); this.m.frustumCulled = false; this.o = new THREE.Object3D() }
  set(dt, { x = 0, y = 0, z = 0, laju = 14, dur = .9, saiz = .05, benih = 0, pipih = 1, g = 6 } = {}) { const { o, m, N } = this; m.visible = dt > 0 && dt < dur; if (!m.visible) return; const u = dt / dur; for (let i = 0; i < N; i++) { const a = rnd(i + benih) * TAU, el = (rnd(i * 3.3 + benih) - .5) * PI * .9, v = laju * (.25 + rnd(i * 7.7 + benih)), k = (1 - Math.exp(-3.2 * dt)) / 3.2, vx = Math.cos(a) * Math.cos(el) * v, vy = Math.sin(a) * Math.cos(el) * v * pipih, vz = Math.sin(el) * v; o.position.set(x + vx * k, y + vy * k - g * dt * dt / 2, z + vz * k); const vk = Math.exp(-3.2 * dt); o.rotation.set(0, 0, Math.atan2(vy * vk - g * dt, vx * vk)); const s = saiz * (1 - u) * (.5 + rnd(i * 5.1)); o.scale.set(s * (1 + 7 * vk * v / laju), s, 1); o.updateMatrix(); m.setMatrixAt(i, o.matrix) } m.instanceMatrix.needsUpdate = true }
}
export class Debu {
  constructor(N, w, h, d, s = .05) { this.N = N; this.b = [w, h, d]; this.m = new THREE.InstancedMesh(new THREE.PlaneGeometry(1, 1), asas({ map: cahaya(1, 1).material.map, color: new THREE.Color(0xffc870).multiplyScalar(1.6), transparent: true, blending: THREE.AdditiveBlending, depthWrite: false }), N); this.m.frustumCulled = false; this.o = new THREE.Object3D(); this.s = s }
  set(t, dorong = 0) { const { o, m, N, b } = this, w = (x, r) => ((x % r) + r) % r - r / 2; for (let i = 0; i < N; i++) { o.position.set(w(rnd(i) * 99 + Math.sin(t * .4 + i) * .5, b[0]), w(rnd(i + 50) * 99 + t * (.25 + rnd(i + 9) * .6), b[1]), w(rnd(i + 90) * 99 + dorong, b[2])); o.scale.setScalar(this.s * (.4 + 1.8 * rnd(i + 7)) * (.7 + .3 * Math.sin(t * 3 + i * 2))); o.updateMatrix(); m.setMatrixAt(i, o.matrix) } m.instanceMatrix.needsUpdate = true }
}
/* gelang kejutan */
export function gelang(r = 1, w = .06) { const m = mesh(new THREE.RingGeometry(r - w, r, 120), asas({ color: new THREE.Color(0xffc65c).multiplyScalar(2.6), transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, side: 2 })); return m }
/* klip rakaman laman */
export class Klip {
  constructor(id, N) { this.id = id; this.N = N; this.c = new Map(); this.t = new THREE.Texture(); this.t.colorSpace = THREE.SRGBColorSpace; this.t.anisotropy = 4; this.t.generateMipmaps = true; this.t.minFilter = THREE.LinearMipmapLinearFilter; this.i = -1 }
  async sedia(s) { const i = cl(Math.round(s * 30), 0, this.N - 1); if (i === this.i) return; const im = await gambar(`/rakam/${this.id}/${String(i).padStart(3, '0')}.jpg`); this.t.dispose(); this.t.image = im; this.t.needsUpdate = true; this.i = i }
}
export const gambar = async u => { const r = await fetch(u); if (!r.ok) throw Error(u); return createImageBitmap(await r.blob(), { imageOrientation: 'flipY', premultiplyAlpha: 'none', colorSpaceConversion: 'none' }) };
export async function tekstur(u, pre) { const t = new THREE.Texture(pre ? await createImageBitmap(await (await fetch(u)).blob(), { imageOrientation: 'flipY', premultiplyAlpha: 'premultiply' }) : await gambar(u)); t.flipY = false; t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; t.generateMipmaps = true; t.minFilter = THREE.LinearMipmapLinearFilter; t.needsUpdate = true; return t }
/* panel kanvas 2D (label, pil, bar alamat) */
export function kanvas(w, h, px, lukis) { const c = document.createElement('canvas'); c.width = Math.round(w * px); c.height = Math.round(h * px); const g = c.getContext('2d'); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; t.generateMipmaps = true; t.minFilter = THREE.LinearMipmapLinearFilter; const paint = (...a) => { g.setTransform(px, 0, 0, px, 0, 0); g.clearRect(0, 0, w, h); lukis(g, w, h, ...a); t.needsUpdate = true }; paint(); return { t, paint } }
export const huruf = (g, saiz, berat = 800, lebar = 'expanded') => { g.font = `${berat} ${saiz}px Archivo`; g.fontStretch = lebar; g.textBaseline = 'middle' };
