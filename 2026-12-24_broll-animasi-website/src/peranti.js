import { THREE, rr, flat, slab, mesh, std, asas, bahan, teks, PI, cahaya, Klip } from './enjin.js';
/* Telefon dan laptop 3D. Unit px dalaman, dikecilkan oleh skala kumpulan. */
const kilau = (w, h) => { const c = document.createElement('canvas'); c.width = 256; c.height = 256; const g = c.getContext('2d'), l = g.createLinearGradient(0, 60, 256, 190); l.addColorStop(.30, 'rgba(255,255,255,0)'); l.addColorStop(.42, 'rgba(255,255,255,.5)'); l.addColorStop(.55, 'rgba(255,255,255,.22)'); l.addColorStop(.56, 'rgba(255,255,255,0)'); g.fillStyle = l; g.fillRect(0, 0, 256, 256); return new THREE.CanvasTexture(c) };
export class Telefon {
  constructor(logoT) {
    const w = 600, h = 1270, bz = 13, dep = 56, G = this.G = new THREE.Group(), f = dep / 2; this.w = w; this.h = h;
    G.add(mesh(slab(w, h, 82, dep, 9, 18), bahan.emas)); G.add(mesh(flat(w - 9, h - 9, 86), asas({ color: 0x050506 }), 0, 0, f + .5));
    const bk = mesh(flat(w - 9, h - 9, 86), std({ color: 0x2b2e35, metalness: .55, roughness: .26 }), 0, 0, -f - .5); bk.rotation.y = PI; G.add(bk);
    this.skrin = asas({ map: null }); G.add(mesh(flat(w - bz * 2, h - bz * 2, 72), this.skrin, 0, 0, f + 1.6));
    
    this.gt = kilau(); this.kl = asas({ map: this.gt, transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false }); G.add(mesh(flat(w - bz * 2, h - bz * 2, 72), this.kl, 0, 0, f + 4));
    const lg = mesh(new THREE.PlaneGeometry(340, 340 * logoT.image.height / logoT.image.width), asas({ map: logoT, transparent: true }), 0, -30, -f - 3); lg.rotation.y = PI; G.add(lg);
    const cb = mesh(slab(236, 244, 56, 22, 5), std({ color: 0x23262c, metalness: .8, roughness: .25 }), 158, h / 2 - 166, -f - 5); G.add(cb); const sil = (x, y, z, r, d, m) => { const q = mesh(new THREE.CylinderGeometry(r, r, d, 36), m, x, y, z); q.rotation.x = PI / 2; G.add(q) };
    for (const [x, y] of [[106, 110], [106, 222], [208, 166]]) { const X = w / 2 - x, Y = h / 2 - y; sil(X, Y, -f - 20, 47, 16, bahan.emas); sil(X, Y, -f - 21, 39, 18, bahan.hitam); sil(X, Y, -f - 22, 15, 19, std({ color: 0x3a5c9c, metalness: .7, roughness: .1 })) }
    for (const [x, y, hh] of [[w / 2 + 2, 210, 120], [-w / 2 - 2, 260, 70], [-w / 2 - 2, 160, 70]]) G.add(mesh(slab(8, hh, 3, 26, 1.5, 4), bahan.emasGelap, x, y, 0));
  }
  layar(t) { if (this.skrin.map !== t) { const n = !this.skrin.map; this.skrin.map = t; if (n) this.skrin.needsUpdate = true } }
  gerlap(ry) { const s = Math.sin(ry); this.kl.opacity = Math.min(.42, Math.abs(s) * .8); this.gt.offset.x = -s * .7; this.gt.wrapS = THREE.ClampToEdgeWrapping }
}
export class Laptop {
  constructor(logoT) {
    const w = 1240, h = 800, bz = 13, LT = 20, BT = 34, BD = 800, G = this.G = new THREE.Group(), base = this.base = new THREE.Group(), lid = this.lid = new THREE.Group(); this.w = w; this.h = h; this.BD = BD; G.add(base, lid); const f = LT / 2, cy = h / 2;
    const b0 = mesh(slab(w, BD, 36, BT, 7, 14), bahan.emas, 0, -BT / 2 - 2, BD / 2); b0.rotation.x = -PI / 2; base.add(b0); const rata = (o, y, z) => { o.rotation.x = -PI / 2; o.position.set(0, y, z); base.add(o); return o };
    rata(mesh(flat(w - 16, BD - 16, 30), std({ color: 0x30343c, metalness: .7, roughness: .32 })), -1.2, BD / 2); rata(mesh(flat(1060, 392, 18), bahan.hitam), 0, 270); rata(mesh(flat(420, 236, 18), std({ color: 0x474c56, metalness: .75, roughness: .2 })), 0, 620);
    const all = []; [14, 14, 13, 12].forEach((N, r) => { const s = 1040 / N; for (let i = 0; i < N; i++) all.push([-520 + s * (i + .5), 116 + r * 75, s - 9, 65]) }); for (const [x, ww] of [[-442, 148], [-276, 158], [0, 374], [276, 158], [442, 148]]) all.push([x, 116 + 4 * 75, ww, 65]);
    const kg = slab(1, 1, .14, .14, .03, 3), im = new THREE.InstancedMesh(kg, std({ color: 0x2a2e35, metalness: .4, roughness: .42 }), all.length), M = new THREE.Matrix4(), q = new THREE.Quaternion().setFromEuler(new THREE.Euler(-PI / 2, 0, 0)); this.kunci = all; this.im = im;
    this.glo = new THREE.InstancedMesh(new THREE.PlaneGeometry(1, 1), asas({ color: new THREE.Color(0xffb53a).multiplyScalar(.62) }), all.length); all.forEach(([x, z, a, b], i) => { im.setMatrixAt(i, M.compose(new THREE.Vector3(x, 5, z), q, new THREE.Vector3(a, b, 90))); this.glo.setMatrixAt(i, M.compose(new THREE.Vector3(x, .9, z), q, new THREE.Vector3(a + 7, b + 7, 1))) }); base.add(im, this.glo);
    lid.add(mesh(slab(w, h, 26, LT, 5, 14), bahan.emas, 0, cy, 0), mesh(flat(w - 7, h - 7, 25), asas({ color: 0x050506 }), 0, cy, f + .6)); const bk = mesh(flat(w - 9, h - 9, 25), std({ color: 0x2b2e35, metalness: .65, roughness: .28 }), 0, cy, -f - .6); bk.rotation.y = PI; lid.add(bk);
    this.skrin = asas({ map: null }); lid.add(mesh(flat(w - bz * 2, h - bz * 2, 14), this.skrin, 0, cy, f + 1.8)); this.gt = kilau(); this.kl = asas({ map: this.gt, transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false }); lid.add(mesh(flat(w - bz * 2, h - bz * 2, 14), this.kl, 0, cy, f + 4));
    const lg = mesh(new THREE.PlaneGeometry(480, 480 * logoT.image.height / logoT.image.width), asas({ map: logoT, transparent: true }), 0, cy, -f - 3); lg.rotation.y = PI; lid.add(lg); this.lg = lg;
    this.sinar = cahaya(1700, 900, 0xffc86a, 0); this.sinar.position.set(0, 10, 420); this.sinar.rotation.x = -PI / 2; base.add(this.sinar);
  }
  layar(t) { if (this.skrin.map !== t) { const n = !this.skrin.map; this.skrin.map = t; if (n) this.skrin.needsUpdate = true } }
  /* 0 = tutup, 1 = terbuka */
  buka(u) { const tilt = -.2; this.lid.rotation.x = PI / 2 - .012 + (tilt - PI / 2 + .012) * u; this.lid.position.y = 11 * (1 - Math.min(1, u * 5)) }
  gerlap(ry) { const s = Math.sin(ry); this.kl.opacity = Math.min(.36, Math.abs(s) * .6); this.gt.offset.x = -s * .7 }
}
