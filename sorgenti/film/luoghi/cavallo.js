// ===== IL CAVALLO DI LEONARDO: il modello di creta, alto piu' di sette metri, nel cortile di sforzesco.js. La forma segue i disegni di Windsor (cavallo al passo); misure e impalcatura sono immaginate =====
const CVL = new THREE.Group();
{ const B = new Impasto(true), m = M4, C = '#c9a182', C2 = '#b98d6e', LE = '#8a6340', e = (x, y, z, a, b, c, rz = 0, col = C) => B.add(sfe(1, 30, 20), m(x, y, z, a, b, c, 0, 0, rz), col, { id: .3 });
  // stanga conica fra due punti
  const st2 = (p, q, r1, r2, col = C) => { const d = [q[0] - p[0], q[1] - p[1]], L = Math.hypot(...d); B.add(cil(r2, r1, L, 20), m((p[0] + q[0]) / 2, (p[1] + q[1]) / 2, p[2], 1, 1, 1, 0, 0, Math.atan2(-d[0], d[1])), col, { id: .3 }); B.add(sfe(r2, 16, 12), m(q[0], q[1], q[2]), col, { id: .3 }); };
  e(0, 4.35, 0, 1.75, 1.0, .88); e(1.05, 4.5, 0, 1.0, 1.02, .90); e(-1.15, 4.45, 0, .95, 1.08, .86);
  st2([-1.5, 4.8, 0], [-2.45, 6.35, 0], .82, .44); st2([-1.35, 4.5, 0], [-2.2, 5.9, 0], .8, .5); e(-2.62, 6.38, 0, .52, .42, .34, .5); st2([-2.75, 6.3, 0], [-3.35, 5.55, 0], .33, .21); for (const d of [-1, 1]) { B.add(cono(.11, .42, 10), m(-2.35, 6.92, d * .17, 1, 1, 1, 0, 0, -.15), C); B.add(sfe(.06, 10, 8), m(-2.82, 6.42, d * .29), '#4a3428'); }
  for (let i = 0; i < 11; i++) { const u = i / 10; e(-2.15 + u * 1.15, 6.72 - u * 1.45 + .12 * Math.sin(u * 3), 0, .20, .32, .17, .5, C2); }
  for (const [x, z, k] of [[-1.35, .42, 'su'], [-1.2, -.42, 'giu'], [1.45, .42, 'av'], [1.6, -.42, 'in']]) { if (k === 'su') { st2([x, 3.9, z], [x - .62, 2.75, z], .40, .24); st2([x - .62, 2.75, z], [x - .30, 1.65, z], .22, .15); e(x - .42, 1.5, z, .24, .17, .20, .3, C2); } else { const g = k === 'av' ? .38 : k === 'in' ? -.35 : -.1; st2([x, 3.9, z], [x + (k === 'giu' ? 0 : .22), 2.1, z], k === 'giu' ? .38 : .52, .22); st2([x + (k === 'giu' ? 0 : .22), 2.1, z], [x + g, .75, z], .20, .15); B.add(cil(.17, .27, .34, 16), m(x + g - .06, .62, z), C2); } }
  for (let i = 0; i < 12; i++) { const u = i / 11; e(1.95 + .62 * Math.sin(u * 2.0), 4.9 - u * 2.5, 0, .24 - .08 * u, .34, .22 - .08 * u, .3, C2); }
  B.add(box(5.6, .45, 2.2), m(0, .22, 0), '#a9927a'); B.add(box(5.9, .12, 2.5), m(0, .06, 0), '#927d68');
  for (const x of [-3.3, -.3, 2.7]) B.add(cil(.07, .07, 6.2, 8), m(x, 3.1, -1.6), LE); for (const y of [2.2, 4.6]) { B.add(cil(.05, .05, 6.4, 8), m(-.3, y, -1.6, 1, 1, 1, 0, 0, Math.PI / 2), LE); B.add(box(6.4, .08, .5), m(-.3, y + .1, -1.8), '#a67c52'); }
  { const S = 9; for (const d of [-.22, .22]) B.add(cil(.05, .05, 5.3, 8), m(3.05 + d, 2.55, .55, 1, 1, 1, -.22), LE); for (let i = 0; i < S; i++) B.add(cil(.035, .035, .44, 6), m(3.05, .4 + i * .54, 1.05 - i * .118, 1, 1, 1, 0, 0, Math.PI / 2), LE); }
  CVL.add(B.mesh(st.mat)); SFO.add(CVL); }
const cavallo = (x, z, ry = 0) => { sforzesco(); CVL.position.set(x, 0, z); CVL.rotation.y = ry; };
