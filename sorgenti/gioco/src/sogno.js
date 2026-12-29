// ===== IL FILO DELLE CARD E IL SOGNO DI BORSO =====
// Una card si prende solo se si hanno già quelle uguali (stessa disciplina) di tutte le tappe prima.
// Se manca, la card resta in attesa. Borso si addormenta, cammina all'indietro lungo il filo e recupera quelle mancanti, una tappa alla volta.
// Per ogni tappa nuova basta aggiungere una voce a TAPPE (loggia.js): qui non cambia niente.
const leggiM = (k, d) => { try { return JSON.parse(localStorage.getItem(k)) || d; } catch (e) { return d; } };
const sogni = n => leggiM(`${RADICE}${n}-sogni`, {});
const haCarta = (n, k) => !!(leggiM(`${RADICE}${n}-v4`, []).includes(k) || (leggiM(`${RADICE}${n}-carte`, {}).extra || {})[k] || sogni(n)[k]);
const mancano = k => { const r = []; if (k !== 'PAG') for (let n = TAP - 1; n > 0; n--) if (TAPPE[n] && !haCarta(n, k)) r.push(n); return r; }; // dalla più vicina alla più lontana
const fatta = c => !!(S.fatti[c.k] || S.extra[c.k] || sogni(TAP)[c.k]), inAttesa = c => fatta(c) && mancano(c.k).length > 0;
const nomeC = (n, k) => TAPPE[n].CARTE.find(c => c.k === k).n;
const chiede = k => { const m = mancano(k); return m.length === 1 ? `Prima serve la card «${nomeC(m[0], k)}», della tappa ${TAPPE[m[0]].sigla}.` : `Prima servono ${m.length} card delle tappe precedenti.`; };
// il filo disegnato sotto ogni card: un nodo per tappa
const filoHtml = k => TAP < 2 || k === 'PAG' ? '' : `<span class="filo">${Array.from({ length: TAP }, (_, i) => `<i class="${i + 1 === TAP || haCarta(i + 1, k) ? 'p' : ''}"></i>`).join('')}</span>`;
function cartaAttesa(c) { return `<div class="card attesa" style="--c:${colC(c)}"><div class="fig" style="background-image:url(${c.foto || (I[c.k] || {}).foto || ''})"></div><b>${c.n}</b><p>${(m => m.length === 1 ? `Manca «${nomeC(m[0], c.k)}», ${TAPPE[m[0]].sigla}` : `Mancano ${m.length} card`)(mancano(c.k))}</p>${filoHtml(c.k)}<span class="gr_">in attesa</span></div>`; }

let SG = null; // il sogno in corso
const SX = 19, IX = -15, LUN = 7; // partenza, isola, secondi per riavvolgere
const velo = f => { const v = $('#velo'); v.classList.add('on'); setTimeout(() => { f(); setTimeout(() => v.classList.remove('on'), 120); }, 520); };
function sogna(k) {
  if (S.sogno || G || S.fase !== 'gioco') return; const m = mancano(k); if (!m.length) return; if (S.mappa) mappa(); if (S.facc) esciFacciata(); if ($('#album').classList.contains('on')) chiudiAlbum();
  S.blocco = true; S.via = null; S.agisci = 0; meta(''); $('#nota').className = ''; au.suona('oro');
  velo(() => { SG = { k, m, i: 0, prima: { vis: scena.children.map(o => [o, o.visible]), spot: U.uSpot.value.map(q => q.clone()), oro: U.uGold.value, sky: st.pu.uSky.value, draw: U.uDraw.value, x: PL.x, z: PL.z, ry: PL.ry } }; S.sogno = 1; scena.children.forEach(o => o.visible = false); RAD.classList.add('insogno'); st.pu.uSogno.value = 1; U.uGold.value = 0; st.pu.uSky.value = 0; U.uDraw.value = 420; B0.visible = true; tappaSogno(); });
}
function tappaSogno() {
  if (SG.g) { scena.remove(SG.g); SG.g.traverse(o => o.geometry && o.geometry.dispose()); }
  const n = SG.n = SG.m[SG.i], T_ = TAPPE[n], k = SG.k, base = I[k] || {}, g = SG.g = new THREE.Group(), col = colC({ k }); scena.add(g); SG.p = 0; SG.tira = 0; SG.fase = 'filo'; SG.nodo = 0;
  U.uSpot.value.forEach(q => q.set(0, 0, -20, 0));
  // il filo: va dall'isola a Borso, così riavvolgendolo si accorcia dalla parte di Borso
  SG.via = new THREE.CatmullRomCurve3(Array.from({ length: 9 }, (_, i) => { const u = i / 8; return V3(mix(IX + 4.2, SX, u), .9 + Math.sin(u * 9) * 1.15 * Math.sin(u * Math.PI), Math.sin(u * 6.5) * 2.2 * Math.sin(u * Math.PI)); }));
  { const B = new Impasto(1), t = new THREE.TubeGeometry(SG.via, 220, .075, 6); B.add(t, null, P.oro, { oro: 1, id: .5, k: 8 }); SG.filo = B.mesh(st.mat); g.add(SG.filo); }
  { const B = new Impasto(1); B.add(sfe(.4, 16, 12), null, P.oro, { oro: 1, id: .5, k: 8 }); for (let i = 0; i < 7; i++) B.add(new THREE.TorusGeometry(.4, .045, 5, 22), M4(0, 0, 0, 1, 1, 1, i * .9, i * 1.7, 0), i % 2 ? P.giallo : P.ocra, { id: .1 + i * .11, k: 8 }); SG.gom = B.mesh(st.mat); g.add(SG.gom); }
  // cose che galleggiano lungo la strada: case capovolte, nuvole, luna
  { const B = new Impasto(); for (let i = 0; i < 9; i++) { const x = 24 - i * 5.6, su = i % 2, z = su ? -9 - rnd(i) * 5 : -6 - rnd(i) * 3, y = su ? 9 + rnd(i + 3) * 3 : -4.5 - rnd(i) * 2, s = su ? -1 : 1; B.add(box(2.6, 3, 2.2), M4(x, y, z, 1, 1, 1, 0, rnd(i) * .8, (rnd(i + 5) - .5) * .5), CASE[i % CASE.length]); B.add(cono(2.2, 1.5, 4), M4(x, y + s * 2.2, z, 1, 1, 1, su ? Math.PI : 0, .785 + rnd(i) * .8, 0), P.minio); for (const d of [-.6, .6]) B.add(box(.5, .9, .1), M4(x + d, y, z + 1.3), P.nero); } g.add(B.mesh(st.mat)); }
  { const B = new Impasto(1); const l = new THREE.Shape(); l.absarc(0, 0, 3, .6, 5.7, false); l.absarc(1.5, 0, 2.25, 5.35, .95, true); B.add(estr(l, .5), M4(7, 11.5, -16, 1, 1, 1, 0, 0, .5), '#f7e7a8', { k: 8 }); for (let i = 0; i < 7; i++) for (let j = 0; j < 4; j++) B.add(sfe(.9 - Math.abs(j - 1.5) * .22, 10, 7), M4(22 - i * 6.4 + j * .95, (i % 2 ? 6.8 : -2.4) + rnd(i) * 1.6 + (j % 2) * .2, -4.5 - (i % 3) * 2, 1, .55, .7), '#c9d3f2', { id: .2, k: 8 }); g.add(B.mesh(st.mat)); }
  // l'isola: il luogo della tappa passata, in piccolo
  { const B = new Impasto(); B.add(cil(4.6, 3.6, .8, 26), M4(IX, -.55, 0), P.calce); B.add(cono(3.6, 4, 9), M4(IX, -2.95, 0, 1, 1, 1, Math.PI), '#b9794e'); g.add(B.mesh(st.mat)); if (!T_.geo) { const C = new Impasto(); T_.luogo(C); T_.geo = C.geo(); } const l = new THREE.Mesh(T_.geo.clone(), st.mat); l.frustumCulled = false; l.scale.setScalar(T_.scala); l.position.set(IX, -.15, -2.6); g.add(l); }
  // l'elemento di quella tappa, sotto il telo se è una lingua
  const w = new THREE.Group(); w.position.set(IX, -.05, .9); g.add(w); const e = SG.e = { k, i: base.i ?? 0, i8: k === 'COST' || k === 'CAT', n: base.n || 'Il luogo', c: col, ax: IX, az: .9, x: IX, z: .9, y: 4, p: T_.PRV[k], ico: T_.ico[k], sigla: k === 'INF' ? 'dato' : 's' + k, g: [w, {}, { dipingi() { } }], b: document.createElement('button'), riv: 0, alza: 0 }; e.b.append(document.createElement('i'));
  const [f, sc] = T_.modelli[k]; w.add(pedana(st.mat, col)); e.m = f(st.mat); e.m.scale.setScalar(sc); e.m.position.y = .1; w.add(e.m); fotografaS(T_, k, e);
  if (e.i && !e.i8) { e.telo = telo(st.mat, col); e.telo.position.y = .16; e.telo.scale.setScalar(1.05); w.add(e.telo); e.m.visible = false; }
  SG.cx = SX; SG.t = 0; testoS(); passoSogno(.001, 1);
}
function fotografaS(T_, k, e) { const c0 = T_.CARTE.find(c => c.k === k); if (!c0.foto) { const cat = k === 'CAT', q = U.uSpot.value[10], z = q.clone(), so = st.pu.uSogno.value; q.set(0, 0, 460, 460); st.pu.uSogno.value = 0; B0.visible = false; cam.position.set(IX - .5, cat ? 3.4 : 3.4, .9 + (cat ? 8.4 : 6.6)); cam.lookAt(IX, cat ? 1.9 : 1.9, .9 - (cat ? 3 : 0)); st.disegna(scena, cam); const c = document.createElement('canvas'), l = Math.min(cv.width, cv.height) * .74; c.width = c.height = 260; c.getContext('2d').drawImage(cv, (cv.width - l) / 2, (cv.height - l) / 2, l, l, 0, 0, 260, 260); c0.foto = c.toDataURL('image/jpeg', .9); q.copy(z); st.pu.uSogno.value = so; B0.visible = true; } e.foto = c0.foto; }
function testoS() { const T_ = TAPPE[SG.n]; $('#sg b').textContent = SG.fase === 'filo' ? `${EROE} sogna` : 'Il filo è ripreso'; $('#sg p').textContent = `Il filo porta alla tappa ${T_.sigla}: ${T_.nome}.`; $('#sgT').textContent = SG.p > 0 ? 'Riavvolgi' : 'Tieni premuto e riavvolgi il filo'; }
const tiraS = v => { if (SG && !G && SG.fase === 'filo') SG.tira = v; };
{ const b = $('#sgT'); b.onpointerdown = e => { e.preventDefault(); try { b.setPointerCapture(e.pointerId); } catch (_) { } tiraS(1); }; b.onpointerup = b.onpointercancel = () => tiraS(0); b.oncontextmenu = e => e.preventDefault(); $('#sgE').onclick = () => sveglia(false); }
cv.addEventListener('pointerdown', () => tiraS(1)); for (const n of ['pointerup', 'pointercancel', 'pointerleave']) cv.addEventListener(n, () => tiraS(0));
function tastoSogno(k, giu) { if ([' ', 'arrowleft', 'a', 'enter'].includes(k)) tiraS(giu); if (giu && k === 'escape') sveglia(false); }
function passoSogno(dt, subito) {
  S.t += dt; U.uT.value = S.t; if (!SG) return; SG.t += dt; const e = SG.e, bu = B0.userData;
  if (SG.fase === 'filo' && SG.tira && !G) { SG.p = Math.min(1, SG.p + dt / LUN); const nn = Math.floor(SG.p * 22); if (nn > SG.nodo) { SG.nodo = nn; au.nota([31, 29, 26, 24, 22, 19, 17, 14][nn % 8], 0, .32); } if (SG.p >= 1) { SG.fase = 'prova'; SG.tira = 0; testoS(); setTimeout(() => { if (SG && !G) apri(SG.k, TAPPE[SG.n].sogno(SG.k).map(p => ({ ...p })), e); }, 650); } }
  // Borso guarda avanti ma cammina all'indietro
  const u = 1 - SG.p, q = SG.via.getPointAt(clamp(u, 0, 1)), passo_ = SG.tira ? SG.p * 60 : 0, sw = Math.sin(passo_) * (SG.tira ? 1 : 0); B0.position.set(q.x + .1, q.y - .25 + Math.sin(S.t * 1.6) * .16, q.z); B0.rotation.y = 1.15 + Math.sin(S.t * .8) * .06; bu.corpo.rotation.x = -.05; bu.corpo.rotation.z = Math.sin(S.t * .9) * .05; bu.bs.rotation.x = -1.1 + sw * .35; bu.bd.rotation.x = -1.1 - sw * .35; bu.p1.position.z = -sw * .42; bu.p2.position.z = sw * .42;
  vivi(B0, S.t, passo_, SG.tira ? 1 : 0, { chiudi: 1 }); if (SG.k === 'INF' && e.m.userData.p) vivi(e.m, S.t);
  const seg = Math.floor(u * 220); SG.filo.geometry.setDrawRange(0, seg * 6 * 6); const gs = .55 + SG.p * 1.05; SG.gom.scale.setScalar(gs); SG.gom.position.set(q.x + 1.25, B0.position.y + 1.75, q.z + .75); SG.gom.rotation.z = SG.p * 26; SG.gom.rotation.x = S.t * .3;
  e.gt = (e.gt || 0) + dt; const t = e.gt, gg = t < .9 ? e.gesto : 0; e.m.position.y = .1 + (gg > 0 ? Math.abs(Math.sin(t * 7)) * .6 * (1 - t / .9) : 0); e.m.rotation.y = gg < 0 ? Math.sin(t * 16) * .28 * (1 - t / .9) : 0; if (e.m.userData.ruota) e.m.userData.ruota.rotation.x += dt;
  if (e.riv && e.telo && e.alza < 1) { e.alza = Math.min(1, e.alza + dt * .9); const a = e.alza; e.telo.position.y = .16 + a * a * 7; e.telo.rotation.y = a * 2; e.telo.scale.setScalar(1.05 * (1 - a * .8)); if (a === 1) e.telo.visible = false; }
  const s = U.uSpot.value[0]; if (s.w && s.z < s.w) s.z = Math.min(s.w, Math.max(0, s.z) + dt * 9);
  U.uPlayer.value.set(q.x, 1.8, q.z); U.uC.value.set(q.x, 0, 0);
  const st_ = innerWidth < innerHeight ? 1.5 : 1, X = clamp(q.x - 2.5, IX + 1.5, SX), P_ = V3(X + 1, 5.6, 16.5 * st_), L_ = V3(X, 1.6, -1); if (G) { P_.set(IX + .8, 5.6, 14.6 * (st_ > 1 ? 1.15 : 1)); L_.set(IX + .8, e.i ? -1.2 : -.6, .9); } const kc = subito ? 1 : 1 - Math.exp(-dt * 3.4); cp.lerp(P_, kc); cl.lerp(L_, kc); cam.position.copy(cp); cam.lookAt(cl); cor.passo(dt); au.passo();
}
// tre domande risolte: la card di quella tappa è ritrovata
function ritrovata() { const k = SG.k, n = SG.n, e = SG.e, cc = TAPPE[n].CARTE.find(c => c.k === k), s = sogni(n); s[k] = 1; try { localStorage.setItem(`${RADICE}${n}-sogni`, JSON.stringify(s)); } catch (_) { } rivela(e); e.riv = 1; U.uSpot.value[0].set(IX, 0, 1, 15); testa(); return cc; }
function dopoSogno() { SG.i++; if (SG.i < SG.m.length) return velo(tappaSogno); sveglia(true); }
function sveglia(preso) { if (!SG || SG.esce) return; SG.esce = 1; if (G) chiudi(); const k = SG.k; velo(() => { const a = SG.prima; scena.remove(SG.g); SG.g.traverse(o => o.geometry && o.geometry.dispose()); a.vis.forEach(([o, v]) => o.visible = v); U.uSpot.value.forEach((q, i) => q.copy(a.spot[i])); U.uGold.value = a.oro; st.pu.uSky.value = a.sky; U.uDraw.value = a.draw; st.pu.uSogno.value = 0; PL.x = a.x; PL.z = a.z; PL.ry = a.ry; PL.vx = PL.vz = 0; B0.visible = true; const bu = B0.userData; bu.corpo.rotation.x = 0; SG = null; S.sogno = 0; RAD.classList.remove('insogno'); S.blocco = false; S.pausaA = S.t + .4; cp.set(PL.x, 24, PL.z + 20); cl.set(PL.x, 0, PL.z); conta(); invito();
    if (preso) { album(); const i = CARTE.findIndex(c => c.k === k), b = $('#album .lista').children[i]; if (b) { b.classList.add('nuova'); b.scrollIntoView({ block: 'center' }); b.focus(); } au.suona('oro'); } }); }
