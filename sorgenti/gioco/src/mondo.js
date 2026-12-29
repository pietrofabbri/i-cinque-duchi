// ===== MONDO: geometrie della piazza, personaggi, oggetti =====
const hex = s => { const n = parseInt(s.slice(1), 16); return [(n >> 16) / 255, (n >> 8 & 255) / 255, (n & 255) / 255]; };
// pigmenti (famiglie della tavolozza del progetto, accordati fra loro)
const P = { calce: '#f5f0e0', marmo: '#f1e3d0', rosa: '#e2a596', mattone: '#c0573a', minio: '#d8452a', lacca: '#a3202f', vermiglio: '#e0401f', oltremare: '#1f3fa8', azzurrite: '#4c86c2', verderame: '#3f9f8c', terraverde: '#8fa86a', ocra: '#d79a3a', giallo: '#f3cf62', oro: '#d9a53a', bruno: '#6b4a36', carne: '#eec3a0', nero: '#1c1716', viola: '#7a4a86', grigio: '#a9a59b' };
const CASE = ['#d98a5a', '#e6b06a', '#c9573c', '#e9c98c', '#d9938a', '#b9d0c0', '#efd9b0', '#c7704c', '#9fb7cf', '#e2a596'];
let _id = 0; const nid = () => (_id = (_id + .381966) % 1);

class Impasto { // accumula geometrie in una mesh sola
  constructor(vivo) { this.vivo = vivo ? 9 : 0; this.p = []; this.n = []; this.c = []; this.a = []; this.u = []; this.e = []; }
  tri(a, b, c, na, nb, nc, col, aux, uva = [0, 0], uvb = [0, 0], uvc = [0, 0], ext = [0, 0]) {
    this.p.push(...a, ...b, ...c); this.n.push(...na, ...nb, ...nc); for (let i = 0; i < 3; i++) { this.c.push(...col); this.a.push(...aux); this.e.push(...ext); } this.u.push(...uva, ...uvb, ...uvc);
  }
  add(g, m, colore, o = {}) {
    const G = g.index ? g.toNonIndexed() : g.clone(); if (m) G.applyMatrix4(m); if (o.mod) { o.mod(G); G.computeVertexNormals(); }
    const n = G.attributes.position.count, P_ = G.attributes.position.array, N = G.attributes.normal.array, T = G.attributes.uv ? G.attributes.uv.array : null;
    const c = typeof colore === 'string' ? hex(colore) : colore, x = [o.oro || 0, o.id !== undefined ? o.id : nid(), o.k || 0, o.s || this.vivo || 0], e = o.ext || [0, 0];
    for (let i = 0; i < n; i++) { this.p.push(P_[i * 3], P_[i * 3 + 1], P_[i * 3 + 2]); this.n.push(N[i * 3], N[i * 3 + 1], N[i * 3 + 2]); this.c.push(...c); this.a.push(...x); this.e.push(...e); this.u.push(T ? T[i * 2] : 0, T ? T[i * 2 + 1] : 0); }
    return this;
  }
  geo() { const g = new THREE.BufferGeometry(); const s = (k, a, n) => g.setAttribute(k, new THREE.Float32BufferAttribute(a, n)); s('position', this.p, 3); s('normal', this.n, 3); s('uv', this.u, 2); s('col', this.c, 3); s('aux', this.a, 4); s('ext', this.e, 2); return g; }
  mesh(mat) { const m = new THREE.Mesh(this.geo(), mat); m.frustumCulled = false; return m; }
}
const M4 = (x = 0, y = 0, z = 0, sx = 1, sy = sx, sz = sx, rx = 0, ry = 0, rz = 0) => new THREE.Matrix4().compose(V3(x, y, z), new THREE.Quaternion().setFromEuler(new THREE.Euler(rx, ry, rz)), V3(sx, sy, sz));
const box = (w, h, d) => new THREE.BoxGeometry(w, h, d), cil = (a, b, h, n = 10) => new THREE.CylinderGeometry(a, b, h, n), sfe = (r, a = 14, b = 10) => new THREE.SphereGeometry(r, a, b), cono = (r, h, n = 10) => new THREE.ConeGeometry(r, h, n);
const tornio = (pts, n = 22) => new THREE.LatheGeometry(pts.map(q => V2(q[0], q[1])), n);
const rnd = s => { s = Math.sin(s * 127.1 + 3.7) * 43758.5453; return s - Math.floor(s); };

// ---- edifici dalle sagome vere ----
function casa(B, ring, h, o = {}) {
  const n = ring.length, seed = o.seed || 0, c = hex(o.muro || CASE[Math.floor(rnd(seed) * CASE.length)]), id = nid(), km = o.lontano ? 6 : (o.k || 1);
  for (let i = 0; i < n; i++) {
    const p = ring[i], q = ring[(i + 1) % n], dx = q[0] - p[0], dz = q[1] - p[1], L = Math.hypot(dx, dz); if (L < .05) continue;
    const N = [dz / L, 0, -dx / L], a = [p[0], 0, p[1]], b = [q[0], 0, q[1]], a2 = [p[0], h, p[1]], b2 = [q[0], h, q[1]], x = [0, (id + i * .137) % 1, km, seed], e = [L, h];
    B.tri(a, b, b2, N, N, N, c, x, [0, 0], [L, 0], [L, h], e); B.tri(a, b2, a2, N, N, N, c, x, [0, 0], [L, h], [0, h], e);
  }
  // tetto: gronda e falde verso l'interno, finché la sagoma lo permette
  const rc = hex(o.tetto || ['#c4502f', '#b8452c', '#cf6239', '#ad3f2e'][Math.floor(rnd(seed + 5) * 4)]), rid = nid(), V = ring.map(q => V2(q[0], q[1]));
  const sposta = d => ring.map((p, i) => { const a = ring[(i + n - 1) % n], b = ring[(i + 1) % n]; let n1 = [p[1] - a[1], a[0] - p[0]], n2 = [b[1] - p[1], p[0] - b[0]]; const l1 = Math.hypot(...n1) || 1, l2 = Math.hypot(...n2) || 1; n1 = [n1[0] / l1, n1[1] / l1]; n2 = [n2[0] / l2, n2[1] / l2]; const k = Math.max(.4, 1 + n1[0] * n2[0] + n1[1] * n2[1]); return [p[0] + (n1[0] + n2[0]) / k * d, p[1] + (n1[1] + n2[1]) / k * d]; });
  const ar = r => r.reduce((s, p, i) => { const q = r[(i + 1) % r.length]; return s + p[0] * q[1] - q[0] * p[1]; }, 0) / 2;
  const A0 = ar(ring); let ins = null, alt = 0;
  for (const d of [5, 3.5, 2.2, 1.2]) { const r = sposta(-d), k = ar(r) / A0; const ok = k > .03 && k < 1 && r.every((p, i) => { const q = r[(i + 1) % n], a = ring[i], b = ring[(i + 1) % n]; return (q[0] - p[0]) * (b[0] - a[0]) + (q[1] - p[1]) * (b[1] - a[1]) > 0; }); if (ok) { ins = r; alt = d * .55; break; } }
  const top = ins || ring, y1 = h + alt, U_ = [0, 1, 0], k2 = o.lontano ? 6 : 2;
  if (ins) for (let i = 0; i < n; i++) { const p = ring[i], q = ring[(i + 1) % n], r = ins[i], s = ins[(i + 1) % n], dx = q[0] - p[0], dz = q[1] - p[1], L = Math.hypot(dx, dz) || 1, N = [dz / L * .48, .87, -dx / L * .48], x = [0, (rid + i * .21) % 1, k2, seed];
    B.tri([p[0], h, p[1]], [q[0], h, q[1]], [s[0], y1, s[1]], N, N, N, rc, x); B.tri([p[0], h, p[1]], [s[0], y1, s[1]], [r[0], y1, r[1]], N, N, N, rc, x); }
  THREE.ShapeUtils.triangulateShape(top.map(q => V2(q[0], q[1])), []).forEach(t => { const f = i => [top[i][0], y1, top[i][1]]; B.tri(f(t[0]), f(t[1]), f(t[2]), U_, U_, U_, rc, [0, rid, k2, seed]); });
}

// ---- facciata della Cattedrale: tre cuspidi, logge, protiro con i leoni ----
function traforo(B, x0, x1, y0, y1, n, z, o = {}) { // parete con arcate vere, fondo scuro, colonnine
  const c = (x1 - x0) / n, a = c / 2 - (o.col || .22), sh = new THREE.Shape(); sh.moveTo(x0, y0); sh.lineTo(x1, y0); sh.lineTo(x1, y1); sh.lineTo(x0, y1); sh.closePath();
  const im = o.im || y1 - a * (o.acuto ? 1.75 : 1.15) - .35;
  for (let i = 0; i < n; i++) { const cx = x0 + c * (i + .5), h = new THREE.Path(), b = y0 + .18; h.moveTo(cx - a, b); h.lineTo(cx + a, b); h.lineTo(cx + a, im);
    if (o.acuto) { h.quadraticCurveTo(cx + a * .95, im + a * 1.05, cx, im + a * 1.7); h.quadraticCurveTo(cx - a * .95, im + a * 1.05, cx - a, im); } else h.absarc(cx, im, a, 0, Math.PI, false);
    h.lineTo(cx - a, b); sh.holes.push(h); }
  B.add(new THREE.ExtrudeGeometry(sh, { depth: .55, bevelEnabled: false, curveSegments: 7 }), M4(0, 0, z), o.c || P.marmo, { k: o.k || 0 });
  B.add(box(x1 - x0, y1 - y0, .1), M4((x0 + x1) / 2, (y0 + y1) / 2, z - .02), o.fondo || P.oltremare, {});
  if (o.colonne !== 0) for (let i = 0; i <= n; i++) { const x = x0 + c * i, r = o.r || .13; if (x - r < x0 - .01 || x + r > x1 + .01) continue;
    B.add(cil(r, r, im - y0 - .3, 8), M4(x, (y0 + im) / 2, z + .72), i % 2 ? P.rosa : P.calce); B.add(tornio([[r, 0], [r * 1.35, .04], [r, .09], [r * 1.2, .16], [r * 2.1, .36], [.01, .37]], 10), M4(x, im - .24, z + .72), P.calce); B.add(box(r * 4.6, .12, r * 4.2), M4(x, im + .18, z + .72), P.marmo); B.add(new THREE.TorusGeometry(r * 1.15, r * .4, 5, 12), M4(x, y0 + .27, z + .72, 1, 1, 1, Math.PI / 2), P.calce); B.add(box(r * 3.4, .2, r * 3.4), M4(x, y0 + .12, z + .72), P.marmo); }
}
function rosone(B, x, y, r, z) {
  B.add(cil(r, r, .2, 28), M4(x, y, z, 1, 1, 1, Math.PI / 2), P.oltremare); B.add(new THREE.TorusGeometry(r, r * .15, 7, 30), M4(x, y, z + .2), P.oro, { oro: 1 }); B.add(new THREE.TorusGeometry(r * .3, r * .09, 6, 16), M4(x, y, z + .2), P.oro, { oro: 1 });
  for (let i = 0; i < 10; i++) { const a = i * Math.PI / 5; B.add(box(r * .72, r * .09, .16), M4(x + Math.cos(a) * r * .62, y + Math.sin(a) * r * .62, z + .16, 1, 1, 1, 0, 0, a), P.calce, { oro: .5 }); }
}
function leone(B, x, z, s) { // marmo rosso di Verona
  const c = '#c4553f', id = .44, q = (g, m, k = c, o) => B.add(g, m, k, o || { id: k === c ? id : undefined });
  q(sfe(.8), M4(x, 1.0, z, .85, .85, 1.45)); q(sfe(.72), M4(x, 1.55, z + 1.05, 1, 1.05, .85), '#a83f30'); q(sfe(.48), M4(x, 1.62, z + 1.55, .9, 1, .9)); q(box(.36, .26, .4), M4(x, 1.45, z + 1.98)); q(sfe(.06), M4(x - .19, 1.75, z + 1.95), P.nero); q(sfe(.06), M4(x + .19, 1.75, z + 1.95), P.nero); q(box(.2, .12, .12), M4(x, 1.6, z + 2.22), P.nero);
  for (const d of [-1, 1]) { q(box(.36, .42, 1.3), M4(x + d * .42, .55, z + 1.5)); q(sfe(.4), M4(x + d * .5, .72, z - .7)); } for (let i = 0; i < 13; i++) { const a = i / 13 * 6.283; q(cono(.25, .72, 5), M4(x + Math.cos(a) * .62, 1.6 + Math.sin(a) * .66, z + 1.12, 1, 1, 1, 0, 0, a - 1.571), i % 2 ? '#8f2f26' : '#d9a53a', { id: .1 + i * .05 }); } q(sfe(.3), M4(x, 1.46, z + 1.92, 1, .75, 1.1)); q(cil(.09, .09, 1.1, 6), M4(x + .5, 1.2, z - 1.25, 1, 1, 1, .5)); B.add(box(2.1, .36, 3.9), M4(x, .18, z + .45), P.marmo);
}
const asta = (B, a, b, r, c, o) => { const A = V3(...a), D = V3(...b), d = D.clone().sub(A), L = d.length(); B.add(cil(r, r, L, 6), new THREE.Matrix4().compose(A.add(D).multiplyScalar(.5), new THREE.Quaternion().setFromUnitVectors(V3(0, 1, 0), d.normalize()), V3(1, 1, 1)), c, o); };
// figurina scolpita: veste, testa, braccia. o.a angolo delle braccia, o.nudo senza veste
function figurina(B, x, y, z, s, c = P.calce, o = {}) {
  B.add(cil(.13 * s, .26 * s, .8 * s, 7), M4(x, y + .4 * s, z), c); B.add(sfe(.15 * s, 9, 7), M4(x, y + .95 * s, z + .02), o.testa || P.carne);
  for (const d of [-1, 1]) B.add(cil(.05 * s, .06 * s, .5 * s, 5), M4(x + d * .19 * s, y + .58 * s, z + .08 * s, 1, 1, 1, 0, 0, d * (o.a ?? .5)), c);
  if (o.aureola) B.add(new THREE.TorusGeometry(.2 * s, .035 * s, 5, 14), M4(x, y + .97 * s, z - .04), P.oro, { oro: 1 });
}
function telamone(B, x, y, z, d) { // uomo seduto sul leone con la colonna sulle spalle
  const v = d < 0 ? '#b9a58c' : '#c9a487', id = .31; B.add(sfe(.42, 12, 9), M4(x, y + .45, z, 1, 1.15, .85), v, { id }); B.add(sfe(.25, 12, 9), M4(x, y + 1.0, z + .28), P.carne, { id: id + .1 }); B.add(sfe(.24, 9, 7), M4(x, y + (d < 0 ? .84 : 1.1), z + .32, 1, d < 0 ? .9 : .6, .8), d < 0 ? P.calce : P.bruno, { id: id + .2 });
  for (const e of [-1, 1]) { B.add(sfe(.03, 5, 4), M4(x + e * .09, y + 1.03, z + .53), P.nero); asta(B, [x + e * .4, y + .75, z + .05], [x + e * .58, y + 1.15, z + .1], .1, v); asta(B, [x + e * .58, y + 1.15, z + .1], [x + e * .3, y + 1.45, z], .09, P.carne); asta(B, [x + e * .2, y + .15, z + .2], [x + e * .42, y + .2, z + .75], .14, v); asta(B, [x + e * .42, y + .2, z + .75], [x + e * .36, y - .3, z + .8], .1, P.carne); }
  B.add(box(.95, .16, .8), M4(x, y + 1.5, z - .05), P.calce);
}
function grifo(B, x, z, d) { const c = '#c77a62', id = .52; B.add(box(1.5, .5, 2.6), M4(x, .25, z), P.marmo); B.add(sfe(.6, 12, 9), M4(x, 1.05, z - .1, .8, .85, 1.5), c, { id }); B.add(cil(.24, .42, 1, 9), M4(x, 1.6, z + .7, 1, 1, 1, .35), c, { id }); B.add(sfe(.32, 12, 9), M4(x, 2.12, z + .95), c, { id: id + .1 }); B.add(cono(.15, .42, 6), M4(x, 2.04, z + 1.33, 1, 1, 1, 1.9), P.ocra);
  for (const e of [-1, 1]) { B.add(cono(.09, .32, 4), M4(x + e * .17, 2.46, z + .85), c); B.add(sfe(.05, 6, 5), M4(x + e * .2, 2.2, z + 1.18), P.nero); B.add(box(.24, .34, 1), M4(x + e * .34, .66, z + .85), c, { id }); for (let j = 0; j < 4; j++) B.add(sfe(.34, 8, 6), M4(x + e * .5, 1.35 + j * .13, z - .15 - j * .24, .22, .62, 1, -.5), j % 2 ? '#a85a48' : '#d99a80'); } }
// una campata, dal basso: parete a fasce bianche e rosa, loggia tonda, archi a punta con oculo, seconda loggia,
// quattro finestroni strombati, cuspide con oculo e loggetta che sale a gradini. Misure prese dalle fotografie.
const TUFO = '#a98f6c';
function ogiva(cx, y, a, h, sp) { // arco a punta: un anello di mezza larghezza a, alto h, spesso sp
  const q = (s, a, h, r) => { const f = r ? -1 : 1; s.moveTo(cx - a * f, y); s.bezierCurveTo(cx - a * f, y + h * .5, cx - a * .45 * f, y + h * .82, cx, y + h); s.bezierCurveTo(cx + a * .45 * f, y + h * .82, cx + a * f, y + h * .5, cx + a * f, y); };
  const s = new THREE.Shape(); q(s, a, h); s.closePath(); if (sp) { const p = new THREE.Path(); q(p, a - sp, h - sp * 1.5, 1); p.closePath(); s.holes.push(p); } return s; }
const estr = (s, d) => new THREE.ExtrudeGeometry(s, { depth: d, bevelEnabled: false, curveSegments: 8 });
function oculo(B, x, y, r, z, petali = 8) { B.add(new THREE.CircleGeometry(r, 26), M4(x, y, z), P.nero); B.add(new THREE.TorusGeometry(r * 1.35, r * .22, 7, 28), M4(x, y, z + .06), P.calce); B.add(new THREE.TorusGeometry(r, r * .13, 6, 26), M4(x, y, z + .06), P.marmo);
  for (let i = 0; i < petali; i++) { const a = (i + .5) / petali * 6.2832; B.add(cono(r * .13, r * .5, 4), M4(x + Math.cos(a) * r * .74, y + Math.sin(a) * r * .74, z + .06, 1, 1, .4, 0, 0, a + 1.571), P.calce); } }
function campata(B, a, b, z, mid) {
  const cx = (a + b) / 2, w = b - a, t = w / 3, U0 = 23.4, AP = 27.7;
  B.add(box(w, 8.4, .5), M4(cx, 4.2, z), P.marmo);
  for (let r = 0; r < 12; r++) { let x = a, q = 0; while (x < b - .05) { const l = Math.min(b - x, 1.1 + rnd(r * 7.3 + q * 3.1 + cx) * 2.1), k = rnd(r * 3.7 + q * 9.1 + cx * 2); if (!(mid && x + l > -3.9 && x < 3.9)) B.add(box(l - .05, .64, .06), M4(x + l / 2, .4 + r * .69, z + .27), k < .42 ? P.rosa : k < .8 ? P.marmo : '#d9b8a4', { k: 4 }); x += l; q++; } }
  B.add(box(w, .2, .5), M4(cx, 8.45, z + .3), P.calce); for (let x = a + .4; x < b - .2; x += .85) B.add(box(.16, .2, .25), M4(x, 8.26, z + .42), P.calce);
  // prima loggia, tonda, con le mascherine fra gli archi
  traforo(B, a, b, 8.5, 11.4, 9, z, { r: .12, col: .16, fondo: TUFO, c: P.rosa }); for (let i = 1; i < 9; i++) if (i % 3) { const x = a + w / 9 * i; B.add(sfe(.13, 8, 6), M4(x, 11.0, z + .66), P.calce); for (const e of [-1, 1]) B.add(sfe(.025, 4, 3), M4(x + e * .05, 11.03, z + .78), P.nero); }
  // archi a punta con l'oculo
  B.add(box(w, 3.4, .5), M4(cx, 13.0, z + .22), '#e6c3b2', { k: 4 });
  for (let i = 0; i < 3; i++) { const x = a + t * (i + .5); B.add(estr(ogiva(x, 11.35, t / 2 - .08, 2.75, .3), .4), M4(0, 0, z + .45), P.calce); B.add(estr(ogiva(x, 11.35, t / 2 - .42, 2.25, .1), .22), M4(0, 0, z + .45), P.rosa); oculo(B, x, 12.45, .46, z + .5); }
  for (let i = 0; i <= 3; i++) { const x = a + t * i + (i === 0 ? .18 : i === 3 ? -.18 : 0); if (!(mid && (i === 1 || i === 2))) B.add(cil(.23, .25, 8.4, 9), M4(x, 4.2, z + .35), P.calce); B.add(cil(.2, .2, 2.7, 9), M4(x, 9.8, z + .6), P.calce); B.add(cono(.36, .5, 8), M4(x, 11.2, z + .68, 1, 1, 1, Math.PI), P.marmo); B.add(box(.34, .7, .3), M4(x, 11.75, z + .8), P.calce); for (const e of [-.11, .11]) B.add(cil(.08, .08, 2.4, 6), M4(x + e, 13.3, z + .72), P.calce); }
  B.add(box(w + .2, .3, .9), M4(cx, 14.75, z + .42), P.calce); for (let x = a + .25; x < b - .1; x += .4) B.add(box(.2, .2, .05), M4(x, 14.5, z + .5, 1, 1, 1, 0, 0, .785), P.marmo);
  // seconda loggia, a punta appena accennata
  traforo(B, a, b, 14.95, 17.75, 9, z, { acuto: 1, r: .1, col: .15, fondo: TUFO, c: P.calce }); for (const i of [3, 6]) for (const e of [-.15, .15]) B.add(cil(.09, .09, 1.7, 7), M4(a + w / 9 * i + e, 15.9, z + .76), P.calce);
  B.add(box(w + .2, .28, .9), M4(cx, 17.95, z + .42), P.calce);
  // quattro finestroni strombati: cornici una dentro l'altra, bifora e quadrilobo
  const f = w / 4; B.add(box(w, 5.4, .3), M4(cx, 20.7, z - .3), P.marmo); for (let i = 0; i < 4; i++) { const x = a + f * (i + .5); B.add(box(f, 3.4, .1), M4(x, 19.6, z - .1), TUFO);
    for (let j = 0; j < 4; j++) { const r = f / 2 - .02 - j * .22; B.add(estr(ogiva(x, 20.1, r, 1.95 - j * .3, .22), .3), M4(0, 0, z + .5 - j * .17), j % 2 ? P.marmo : P.calce); for (const e of [-1, 1]) { B.add(cil(.1, .1, 1.9, 6), M4(x + e * (r - .12), 19.05, z + .72 - j * .17), j % 2 ? P.marmo : P.calce); B.add(box(.26, .16, .26), M4(x + e * (r - .12), 20.06, z + .72 - j * .17), P.calce); } }
    for (const e of [-.07, .07]) B.add(cil(.06, .06, 1.5, 6), M4(x + e, 18.85, z + .1), P.calce); B.add(box(.36, .14, .24), M4(x, 19.66, z + .1), P.calce); B.add(box(1.5, 1.0, .06), M4(x, 20.24, z - .02), P.calce); for (const [p, q] of [[-.17, 0], [.17, 0], [0, .17], [0, -.17]]) B.add(new THREE.CircleGeometry(.15, 12), M4(x + p, 20.42 + q, z + .03), P.nero); for (const e of [-.38, .38]) B.add(new THREE.CircleGeometry(.26, 14), M4(x + e, 19.86, z + .03), TUFO); }
  // cuspide: parete piena, spiovente, loggetta a gradini, oculo aperto sul cielo
  const g = new THREE.Shape(); g.moveTo(a, 22.0); for (let i = 0; i < 4; i++) { const x0 = a + f * i, r = f / 2 - .02; g.lineTo(x0 + .02, 20.9); g.quadraticCurveTo(x0 + f * .24, 21.95, x0 + f / 2, 22.06); g.quadraticCurveTo(x0 + f * .76, 21.95, x0 + f - .02, 20.9); } g.lineTo(b, U0); g.lineTo(cx, AP); g.lineTo(a, U0); g.closePath(); B.add(estr(g, .55), M4(0, 0, z - .05), P.marmo, { k: 4 });
  for (const e of [-1, 1]) for (const y of [21.6]) { B.add(cil(.09, .09, 2.2, 6), M4(cx + e * f, y + .3, z + .72), P.rosa); }
  oculo(B, cx, 23.5, .95, z + .56, 8);
  const N = 13, p = (w - .5) / N, cima = x => AP - Math.abs(x - cx) / (w / 2) * (AP - U0); for (let i = 0; i < N; i++) { const x = a + .25 + p * (i + .5), y = cima(x) - .72, h = 1.25; B.add(estr(ogiva(x, y - .3, p / 2 - .07, .5), .04), M4(0, 0, z + .52), TUFO); B.add(box(p - .14, h, .04), M4(x, y - .3 - h / 2, z + .54), TUFO); B.add(estr(ogiva(x, y - .3, p / 2 + .02, .62, .12), .16), M4(0, 0, z + .55), i % 2 ? P.rosa : P.calce); B.add(box(p, .12, .3), M4(x, y - .34 - h, z + .66), P.calce); }
  for (let i = 0; i <= N; i++) { const x = a + .25 + p * i, y = Math.min(cima(x - p / 2), cima(x + p / 2)) - 1.0; B.add(cil(.07, .07, 1.2, 6), M4(x, y - .62, z + .72), i % 2 ? P.calce : P.rosa); B.add(box(.22, .13, .22), M4(x, y, z + .72), P.calce); }
  const l = Math.hypot(w / 2, AP - U0), an = Math.atan2(AP - U0, w / 2); for (const d of [-1, 1]) B.add(box(l + .2, .32, 1.05), M4(cx + d * w / 4, (U0 + AP) / 2 + .1, z + .3, 1, 1, 1, 0, 0, -d * an), P.calce); B.add(cil(.12, .2, .5, 7), M4(cx, AP + .4, z + .3), P.calce); B.add(sfe(.2, 8, 6), M4(cx, AP + .75, z + .3), P.calce);
}
function portale(B, x, z) { // porta laterale: stipiti lisci, architrave rosa, lunetta sotto un arco tondo
  B.add(box(1.9, 4.1, .1), M4(x, 2.1, z + .34), P.nero); for (const e of [-1, 1]) { for (let j = 0; j < 3; j++) B.add(box(.72, 1.05, .06), M4(x + e * .45, .85 + j * 1.25, z + .41), '#3b2c25'); B.add(box(.34, 4.3, .4), M4(x + e * 1.12, 2.15, z + .42), P.calce); B.add(cil(.13, .13, 4.1, 7), M4(x + e * 1.42, 2.1, z + .55), P.marmo); B.add(box(.6, .26, .5), M4(x + e * 1.3, 4.32, z + .5), P.calce); }
  B.add(box(2.2, .42, .42), M4(x, 4.3, z + .42), P.rosa); B.add(new THREE.CircleGeometry(1.05, 20, 0, Math.PI), M4(x, 4.52, z + .36), P.azzurrite); for (let j = 0; j < 3; j++) B.add(new THREE.TorusGeometry(1.5 - j * .2, .12, 6, 22, Math.PI), M4(x, 4.5, z + .62 - j * .1), [P.calce, P.rosa, P.marmo][j]); for (let j = 0; j < 9; j++) { const n = (j + .5) / 9 * Math.PI; B.add(sfe(.07, 6, 5), M4(x + Math.cos(n) * 1.3, 4.5 + Math.sin(n) * 1.3, z + .74), P.calce); } }
function clemente(B, x, z) { // monumento a Clemente VIII: lapide, timpano spezzato, busto di bronzo in un tondo
  B.add(box(2.5, 3.3, .25), M4(x, 3.0, z + .4), '#d9a58c'); B.add(box(1.75, 2.5, .08), M4(x, 2.8, z + .55), P.calce); for (let j = 0; j < 9; j++) B.add(box(1.4 - (j % 3) * .12, .07, .03), M4(x, 3.8 - j * .24, z + .6), P.nero); B.add(box(3.0, .24, .5), M4(x, 4.72, z + .5), P.rosa);
  for (const e of [-1, 1]) { B.add(box(1.25, .2, .5), M4(x + e * .95, 5.1, z + .5, 1, 1, 1, 0, 0, -e * .5), P.rosa); B.add(box(.24, 1.6, .3), M4(x + e * 1.12, 3.8, z + .5), P.rosa); } B.add(box(1.1, 1.35, .3), M4(x, 5.75, z + .42), '#d9a58c'); B.add(cil(.48, .48, .1, 22), M4(x, 5.75, z + .6, 1, 1, 1, Math.PI / 2), P.marmo); B.add(sfe(.3, 12, 9), M4(x, 5.58, z + .72, 1.1, .7, .6), '#3d4a3f'); B.add(sfe(.19, 12, 9), M4(x, 5.9, z + .76), '#3d4a3f'); B.add(cono(.1, .3, 5), M4(x, 5.72, z + .9, 1, 1, 1, Math.PI), '#59695a'); B.add(box(1.3, .2, .45), M4(x, 6.5, z + .5), P.rosa); }
function cattedrale(B, ring) {
  casa(B, ring, 20, { muro: '#cf7a55', k: 4, seed: 3 });
  const S = [[-18.7, -7.4], [-6, 6], [7.4, 18.7]], z = .25; S.forEach(([a, b], i) => campata(B, a, b, z, i === 1)); portale(B, -9.28, z); portale(B, 9.28, z); clemente(B, -13.05, z);
  // quattro pilastri: i due centrali finiscono in un'edicola, quelli d'angolo sono fasci di colonnine
  [-19.35, -6.7, 6.7, 19.35].forEach((x, i) => { const c = i % 3, H = c ? 24.6 : 23.4; B.add(box(1.4, H, 1.5), M4(x, H / 2, z + .3), P.marmo); for (let r = 0; r < 13; r++) if (r % 3 !== 1) B.add(box(1.42, .64, 1.52), M4(x, .4 + r * .69, z + .3), r % 3 ? P.calce : P.rosa, { k: 4 }); for (const y of [11.5, 14.75, 17.95, H - .1]) B.add(box(1.7, .28, 1.8), M4(x, y, z + .3), P.calce);
    for (const [y, h] of [[13.1, 2.9], [16.35, 2.8], [19.4, 2.4]]) for (let j = 0; j < 4; j++) B.add(cil(.12, .12, h, 6), M4(x - .5 + j * .333, y, z + 1.1), j % 2 ? P.marmo : P.calce);
    if (c) { B.add(box(1.1, 1.7, 1.1), M4(x, H + .9, z + .3), P.calce); B.add(box(.5, 1.1, .1), M4(x, H + .85, z + .88), TUFO); B.add(cono(.95, 1.5, 4), M4(x, H + 2.4, z + .3, 1, 1, 1, 0, Math.PI / 4), P.marmo); B.add(sfe(.14, 7, 5), M4(x, H + 3.2, z + .3), P.calce); } });
  // protiro
  const pz = z + .4, z0 = z; for (const d of [-1, 1]) { const x = d * 3.35; leone(B, x, pz + 2.4, d); telamone(B, x, 2.0, pz + 2.75, d); B.add(cil(.34, .36, 2.35, 12), M4(x, 4.68, pz + 2.7), P.rosa); for (let j = 0; j < 7; j++) B.add(new THREE.TorusGeometry(.36, .05, 5, 14), M4(x, 3.65 + j * .33, pz + 2.7, 1, 1, 1, 1.35, 0, 0), P.calce); B.add(cil(.62, .36, .7, 8), M4(x, 6.1, pz + 2.7), P.oro, { oro: 1 }); B.add(box(1.2, .35, 3.4), M4(x, 6.6, pz + 1.6), P.calce); }
  for (let i = 0; i < 4; i++) { const r = 2.5 - i * .34; B.add(new THREE.TorusGeometry(r, .17, 6, 22, Math.PI), M4(0, 5.1, pz + .75 - i * .16), i % 2 ? P.oro : [P.rosa, , P.verderame][i] || P.rosa, { oro: i % 2 }); for (const d of [-1, 1]) B.add(cil(.15, .15, 4.6, 8), M4(d * r, 2.7, pz + .75 - i * .16), i % 2 ? P.calce : P.rosa); }
  B.add(box(5, 5, .2), M4(0, 2.6, pz + .02), '#3a2130'); B.add(new THREE.CircleGeometry(1.55, 20, 0, Math.PI), M4(0, 5.15, pz + .3), P.oltremare); B.add(box(3.3, .3, .5), M4(0, 5.05, pz + .3), P.calce);
  for (const d of [-1, 1]) { B.add(box(1.42, 4.3, .16), M4(d * .76, 2.5, pz + .18), '#7c3f28'); for (let j = 0; j < 4; j++) B.add(box(1, .74, .1), M4(d * .76, 1.1 + j * 1.0, pz + .3), '#99583a'); }
  // San Giorgio nella lunetta
  { const z = pz + .46, c = P.calce, id = .63, q = (g, k, col = c, o) => B.add(g, k, col, o || { id: col === c ? id : undefined });
    q(sfe(.27, 14, 10), M4(-.28, 5.72, z, 1.75, .8, .6)); q(cil(.1, .17, .5, 8), M4(.18, 5.95, z, 1, 1, 1, 0, 0, -.6)); q(sfe(.12, 10, 8), M4(.36, 6.14, z + .02, 1.5, .8, .8)); q(cono(.035, .1, 4), M4(.28, 6.27, z), c); // cavallo
    [[-.62, -.3], [-.5, .15], [.05, .55], [.16, .1]].forEach(([x, r]) => q(cil(.045, .055, .42, 6), M4(x + r * .12, 5.4, z + .04, 1, 1, 1, 0, 0, r))); q(cil(.03, .06, .45, 5), M4(-.82, 5.6, z, 1, 1, 1, 0, 0, -.5), P.bruno); for (let j = 0; j < 5; j++) q(sfe(.055, 6, 5), M4(.03 + j * .06, 5.95 + j * .06, z + .02), P.bruno);
    q(cil(.11, .16, .42, 8), M4(-.26, 6.08, z), P.minio); q(sfe(.11, 10, 8), M4(-.24, 6.4, z), P.carne); q(sfe(.12, 10, 6), M4(-.24, 6.45, z - .01, 1, .75, 1), P.grigio); B.add(new THREE.TorusGeometry(.17, .03, 6, 16), M4(-.24, 6.42, z - .08), P.oro, { oro: 1 }); q(cono(.24, .6, 5), M4(-.5, 6.08, z - .06, 1, 1, .5, 0, 0, -.7), P.lacca); // santo e mantello
    asta(B, [-.3, 6.42, z + .16], [.86, 5.3, z + .16], .028, P.oro, { oro: 1 });
    for (let j = 0; j < 9; j++) { const t = j / 8; q(sfe(.13 - t * .08, 8, 6), M4(.78 - t * .5 + Math.sin(t * 7) * .1, 5.33 + Math.sin(t * 5) * .06, z + .06), P.terraverde, { id: .8 }); } q(sfe(.13, 9, 7), M4(.95, 5.42, z + .08, 1.3, .8, .9), P.verderame); q(cono(.05, .2, 5), M4(1.12, 5.46, z + .08, 1, 1, 1, 0, 0, -1.4), P.minio); for (const d of [0, 1]) q(cono(.13, .42, 3), M4(.72 - d * .2, 5.62, z - .02, 1, 1, .3, 0, 0, .3 + d * .4), P.verderame); }
  const ar = new THREE.Shape(); ar.moveTo(-4, 6.8); ar.lineTo(4, 6.8); ar.lineTo(4, 7.6); ar.lineTo(0, 10.4); ar.lineTo(-4, 7.6); ar.closePath(); const ho = new THREE.Path(); ho.absarc(0, 6.8, 2.55, 0, Math.PI, false); ar.holes.push(ho);
  B.add(new THREE.ExtrudeGeometry(ar, { depth: 3.1, bevelEnabled: false, curveSegments: 14 }), M4(0, 0, pz), P.marmo); for (const d of [-1, 1]) B.add(box(5.0, .34, 3.5), M4(d * 2.05, 9.15, pz + 1.6, 1, 1, 1, 0, 0, -d * .61), P.minio);
  traforo(B, -2.7, 2.7, 10.2, 14.2, 3, pz + 1.3, { acuto: 1, r: .14, c: P.calce }); B.add(box(5.8, .4, 2.4), M4(0, 10.1, pz + 1), P.calce); const pg = new THREE.Shape(); pg.moveTo(-3, 14.2); pg.lineTo(3, 14.2); pg.lineTo(0, 17.4); pg.closePath(); B.add(new THREE.ExtrudeGeometry(pg, { depth: .8, bevelEnabled: false }), M4(0, 0, pz + 1.2), P.marmo); B.add(box(5.4, 4, .1), M4(0, 12.2, pz + .7), P.oltremare);
  { const z = pz + 2.12; const mq = new THREE.Shape(); mq.absellipse(0, 0, .62, .98, 0, 6.2832); B.add(new THREE.ExtrudeGeometry(mq, { depth: .08, bevelEnabled: false, curveSegments: 20 }), M4(0, 15.42, z - .08), P.oltremare); for (let j = 0; j < 22; j++) { const t = j / 22 * 6.283; B.add(sfe(.075, 6, 5), M4(Math.cos(t) * .64, 15.42 + Math.sin(t) * 1, z + .04), P.oro, { oro: 1 }); }
    figurina(B, 0, 14.78, z + .16, 1.15, P.lacca, { a: 1.9, aureola: 1 }); figurina(B, -1.05, 14.45, z + .1, .82, P.oltremare, { a: 1.5, aureola: 1 }); figurina(B, 1.05, 14.45, z + .1, .82, P.verderame, { a: 1.5, aureola: 1 }); figurina(B, -1.72, 14.42, z + .08, .5, P.calce, { a: 2.2 }); figurina(B, 1.72, 14.42, z + .08, .5, P.calce, { a: 2.2 });
    B.add(box(5.7, .95, .3), M4(0, 13.72, z - .02), P.calce); // a sinistra gli eletti, a destra i dannati
    for (let j = 0; j < 7; j++) figurina(B, -2.6 + j * .36, 13.32, z + .22, .72, [P.calce, P.azzurrite, P.calce, P.giallo][j % 4], { a: 1.1, aureola: j === 0 });
    for (let j = 0; j < 6; j++) { figurina(B, .55 + j * .34, 13.32, z + .22, .66, '#c98a6a', { a: 2.4 - (j % 3) * .5 }); B.add(cono(.1, .42 + (j % 2) * .14, 5), M4(.72 + j * .34, 13.5, z + .3), j % 2 ? P.minio : P.ocra); } B.add(sfe(.34, 10, 8), M4(2.62, 13.62, z + .2, .8, 1.1, .7), P.nero); B.add(new THREE.TorusGeometry(.2, .06, 5, 12), M4(2.6, 13.62, z + .46), P.minio); }
  // architrave con la vita di Cristo, profeti negli stipiti, borchie
  B.add(box(4.6, .62, .3), M4(0, 4.72, pz + .5), P.calce); for (let j = 0; j < 8; j++) { const x = -1.96 + j * .56; B.add(box(.5, .52, .06), M4(x, 4.72, pz + .66), [P.oltremare, P.verderame][j % 2]); for (const e of [-.1, .1]) figurina(B, x + e, 4.5, pz + .74, .36, [P.calce, P.minio, P.giallo][(j + (e > 0)) % 3]); }
  for (const d of [-1, 1]) for (let j = 0; j < 2; j++) figurina(B, d * (1.72 + j * .36), 1.6 + j * .5, pz + 1.0 - j * .1, 1.15, [P.lacca, P.azzurrite][j], { a: .9, testa: P.calce });
  for (const d of [-1, 1]) for (let i = 0; i < 3; i++) for (let j = 0; j < 5; j++) B.add(sfe(.055, 6, 5), M4(d * (.28 + i * .48), .62 + j * 1.0, pz + .3), P.oro, { oro: 1 });
  // Alberto d'Este nella sua nicchia, a destra del portale
  B.add(box(1.7, .3, 1), M4(13.05, 3.35, z0 + .7), P.calce); B.add(box(1.35, 3.1, .12), M4(13.05, 5.0, z0 + .32), P.oltremare); for (const d of [-1, 1]) { B.add(cil(.09, .1, 2.7, 8), M4(13.05 + d * .7, 4.85, z0 + .95), P.rosa); B.add(cono(.16, .7, 6), M4(13.05 + d * .7, 6.6, z0 + .95), P.oro, { oro: 1 }); } { const c = new THREE.Shape(); c.moveTo(-.85, 0); c.lineTo(.85, 0); c.lineTo(0, 1.7); c.closePath(); B.add(new THREE.ExtrudeGeometry(c, { depth: .5, bevelEnabled: false }), M4(13.05, 6.25, z0 + .5), P.calce); }
  B.add(tornio([[.02, 0], [.5, 0], [.4, .8], [.34, 1.4], [.2, 1.62], [.02, 1.62]], 16), M4(13.05, 3.5, z0 + .85), '#8d6a4c'); B.add(sfe(.24, 12, 9), M4(13.05, 5.34, z0 + .88), P.carne); B.add(cil(.44, .46, .07, 16), M4(13.05, 5.52, z0 + .88), P.bruno); B.add(sfe(.25, 10, 7), M4(13.05, 5.56, z0 + .88, 1, .7, 1), P.bruno); asta(B, [13.52, 3.5, z0 + 1.2], [13.46, 5.6, z0 + 1.15], .045, P.ocra); B.add(sfe(.09, 7, 5), M4(12.9, 5.0, z0 + 1.2), P.calce); for (const d of [-1, 1]) B.add(sfe(.035, 5, 4), M4(13.05 + d * .08, 5.37, z0 + 1.1), P.nero);
  // Madonna Ferrara: testa romana sopra la porta di destra
  B.add(cil(.78, .78, .2, 24), M4(9.28, 6.9, z0 + .95, 1, 1, 1, Math.PI / 2), P.verderame); B.add(new THREE.TorusGeometry(.8, .1, 7, 26), M4(9.28, 6.9, z0 + 1.05), P.calce); B.add(sfe(.36, 16, 12), M4(9.28, 6.95, z0 + 1.2, .85, 1.08, .8), '#e9ddc8'); B.add(cil(.14, .3, .4, 10), M4(9.28, 6.48, z0 + 1.15), '#e9ddc8'); for (let i = 0; i < 9; i++) { const a = i / 8 * Math.PI; B.add(sfe(.12, 8, 6), M4(9.28 + Math.cos(a) * .34, 7.0 + Math.sin(a) * .36, z0 + 1.2), '#cdb99a'); } for (const d of [-1, 1]) B.add(sfe(.04, 5, 4), M4(9.28 + d * .12, 6.98, z0 + 1.49), P.nero); B.add(box(.14, .035, .04), M4(9.28, 6.78, z0 + 1.48), P.lacca); B.add(cono(.05, .16, 4), M4(9.28, 6.9, z0 + 1.51), '#e9ddc8');
  grifo(B, 18.2, 3.6, 1); grifo(B, -18.2, 3.6, -1);
  for (const d of [-1, 1]) B.add(box(4.5, .35, 1.4), M4(d * 1.5, 15.95, pz + 1.6, 1, 1, 1, 0, 0, -d * .82), P.oro, { oro: 1 });
  B.add(cil(.3, .55, 2, 10), M4(0, 11.5, pz + 1.4), P.azzurrite); B.add(sfe(.3), M4(0, 12.75, pz + 1.4), P.carne); B.add(new THREE.TorusGeometry(.45, .07, 5, 16), M4(0, 12.8, pz + 1.25), P.oro, { oro: 1 });
  B.add(box(40.6, .22, 2.3), M4(0, .11, 1.15), P.grigio); B.add(box(9.6, .22, 5.2), M4(0, .12, 2.6), P.grigio);
}

const OST = []; // ostacoli tondi {x,z,r} o rettangolari {x,z,a,b,ry} (mezze misure)
function comignoli(B) { VICINI.forEach((v, i) => { if (v[0]) return; const h = Math.min(v[1] / 10, 19); for (let j = 2; j < Math.min(v.length, 18); j += 4) { const m = v.length - 2; let sx = 0, sz = 0; for (let q = 2; q < v.length; q += 2) { sx += v[q]; sz += v[q + 1]; } sx /= m / 2; sz /= m / 2; const x = (v[j] * .78 + sx * .22) / 10, z = (v[j + 1] * .78 + sz * .22) / 10; if (Math.hypot(x, z - 14) > 75 || z > 36) continue; B.add(box(.9, 2.6, .9), M4(x, h + 1.6, z), P.mattone); B.add(box(1.25, .3, 1.25), M4(x, h + 2.9, z), P.calce); B.add(cono(.6, .7, 4), M4(x, h + 3.4, z, 1, 1, 1, 0, .785), P.minio); } }); }
function bici(B, x, z, ry, c) { const T = p => { const s = Math.sin(ry), k = Math.cos(ry); return [x + p[0] * k + p[2] * s, p[1], z - p[0] * s + p[2] * k]; }, a = (p, q, r, col) => asta(B, T(p), T(q), r, col); const [r1, r2] = [T([-.85, .6, 0]), T([.85, .6, 0])];
  for (const w of [r1, r2]) { B.add(new THREE.TorusGeometry(.56, .06, 6, 20), M4(...w, 1, 1, 1, 0, ry), P.nero); B.add(new THREE.TorusGeometry(.1, .05, 5, 8), M4(...w, 1, 1, 1, 0, ry), P.oro, { oro: 1 }); } for (let i = 0; i < 4; i++) { const n = i * .785, s = Math.sin(n) * .54, k = Math.cos(n) * .54; for (const o of [-.85, .85]) a([o - k, .6 - s, 0], [o + k, .6 + s, 0], .013, P.grigio); }
  a([-.85, .6, 0], [-.25, .55, 0], .05, c); a([-.25, .55, 0], [-.42, 1.35, 0], .05, c); a([-.85, .6, 0], [-.4, 1.25, 0], .04, c); a([-.25, .55, 0], [.55, 1.25, 0], .05, c); a([-.4, 1.2, 0], [.55, 1.25, 0], .05, c); a([.85, .6, 0], [.5, 1.5, 0], .05, c); a([.5, 1.5, -.32], [.5, 1.5, .32], .04, P.nero); B.add(sfe(.2, 9, 6), M4(...T([-.45, 1.42, 0]), 1.3, .45, .8, 0, ry), P.bruno); B.add(box(.42, .3, .5), M4(...T([.85, 1.32, 0]), 1, 1, 1, 0, ry), '#c79a5a'); }
function lampione(B, x, z) { OST.push({ x, z, r: .42 }); B.add(cil(.3, .42, .5, 8), M4(x, .25, z), P.marmo); B.add(cil(.08, .13, 4.4, 8), M4(x, 2.6, z), P.nero); B.add(new THREE.TorusGeometry(.18, .05, 5, 12), M4(x, 1.4, z, 1, 1, 1, Math.PI / 2), P.oro, { oro: 1 }); B.add(cil(.36, .22, .72, 6), M4(x, 5.1, z), P.giallo); B.add(cono(.5, .5, 6), M4(x, 5.7, z), P.lacca); B.add(sfe(.12, 8, 6), M4(x, 6, z), P.oro, { oro: 1 }); }
function banco(B, x, z, c1, c2, merce) { OST.push({ x, z, a: .95, b: 1.95, ry: 0 }); B.add(box(1.7, .16, 3.6), M4(x, 1.25, z), '#8a5636'); B.add(box(1.5, 1.1, 3.4), M4(x, .6, z), '#a86b43'); for (let i = 0; i < 6; i++) B.add(box(.05, 1.05, .08), M4(x + .78, .6, z - 1.5 + i * .6), P.bruno); for (const a of [-.8, .8]) for (const b of [-1.75, 1.75]) B.add(cil(.06, .06, a > 0 ? 3.2 : 3.9, 6), M4(x + a, a > 0 ? 1.6 : 1.95, z + b), P.bruno);
  for (let i = 0; i < 8; i++) { B.add(box(2.35, .08, .48), M4(x + .1, 3.5, z - 1.68 + i * .48, 1, 1, 1, 0, 0, -.40), i % 2 ? c1 : c2); B.add(cil(.24, .24, .06, 12), M4(x + 1.19, 3.0, z - 1.68 + i * .48, 1, 1, 1, 0, 0, Math.PI / 2), i % 2 ? c1 : c2); }
  if (merce === 'frutta') { const f = ['#d8452a', '#f3ead6', '#7fa24a', '#f3ead6']; for (let k = 0; k < 4; k++) { const Z = z - 1.3 + k * .86; B.add(cil(.42, .32, .34, 10), M4(x + .3, 1.48, Z), '#c79a5a'); for (let i = 0; i < 9; i++) { const a = i * 2.4, r = .1 * Math.sqrt(i); B.add(sfe(.13, 8, 6), M4(x + .3 + Math.cos(a) * r, 1.72 + (i < 4 ? .1 : 0), Z + Math.sin(a) * r), f[k]); } } }
  else { const f = [P.oltremare, P.lacca, P.giallo, P.verderame, P.viola, P.rosa]; for (let k = 0; k < 6; k++) { B.add(cil(.19, .19, 1.3, 12), M4(x + .1, 1.52, z - 1.4 + k * .55, 1, 1, 1, 0, 0, Math.PI / 2), f[k]); if (k % 2) B.add(box(.05, .8, .42), M4(x + .9, 1.0, z - 1.4 + k * .55), f[k], { k: 5, ext: [5, 8] }); } } }
function arredo(B) {
  [[-18, 4.2], [18.6, 4.2], [-4.5, 20.5], [14.5, 24.5]].forEach(p => lampione(B, ...p));
  banco(B, -20.9, 9.8, P.lacca, P.calce, 'stoffa'); banco(B, -20.9, 18.6, P.verderame, P.calce, 'frutta');
  [P.lacca, P.oltremare, P.verderame, P.ocra, P.viola].forEach((c, i) => bici(B, 26.3, 25.2 + i * 1.35, .12 - (i % 2) * .2, c)); OST.push({ x: 26.3, z: 27.9, a: 1.5, b: 3.2, ry: 0 });
  // cartello dell'articolo 9
  OST.push({ x: -12.5, z: 16.5, r: .6 }); for (const d of [-.7, .7]) B.add(cil(.07, .09, 2.3, 6), M4(-12.5 + d, 1.15, 16.5), P.bruno); B.add(box(2.1, 1.3, .12), M4(-12.5, 2.0, 16.5, 1, 1, 1, -.12), P.verderame); B.add(box(1.85, 1.05, .06), M4(-12.5, 2.0, 16.58, 1, 1, 1, -.12), P.calce); for (let i = 0; i < 4; i++) B.add(box(1.4 - (i === 3 ? .6 : 0), .07, .04), M4(i === 3 ? -12.8 : -12.5, 2.3 - i * .2, 16.62, 1, 1, 1, -.12), i ? P.bruno : P.lacca);
  // sacco delle briciole
  OST.push({ x: 4.5, z: 16.5, r: .6 }); B.add(tornio([[.02, 0], [.5, .02], [.58, .35], [.44, .8], [.3, .92], [.42, 1.08], [.36, 1.1], [.02, 1.0]], 16), M4(4.5, 0, 16.5), '#c9a875'); B.add(new THREE.TorusGeometry(.32, .05, 6, 14), M4(4.5, .92, 16.5, 1, 1, 1, Math.PI / 2), P.lacca); for (let i = 0; i < 14; i++) B.add(sfe(.05, 5, 4), M4(4.5 + Math.cos(i * 2.4) * (.6 + i * .06), .05, 16.5 + Math.sin(i * 2.4) * (.6 + i * .06)), P.giallo);
  // gatto che dorme sui gradini
  const G = '#d98a3f'; B.add(sfe(.42, 14, 10), M4(7.6, .5, 2.0, 1.25, .62, .95), G, { id: .37 }); B.add(sfe(.24, 12, 9), M4(8.05, .55, 2.25), G, { id: .39 }); for (const d of [-.12, .12]) B.add(cono(.09, .18, 4), M4(8.05 + d, .8, 2.23), G, { id: .39 }); B.add(new THREE.TorusGeometry(.42, .085, 6, 16, 3.4), M4(7.62, .34, 2.1, 1, 1, 1, Math.PI / 2, 0, .3), '#b86a2a'); for (let i = 0; i < 4; i++) B.add(box(.05, .06, .5), M4(7.3 + i * .16, .76 - Math.abs(i - 1.5) * .03, 2.0), '#a85a22'); B.add(sfe(.035, 5, 4), M4(8.05, .54, 2.49), P.rosa);
  // ciuffi d'erba e fiori lungo i bordi, foglie sparse
  for (let i = 0; i < 90; i++) { const l = i % 3, t = rnd(i * 2.3), x = l === 0 ? -23.2 + rnd(i) * .7 : l === 1 ? -20 + t * 47 : 28.6 + rnd(i) * .6, z = l === 1 ? (rnd(i + 5) > .5 ? 35.4 + rnd(i) : 2.6 + rnd(i) * .2) : 3 + t * 31; if (l === 1 && z < 5 && Math.abs(x) < 6) continue; for (let j = 0; j < 4; j++) B.add(cono(.05, .3 + rnd(i + j) * .3, 3), M4(x + (rnd(i * 3 + j) - .5) * .4, .16, z + (rnd(i * 5 + j) - .5) * .4, 1, 1, 1, (rnd(j + i) - .5) * .6, 0, (rnd(j * 7 + i) - .5) * .6), j % 2 ? '#6f9150' : P.terraverde); if (i % 4 === 0) B.add(sfe(.08, 6, 5), M4(x, .42, z), [P.minio, P.giallo, P.azzurrite][i % 3]); }
  // drappi alle finestre del palazzo a ovest
  for (let i = 0; i < 4; i++) { const z = 4 + i * 7.2, c = [P.lacca, P.oltremare, P.verderame, P.lacca][i]; asta(B, [-23.95, 8.6, z - 1], [-23.95, 8.6, z + 1], .07, P.oro, { oro: 1 }); B.add(box(.08, 3.2, 1.7), M4(-23.75, 7, z), c, { k: 5, ext: [6, 9] }); B.add(cono(.85, .8, 4), M4(-23.75, 5.1, z, .06, 1, 1, Math.PI), c); }
}
// in alta quota al posto dei piccioni ci sono i gracchi: neri, becco giallo, zampe rosse
function piccione(mat, bianco, gracchio) { const g = new THREE.Group(), c = gracchio ? '#33323c' : bianco ? P.calce : '#8f97a8', B = new Impasto(); B.add(sfe(.2, 12, 9), M4(0, .3, 0, .85, .85, 1.45), c, { id: .22 }); B.add(sfe(.13, 10, 8), M4(0, .5, .22), gracchio ? '#2b2a34' : bianco ? P.calce : '#5f7f86', { id: .27 }); B.add(sfe(.11, 9, 7), M4(0, .4, .17, 1.1, 1.2, 1), gracchio ? '#33323c' : bianco ? P.calce : '#6f8f7a', { id: .27 }); B.add(cono(.04, .13, 5), M4(0, .49, .38, 1, 1, 1, 1.57), gracchio ? '#f0c02c' : P.ocra); B.add(box(.2, .04, .3), M4(0, .32, -.36, 1, 1, 1, .15), gracchio ? '#24232c' : bianco ? P.grigio : '#5a6172'); for (const d of [-1, 1]) { B.add(sfe(.022, 5, 4), M4(d * .1, .53, .28), P.minio); B.add(cil(.018, .018, .16, 4), M4(d * .07, .08, .02), P.minio); } g.add(B.mesh(mat));
  const ala = d => { const A = new Impasto(1); A.add(sfe(.2, 9, 6), M4(d * .17, 0, -.03, 1.15, .16, 1.3), gracchio ? '#2b2a34' : bianco ? '#e8e2d4' : '#747d90', { id: .5 }); A.add(box(.26, .035, .07), M4(d * .18, .02, -.16), P.nero); const m = A.mesh(mat); m.position.set(d * .1, .38, 0); g.add(m); return m; }; g.userData = { a: ala(-1), b: ala(1) }; return g; }
function piazza(mat) {
  const B = new Impasto(), col = [];
  VICINI.forEach((v, i) => { const r = []; for (let j = 2; j < v.length; j += 2) r.push([v[j] / 10, v[j + 1] / 10]); if (v[0]) cattedrale(B, r); else casa(B, r, Math.min(v[1] / 10, 19), { seed: i + 1 }); col.push(r); });
  LONTANI.forEach((v, i) => { const r = []; for (let j = 0; j < v.length; j += 2) r.push([v[j] / 2, v[j + 1] / 2]); casa(B, r, 7 + rnd(i + 40) * 8, { seed: i + 300, lontano: 1 }); });
  // suolo fitto, perché il foglio si possa piegare
  const g = new THREE.RingGeometry(0, 460, 90, 90); g.rotateX(-Math.PI / 2); B.add(g, M4(0, 0, 14), P.calce, { k: 3, id: .5 });
  comignoli(B);
  // paracarri ai bordi della zona
  for (const [x, z] of [[-22, 3], [-22, 12], [-22, 21], [-22, 30], [28.6, 18], [28.6, 26], [28.6, 34], [20, 35.4], [10, 35.4], [-1, 35.4], [-12, 35.4]]) { OST.push({ x, z, r: .45 }); B.add(cil(.32, .42, 1.2, 8), M4(x, .6, z), P.marmo); B.add(sfe(.34, 10, 7), M4(x, 1.35, z), P.oro, { oro: 1 }); }
  arredo(B);
  return { mesh: B.mesh(mat), col };
}

// ---- personaggi: figure tornite come pezzi di scacchi, panneggi a pieghe ----
const pieghe = (n, k, y1) => G => { const a = G.attributes.position; for (let i = 0; i < a.count; i++) { const x = a.getX(i), y = a.getY(i), z = a.getZ(i), r = Math.hypot(x, z), t = Math.max(0, 1 - y / y1); if (r < .02) continue; const f = 1 + k * t * Math.cos(Math.atan2(z, x) * n); a.setX(i, x * f); a.setZ(i, z * f); } };
function volto(B, y, r, o = {}) {
  B.add(sfe(r, 18, 14), M4(0, y, 0, .92, 1.08, 1), P.carne, { id: .31 }); B.add(cono(r * .2, r * .62, 6), M4(0, y - r * .04, r * 1.05, 1, 1, 1, .42), P.carne, { id: .33 });
  for (const d of [-1, 1]) { B.add(sfe(r * .17, 8, 6), M4(d * r * .36, y + r * .16, r * .86, 1.35, .75, .5), P.calce, { id: .5 }); B.add(sfe(r * .1, 8, 6), M4(d * r * .36, y + r * .15, r * .95), P.nero, { id: .9 }); B.add(box(r * .42, r * .07, r * .1), M4(d * r * .37, y + r * .42, r * .87, 1, 1, 1, 0, 0, d * .05), o.cig || P.bruno); B.add(sfe(r * .19, 8, 6), M4(d * r * .52, y - r * .2, r * .74, 1, .7, .4), '#e39a84', { id: .31 }); }
  B.add(box(r * .36, r * .07, r * .08), M4(0, y - r * .46, r * .9), P.lacca);
}
// borso(), paggio(), maurelio(): in figure.js

// ---- cartigli: nastri di pergamena con la scritta ----
function cartiglio(st, righe, o = {}) {
  const cv = document.createElement('canvas'), W = o.w || 512, H = o.h || 160; cv.width = W; cv.height = H; const x = cv.getContext('2d');
  const T = new THREE.CanvasTexture(cv); T.anisotropy = 4; const mat = st.matTex(T, 0);
  const L = o.L || 3.4, A = L * H / W, geo = new THREE.PlaneGeometry(L, A, 28, 1), n = geo.attributes.position.count, pa = geo.attributes.position; const fill = (k, a) => geo.setAttribute(k, new THREE.Float32BufferAttribute(Array.from({ length: n }, () => a).flat(), a.length)); fill('col', hex(o.c || P.calce)); fill('aux', [0, nid(), 0, 0]); fill('ext', [0, 0]);
  for (let i = 0; i < n; i++) { const t = pa.getX(i) / L; pa.setZ(i, Math.sin(t * 7) * .10 * (L / 3.4)); pa.setY(i, pa.getY(i) + Math.cos(t * 6.28) * .10); }
  geo.computeVertexNormals();
  const scrivi = (rr, tinta) => { x.clearRect(0, 0, W, H); x.fillStyle = '#fff'; x.beginPath(); x.moveTo(6, 10); x.lineTo(W - 6, 10); x.lineTo(W - H * .28, H / 2); x.lineTo(W - 6, H - 10); x.lineTo(6, H - 10); x.lineTo(H * .28, H / 2); x.closePath(); x.fill(); x.fillStyle = '#000'; x.textAlign = 'center'; x.textBaseline = 'middle'; const n = rr.length; let s = o.px || (n > 1 ? H * .34 : H * .66); do { x.font = `700 ${s}px Jost, serif`; s -= 2; } while (rr.some(r => x.measureText(r).width > W - H * .75)); rr.forEach((r, i) => x.fillText(r, W / 2, H * (i + .5 + (n > 1 ? .12 * (i ? -1 : 1) : 0.03)) / n)); T.needsUpdate = true; if (tinta) { const c = hex(tinta), a = geo.attributes.col; for (let i = 0; i < a.count; i++) a.setXYZ(i, ...c); a.needsUpdate = true; mat.uniforms.uTint.value = 1; } };
  scrivi(righe); const m = new THREE.Mesh(geo, mat); m.frustumCulled = false; m.userData.scrivi = scrivi; m.rotation.order = 'YXZ'; return m;
}

// ---- le quattro stazioni ----
function stazione(mat, tipo) {
  const B = new Impasto(1);
  if (tipo === 'lapide') { B.add(box(2.2, .4, 1.1), M4(0, .2, 0), P.marmo); const s = new THREE.Shape(); s.moveTo(-.9, 0); s.lineTo(.9, 0); s.lineTo(.9, 2); s.absarc(0, 2, .9, 0, Math.PI, false); s.closePath(); B.add(new THREE.ExtrudeGeometry(s, { depth: .4, bevelEnabled: false }), M4(0, .4, -.2), P.rosa); for (let i = 0; i < 5; i++) B.add(box(1.2 - (i === 4 ? .5 : 0), .08, .05), M4(i === 4 ? -.25 : 0, 2.5 - i * .34, .22), P.bruno); B.add(new THREE.TorusGeometry(.3, .06, 6, 16), M4(0, 2.9, .22), P.oro, { oro: 1 }); }
  if (tipo === 'leggio') { B.add(cil(.7, .95, .4, 8), M4(0, .2, 0), P.bruno); B.add(cil(.16, .22, 1.7, 8), M4(0, 1.2, 0), '#8a5636'); B.add(sfe(.3, 10, 8), M4(0, 1.25, 0), P.oro, { oro: 1 }); B.add(box(2.3, .12, 1.5), M4(0, 2.2, 0, 1, 1, 1, .6), '#8a5636'); for (const d of [-1, 1]) { B.add(box(1.02, .16, 1.3), M4(d * .52, 2.34, .04, 1, 1, 1, .6, 0, d * .08), P.calce); for (let i = 0; i < 6; i++) B.add(box(.7, .02, .04), M4(d * .52, 2.62 - i * .1, -.32 + i * .15, 1, 1, 1, .6), i ? P.bruno : P.lacca); } }
  if (tipo === 'compasso') { B.add(cil(1.7, 1.8, .22, 32), M4(0, .11, 0), P.marmo); B.add(cil(1.35, 1.35, .1, 32), M4(0, .25, 0), P.verderame); for (let i = 0; i < 8; i++) { const a = i * Math.PI / 4; B.add(cono(i % 2 ? .16 : .24, i % 2 ? .8 : 1.2, 4), M4(Math.sin(a) * .62, .32, Math.cos(a) * .62, 1, 1, .3, Math.PI / 2, 0, 0).premultiply(M4()), i % 2 ? P.lacca : P.oro, { oro: i % 2 ? 0 : 1 }); } for (const d of [-1, 1]) B.add(cil(.06, .06, 2.7, 6), M4(d * .42, 1.6, -.9, 1, 1, 1, 0, 0, d * .28), '#8a5636'); B.add(box(1.7, 1.25, .1), M4(0, 2.3, -.75, 1, 1, 1, -.12), P.calce); for (const d of [-1, 0, 1]) B.add(cono(.24, .5, 3), M4(d * .5, 2.3, -.68, 1, 1, .2), P.minio); }
  if (tipo === 'arazzo') { for (const d of [-1, 1]) { B.add(cil(.12, .15, 5, 8), M4(d * 2.1, 2.5, 0), P.lacca); B.add(sfe(.26, 10, 7), M4(d * 2.1, 5.1, 0), P.oro, { oro: 1 }); B.add(box(.8, .2, .8), M4(d * 2.1, .1, 0), P.marmo); } B.add(cil(.08, .08, 4.4, 6), M4(0, 4.6, 0, 1, 1, 1, 0, 0, Math.PI / 2), P.oro, { oro: 1 }); B.add(box(3.7, 3.1, .08), M4(0, 3, 0), P.oltremare); for (let i = 0; i < 12; i++) { const x = (i % 4 - 1.5) * .88, y = 4 - Math.floor(i / 4) * 1; B.add(box(.76, .86, .06), M4(x, y, .06), [P.minio, P.verderame, P.giallo, P.azzurrite, P.rosa, P.terraverde][(i * 5) % 6]); B.add(sfe(.17, 9, 7), M4(x + (i % 3 - 1) * .1, y + .12, .12, 1, 1, .4), i % 2 ? P.oro : P.calce, { oro: i % 2 }); B.add(cono(.24, .4, 6), M4(x + (i % 3 - 1) * .1, y - .2, .12, 1, 1, .4), [P.lacca, P.oltremare, P.viola][i % 3]); } }
  return B.mesh(mat);
}
function tondo(mat, col) { const B = new Impasto(1); B.add(cil(1.5, 1.6, .16, 30), M4(0, .08, 0), P.calce); B.add(cil(1.22, 1.22, .08, 30), M4(0, .18, 0), col); for (let i = 0; i < 8; i++) { const a = i * Math.PI / 4; B.add(sfe(.3, 9, 6), M4(Math.cos(a) * .68, .2, Math.sin(a) * .68, 1, .28, 1), P.calce); } B.add(sfe(.32, 10, 7), M4(0, .22, 0, 1, .4, 1), P.oro, { oro: 1 }); return B.mesh(mat); }
function filo(mat, acqua) { // filo d'oro fra due punti: nastro tubolare aggiornato a mano
  const N = 26, R = 5, g = new THREE.BufferGeometry(), p = new Float32Array((N + 1) * R * 3), n = new Float32Array((N + 1) * R * 3), ix = []; for (let i = 0; i < N; i++) for (let j = 0; j < R; j++) { const a = i * R + j, b = i * R + (j + 1) % R; ix.push(a, a + R, b, b, a + R, b + R); }
  g.setIndex(ix); g.setAttribute('position', new THREE.BufferAttribute(p, 3)); g.setAttribute('normal', new THREE.BufferAttribute(n, 3)); const c = (N + 1) * R, f = (k, a) => g.setAttribute(k, new THREE.Float32BufferAttribute(Array.from({ length: c }, () => a).flat(), a.length)); f('col', hex(acqua ? '#3f8fc4' : P.oro)); f('aux', [acqua ? 0 : 1, .77, 8, 0]); f('uv', [0, 0]); f('ext', [0, 0]);
  const m = new THREE.Mesh(g, mat); m.frustumCulled = false;
  m.userData.tendi = (a, b, arco, r = .08) => { const L = Math.hypot(b.x - a.x, b.z - a.z) || .01, dx = (b.x - a.x) / L, dz = (b.z - a.z) / L; for (let i = 0; i <= N; i++) { const t = i / N, h = 4 * t * (1 - t), x = a.x + (b.x - a.x) * t, z = a.z + (b.z - a.z) * t, y = a.y + (b.y - a.y) * t + h * arco; for (let j = 0; j < R; j++) { const an = j / R * 6.283, s = Math.cos(an), u = Math.sin(an), k = (i * R + j) * 3; n[k] = -dz * s; n[k + 1] = u; n[k + 2] = dx * s; p[k] = x - dz * s * r; p[k + 1] = y + u * r; p[k + 2] = z + dx * s * r; } } g.attributes.position.needsUpdate = g.attributes.normal.needsUpdate = true; };
  return m;
}

// ---- oggetti delle sei lingue ----
function mulino(mat) { const g = new THREE.Group(), B = new Impasto(1); B.add(box(2.2, 2.6, 2.4), M4(-.6, 1.6, 0), '#b9794e'); B.add(cono(2.1, 1.7, 4), M4(-.6, 3.75, 0, 1, 1, 1, 0, .785), P.minio); B.add(box(.7, 1.3, .1), M4(-.6, 1.0, 1.24), P.bruno); B.add(box(3.4, .35, 3.2), M4(0, .17, 0), P.bruno); B.add(cil(.12, .12, 2.4, 8), M4(.9, 1.9, 0, 1, 1, 1, 0, 0, 1.571), P.nero); g.add(B.mesh(mat));
  const R = new Impasto(1); R.add(new THREE.TorusGeometry(1.45, .1, 6, 24), M4(0, 0, 0, 1, 1, 1, 0, 1.571), '#8a5636'); for (let i = 0; i < 10; i++) { const a = i * .628; R.add(box(.7, .42, .1), M4(0, Math.sin(a) * 1.5, Math.cos(a) * 1.5, 1, 1, 1, -a + 1.571), '#c79a5a'); R.add(box(.1, 1.4, .1), M4(0, Math.sin(a) * .7, Math.cos(a) * .7, 1, 1, 1, -a + 1.571), '#8a5636'); } const m = R.mesh(mat); m.position.set(1.35, 1.75, 0); g.add(m); g.userData.ruota = m; return g; }

// ---- gli oggetti di interazione della tappa 1-1 (dati/lingue: cibi, detti, superstizioni, musiche, artigianato, bevande) ----
// cibi: l'aglio di Voghiera, una testa grande con la sua treccia
function aglioVoghiera(mat) { const g = new THREE.Group(), B = new Impasto(1); for (let i = 0; i < 7; i++) { const a = i * .8976; B.add(sfe(.62, 14, 12), M4(Math.sin(a) * .5, .78, Math.cos(a) * .5, .82, 1.18, .82), i % 2 ? '#fff6e6' : '#f3e2ea', { id: .1 + i * .13 }); } B.add(tornio([[.74, 1.2], [.42, 1.62], [.17, 2.05], [.13, 2.7], [.02, 2.75]], 16), null, '#efe3c4'); B.add(cil(.42, .3, .12, 14), M4(0, .1, 0), '#a98458'); for (let i = 0; i < 9; i++) { const a = i * .7; asta(B, [Math.cos(a) * .25, .08, Math.sin(a) * .25], [Math.cos(a) * .62, -.02, Math.sin(a) * .62], .03, '#a98458'); }
  for (const d of [-1, 1]) for (let i = 0; i < 4; i++) B.add(sfe(.27 - i * .02, 10, 8), M4(d * (1.12 + (i % 2) * .16), .3 + i * .42, .35, 1, 1.05, 1), i % 2 ? '#f3e2ea' : '#fff6e6'); for (const d of [-1, 1]) asta(B, [d * 1.2, 1.5, .35], [d * .2, 2.5, .05], .06, '#8fa86a'); for (let i = 0; i < 3; i++) asta(B, [0, 2.6, 0], [(i - 1) * .4, 3.15, 0], .05, P.terraverde); g.add(B.mesh(mat)); return g; }
// superstizioni: l'ambra contro il mal di gola, collana sul collo di un busto romano
function ambraGola(mat) { const g = new THREE.Group(), B = new Impasto(1); B.add(tornio([[.02, 0], [.62, 0], [.62, .18], [.4, .3], [.36, .7], [.5, .8], [.02, .82]], 20), null, P.marmo); B.add(sfe(.98, 18, 12), M4(0, 1.15, -.05, 1.05, .52, .62), '#e6d9c4', { id: .2 }); B.add(cil(.25, .34, .7, 14), M4(0, 1.75, 0), '#e6d9c4', { id: .24 }); volto(B, 2.42, .42); B.add(sfe(.47, 16, 12), M4(0, 2.5, -.07, 1, .98, .95), '#7a4a2c', { id: .15, mod: G => { const a = G.attributes.position; for (let i = 0; i < a.count; i++) if (a.getZ(i) > .08) a.setZ(i, .08); } }); B.add(sfe(.2, 10, 8), M4(0, 2.75, -.42), '#7a4a2c');
  for (let i = 0; i < 13; i++) { const t = (i - 6) / 6, y = 1.5 - (1 - t * t) * .42, r = .13 + .12 * (1 - Math.abs(t)); B.add(sfe(r, 11, 9), M4(t * .62, y, .34 + (1 - t * t) * .34), i % 2 ? '#e8922a' : '#f2b545', { oro: i % 2 ? 0 : .5 }); } g.add(B.mesh(mat)); return g; }
// musiche: la musica estiva di Belriguardo, un liuto sotto il sole
function liutoEstate(mat) { const g = new THREE.Group(), B = new Impasto(1); B.add(sfe(1, 22, 16), M4(0, 1.12, -.05, .86, 1.12, .42), '#c98a45', { id: .2, mod: G => { const a = G.attributes.position; for (let i = 0; i < a.count; i++) if (a.getZ(i) > .05) a.setZ(i, .05); } }); B.add(cil(.24, .24, .03, 18), M4(0, 1.32, .08, 1, 1, 1, 1.571), P.nero); B.add(new THREE.TorusGeometry(.27, .035, 6, 20), M4(0, 1.32, .1), P.oro, { oro: .5 }); B.add(box(.5, .08, .08), M4(0, .55, .1), P.bruno); B.add(box(.24, 1.35, .13), M4(0, 2.75, .02), P.bruno); B.add(box(.27, .75, .12), M4(0, 3.55, -.28, 1, 1, 1, -.95), '#8a5636'); for (let i = 0; i < 4; i++) { asta(B, [-.075 + i * .05, .55, .16], [-.075 + i * .05, 3.4, .11], .012, P.calce); for (const d of [-1, 1]) B.add(sfe(.06, 6, 5), M4(d * .19, 3.45 + i * .06, -.14 - i * .12), P.nero); } for (let i = 0; i < 6; i++) B.add(box(.26, .03, .15), M4(0, 2.25 + i * .19, .03), P.calce);
  B.add(sfe(.38, 16, 12), M4(-1.25, 3.0, -.3), P.giallo, { oro: .5 }); for (let i = 0; i < 12; i++) { const a = i * .5236; B.add(cono(.1, .36, 5), M4(-1.25 + Math.cos(a) * .62, 3.0 + Math.sin(a) * .62, -.3, 1, 1, 1, 0, 0, a - 1.571), i % 2 ? P.minio : P.ocra); } asta(B, [-1.25, 0, -.35], [-1.25, 2.6, -.35], .05, P.bruno); g.add(B.mesh(mat)); return g; }
// artigianato: le fornaci romane di Voghenza, la cupola accesa e i vasi
function fornace(mat) { const g = new THREE.Group(), B = new Impasto(1); B.add(tornio([[1.42, 0], [1.42, .7], [1.3, 1.25], [.95, 1.85], [.42, 2.25], [.34, 2.3], [.34, 2.85], [.44, 2.9], [.44, 3.02], [.24, 3.02], [.24, 2.3]], 26), null, '#c0573a'); for (const y of [.35, .8, 1.25]) B.add(new THREE.TorusGeometry(1.44 - Math.max(0, y - .7) * .28, .035, 5, 26), M4(0, y, 0, 1, 1, 1, 1.571), '#8a3a26'); B.add(cil(.6, .6, .16, 18), M4(0, .72, 1.35, 1, 1, 1, 1.571), P.calce); B.add(cil(.47, .47, .18, 18), M4(0, .72, 1.37, 1, 1, 1, 1.571), P.nero); for (const [x, h, c] of [[-.2, .5, P.minio], [.02, .72, '#f2a030'], [.22, .48, P.minio], [.02, .42, P.giallo]]) B.add(cono(.15, h, 7), M4(x, .4 + h / 2, 1.48 + (c === P.giallo ? .06 : 0)), c);
  for (const [x, z, s] of [[1.35, 1.1, .5], [-1.35, 1.15, .42]]) { B.add(tornio([[.02, 0], [.42, .02], [.72, .5], [.62, 1.0], [.34, 1.25], [.46, 1.45], [.36, 1.45], [.28, 1.25], [.02, 1.1]], 18), M4(x, 0, z, s), '#d9813f'); } g.add(B.mesh(mat)); return g; }
// bevande: l'acqua del Po, una brocca che la versa nella coppa
function acquaPo(mat) { const g = new THREE.Group(), B = new Impasto(1); B.add(cil(.62, .8, 1.15, 14), M4(.55, .58, -.1), P.marmo); B.add(tornio([[.02, 0], [.3, .02], [.66, .55], [.6, 1.05], [.24, 1.45], [.2, 1.75], [.36, 1.95], [.27, 1.95], [.12, 1.7]], 20), M4(.68, 1.35, -.1, 1, 1, 1, 0, 0, .72), '#c96a35'); B.add(new THREE.TorusGeometry(.64, .05, 6, 22), M4(.33, 1.75, -.1, 1, 1, 1, 1.571, .72), P.nero); B.add(new THREE.TorusGeometry(.42, .07, 6, 16, 3.6), M4(.38, 2.75, -.1, 1, 1, 1, 0, 0, -.55), P.nero);
  B.add(tornio([[.02, 0], [.42, 0], [.42, .1], [.12, .2], [.12, .5], [.72, .9], [.78, 1.12], [.68, 1.1], [.02, .85]], 22), M4(-1.0, 0, .15), P.nero); B.add(cil(.67, .67, .05, 22), M4(-1.0, 1.05, .15), P.azzurrite); const c = new THREE.CatmullRomCurve3([V3(-.62, 2.72, -.05), V3(-.9, 2.5, .03), V3(-1.0, 1.9, .1), V3(-1.0, 1.06, .15)]); B.add(new THREE.TubeGeometry(c, 16, .13, 9), null, '#5fa3d6'); for (let i = 0; i < 5; i++) B.add(sfe(.08, 7, 5), M4(-1.0 + Math.cos(i * 1.25) * .3, 1.2 + (i % 2) * .16, .15 + Math.sin(i * 1.25) * .3), '#8cc4ea'); g.add(B.mesh(mat)); return g; }
// stendardo nel colore della disciplina, con la figura e il nome
function stendardo(st, col, ico, nome) {
  const g = new THREE.Group(), B = new Impasto(1); B.add(cil(.3, .4, .3, 10), M4(0, .15, 0), P.marmo); B.add(cil(.08, .09, 6.2, 8), M4(0, 3.1, 0), P.bruno); B.add(cil(.07, .07, 3.5, 7), M4(0, 6.0, .1, 1, 1, 1, 0, 0, 1.571), P.bruno); for (const d of [-1, 1]) B.add(sfe(.15, 8, 6), M4(d * 1.78, 6.0, .1), P.oro, { oro: .5 }); B.add(cono(.17, .5, 6), M4(0, 6.4, 0), P.oro, { oro: .5 });
  const t = new THREE.Group(), T = new Impasto(1); T.add(box(3.1, 3.4, .06), M4(0, -1.7, 0), col); for (let i = 0; i < 4; i++) T.add(cono(.385, .5, 4), M4(-1.16 + i * .775, -3.62, 0, 1, 1, .12, Math.PI, .785), col); t.add(T.mesh(st.mat));
  const cv = document.createElement('canvas'); cv.width = 512; cv.height = 576; const x = cv.getContext('2d'), X = new THREE.CanvasTexture(cv); X.anisotropy = 8; const q = new THREE.PlaneGeometry(2.75, 3.09), n = q.attributes.position.count, f = (k, a) => q.setAttribute(k, new THREE.Float32BufferAttribute(Array.from({ length: n }, () => a).flat(), a.length)); f('col', hex('#ffffff')); f('aux', [0, .42, 0, 0]); f('ext', [0, 0]); const m = new THREE.Mesh(q, st.matTex(X, 0)); m.position.set(0, -1.7, .06); m.frustumCulled = false; t.add(m);
  g.dipingi = k => icoInchiostro(k, im => { x.fillStyle = '#fff'; x.fillRect(0, 0, 512, 576); x.drawImage(im, 66, 14, 380, 380); x.fillStyle = '#000'; x.textAlign = 'center'; let s = 118; do x.font = `700 ${s -= 2}px Jost, serif`; while (x.measureText(nome).width > 470); x.fillText(nome, 256, 510); X.needsUpdate = true; }); g.dipingi(ico);
  t.position.set(0, 6.0, .22); t.rotation.x = -.5; g.add(t); return g;
}
// il telo che copre l'elemento finché la prova non è superata
function telo(mat, col) { const B = new Impasto(1); B.add(tornio([[1.95, .02], [1.78, .1], [1.5, .8], [1.3, 1.7], [1.1, 2.4], [.7, 2.85], [.25, 3.02], [.01, 3.05]], 44), null, col, { mod: pieghe(11, .11, 2.6) }); B.add(tornio([[2.02, .02], [1.9, .1], [1.86, .28]], 44), null, '#ffffff', { mod: pieghe(11, .11, 2.6) }); return B.mesh(mat); }
function pedana(mat, col) { const B = new Impasto(1); B.add(cil(2.5, 2.6, .16, 36), M4(0, .08, 0), '#ffffff'); B.add(cil(2.3, 2.3, .05, 36), M4(0, .18, 0), col); B.add(cil(1.75, 1.75, .05, 32), M4(0, .2, 0), '#ffffff'); B.add(cil(1.6, 1.6, .05, 32), M4(0, .22, 0), col); return B.mesh(mat); }
