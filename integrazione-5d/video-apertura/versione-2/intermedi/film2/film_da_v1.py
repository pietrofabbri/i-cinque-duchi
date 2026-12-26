s=open('/home/user/film/film.js').read()
def r(a,b,n=1):
    global s
    assert s.count(a)>=1,a[:80];s=s.replace(a,b)
# via la sala e la notte vecchie: ora sono in Blender
i=s.index("// ---- la sala del 1471 ----");j=s.index("// ---- la piazza: che cosa si vede ----");s=s[:i]+s[j:]
i=s.index("function papa(mat)");j=s.index("const SOLE0");s=s[:i]+s[j:]
i=s.index("function sala(t, crono");j=s.index("// ---- il libro ----");s=s[:i]+s[j:]
i=s.index("  [6, t => { sala(");j=s.index("  [7, t => { piazzaVuota(); PIC.forEach(p => p.g.visible = t > 3.4)");s=s[:i]+"  [6, t => {}], [4.6, t => {}], [7.2, t => {}], [6, t => {}],\n"+s[j:]
# vita nei personaggi
r("function salta(x, z, ry, passo, q, o = {}) {","function salta(x, z, ry, passo, q, o = {}) { vivi(PAG_, U.uT.value, passo, q, { cigli: .01, ...o }); ")
r("function cammina(b, x, z, ry, passo, q, o = {}) { const u = b.userData,","function cammina(b, x, z, ry, passo, q, o = {}) { vivi(b, U.uT.value, passo, q, o); const u = b.userData,")
r("X.drawImage(cv, 0, 0, FW, FH); }\nfunction velo","X.imageSmoothingQuality = 'high'; X.drawImage(cv, 0, 0, FW, FH); }\nfunction velo")
r("st.scala = 1 / 1.5; st.misura(FW, FH); }\nconst gru","st.scala = RIS; st.misura(FW, FH); }\nconst gru");r("st.scala = 1 / 1.5; st.misura(FW, FH); S.fase","st.scala = RIS; st.misura(FW, FH); await new Promise(r => { const f = () => FIG_MOT.pronto ? r() : setTimeout(f, 50); f(); }); S.fase")
r("const TAU = Math.PI * 2;","const TAU = Math.PI * 2, RIS = 1.6 / 1.5;")
# la Macchia: inchiostro lucido
r("function mostro(","""{ const g = new THREE.SphereGeometry(1, 120, 80), n = g.attributes.position.count, f = (k, v) => g.setAttribute(k, new THREE.BufferAttribute(new Float32Array(n * v.length).map((_, i) => v[i % v.length]), v.length)); f('col', [.10, .085, .17]); f('aux', [0, 1, 20, 1]); f('ext', [7, 0]); const m = new THREE.Mesh(g, figMat({ value: new THREE.Vector4() })); m.frustumCulled = false; m.userData.base = g.attributes.position.array.slice(); MAC.remove(MAC.userData.m); MAC.add(m); MAC.userData.m = m; m.renderOrder = -1;
  const V_ = MAC.children[0]; MAC.remove(V_); const E = new THREE.Group(), sf = (r, col, x, y, z, sx = 1, sy = 1, sz = 1, tipo = 1) => { const q = new THREE.SphereGeometry(r, 48, 32), c = q.attributes.position.count, h = (k, v) => q.setAttribute(k, new THREE.BufferAttribute(new Float32Array(c * v.length).map((_, i) => v[i % v.length]), v.length)); h('col', col); h('aux', [0, 1, 20, 1]); h('ext', [tipo, 0]); const w = new THREE.Mesh(q, figMat({ value: new THREE.Vector4() })); w.frustumCulled = false; w.position.set(x, y, z); w.scale.set(sx, sy, sz); return w; };
  E.userData.o = [-1, 1].map(d => { const o = new THREE.Group(), p = new THREE.Group(); o.add(sf(.19, [.95, .92, .84], 0, 0, 0)); p.add(sf(.115, [.86, .30, .10], 0, 0, .112, 1, 1, .72), sf(.058, [.03, .02, .05], 0, 0, .178, .8, 1.25, .5)); o.add(p); const l = new THREE.Group(), z = sf(.212, [.12, .10, .20], 0, 0, 0, 1, 1, 1, 7); z.geometry.setIndex([...z.geometry.index.array].filter((_, i) => i < 48 * 6 * 13)); z.rotation.z = -d * .34; l.add(z); o.add(l); o.userData = { p, l, d }; E.add(o); return o; }); MAC.add(E); MAC.userData.E = E; }
function mostro(""");i=s.index("const E = MAC.children[1], bl");j=s.index("}\nfunction scia",i);s=s[:i]+"""const bl = Math.max(0, 1 - Math.abs(t % 2.7 - .1) / .1); MAC.userData.E.userData.o.forEach(e => { const u = e.userData, X_ = u.d * .36, Y = .62, Z = .69, f = 1 + .13 * Math.sin(X_ * 4 + t * 3.1) + .11 * Math.sin(Z * 5 - t * 2.6 + Y * 3) + .07 * Math.sin(Y * 8 + t * 5); e.position.set(X_ * f, Y * f, Z * f); u.p.rotation.set(.12 + (o.rx || 0), (o.gx || 0) * .35 + Math.sin(t * 1.7) * .12, 0); u.l.rotation.x = bl * .95; }); """+s[j:]
open('film2.js','w').write(s)
