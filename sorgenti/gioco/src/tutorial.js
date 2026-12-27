// ===== APERTURA: prima il video con la storia, poi il tutorial giocabile da solo =====
// Il video è un file accanto alla pagina: si mette il nome in VIDEO e parte da sé al primo avvio. Se il file manca si comincia dal tutorial.
const VIDEO = TAP === 1 ? 'apertura.mp4' : '';
// Sei passi: una consegna e una riga. Si va avanti facendo la cosa richiesta. La storia la racconta il video, il resto lo dicono gli AIUTI quando serve.
// Salvata con una chiave sua: i progressi del livello non si toccano mai.
const SEGNI = {
  vero: ['vero', '<svg viewBox="0 0 48 48"><path d="M16 30l-5 15 7-3 4 5 4-14zM32 30l5 15-7-3-4 5-4-14z" fill="#8f1824" stroke="#14182b" stroke-width="2"/><path d="M24 3l5 3 6 0 2 6 5 4-2 6 2 6-6 3-3 5-6-1-3 2-3-2-6 1-3-5-6-3 2-6-2-6 5-4 2-6 6 0z" fill="#c5283a" stroke="#14182b" stroke-width="2"/><path d="M16 20l6 6 11-12" fill="none" stroke="#fff" stroke-width="4"/></svg>'],
  racconta: ['si racconta', '<svg viewBox="0 0 48 48"><path d="M5 6h38v27H25l-11 11v-11H5z" fill="#f0b840" stroke="#14182b" stroke-width="2.5" stroke-linejoin="round"/><path d="M12 15h24M12 23h17" stroke="#14182b" stroke-width="3.5"/></svg>'],
  fantasia: ['fantasia', '<svg viewBox="0 0 48 48"><path d="M24 3c3 10 15 17 15 28a15 14 0 0 1-30 0C9 20 21 13 24 3z" fill="#1f3fa8" stroke="#14182b" stroke-width="2.5"/><path d="M16 31c0 5 3 8 7 8" fill="none" stroke="#fff" stroke-width="3.5" stroke-linecap="round"/></svg>'] };
const tocco = matchMedia('(pointer:coarse)').matches || innerWidth <= 760, fermo = matchMedia('(prefers-reduced-motion:reduce)').matches;
const clicca = tocco ? 'Tocca' : 'Clicca';
const NODI = [
  { p: 1, testo: 'Raggiungi il paggio.', riga: tocco ? 'Tocca dove vuoi andare.' : 'Clicca dove vuoi andare, o usa le frecce.', muovi: 1, paggio: 1 },
  { p: 2, testo: tocco ? 'Tocca il riquadro in basso.' : 'Premi Spazio.', riga: tocco ? 'Dice che cosa puoi fare lì.' : 'Il riquadro in basso dice che cosa puoi fare.', muovi: 1, paggio: 1, luce: '#az' },
  { p: 3, testo: clicca + ' la parola sottolineata.', riga: 'Le parole sottolineate si spiegano. Il ? spiega la cosa che hai davanti.', prova: 1, luce: '#prova .voce' },
  { p: 4, testo: 'Che segno metti? Rispondi.', riga: 'Sbagliare non toglie niente: la domanda torna.', prova: 2, luce: '#prova .opz' },
  { p: 5, testo: 'Gira la tua card.', riga: 'Ogni prova finita te ne dà una.', stendardi: 1, luce: '#ca' },
  { p: 6, testo: clicca + ' un tondo in basso.', riga: 'Ogni colore è una materia. Il tondo porta al suo stendardo, cioè alla sua bandiera.', poi: 'Comincia da dove vuoi.', rigaPoi: 'San Maurelio dirada la nebbia verso la tappa seguente.', muovi: 1, stendardi: 1, luce: '#dati' }];
const nodo = p => NODI.findIndex(n => n.p === p);
const memo = { get n() { try { return ((m) => m.n && m.v !== 2 ? { ...m, n: 0 } : m)(JSON.parse(localStorage.getItem('duchi-apertura')) || {}); } catch (e) { return {}; } }, set n(v) { try { localStorage.setItem('duchi-apertura', JSON.stringify(v)); } catch (e) { } } };

let miniatura = '';
function scattaBorso() { const u = U.uSpot.value[10], z = u.z, d = U.uDraw.value, y = B0.rotation.y; u.x = 0; u.y = 14; u.z = 460; U.uDraw.value = 420; B0.visible = true; B0.position.set(PL.x, 0, PL.z); B0.rotation.y = .35; cam.position.set(PL.x - .4, 4, PL.z + 8.2); cam.lookAt(PL.x, 2.55, PL.z); cam.updateMatrixWorld(); st.disegna(scena, cam); const c = document.createElement('canvas'); c.width = c.height = 640; const l = Math.min(cv.width, cv.height) * .82; c.getContext('2d').drawImage(cv, (cv.width - l) / 2, (cv.height - l) / 2, l, l, 0, 0, 640, 640); miniatura = c.toDataURL('image/jpeg', .9); const cb = CARTE.find(c => c.k === 'PAG'); if (cb) cb.foto = miniatura; u.z = z; U.uDraw.value = d; B0.rotation.y = y; }

const T_ = $('#tu'), acceso = (q, si) => { RAD.querySelectorAll('.luce').forEach(x => x.classList.remove('luce')); if (si && q) $(q)?.classList.add('luce'); };
const vediStendardi = si => ING.forEach(e => e.g.forEach(m => m.visible = si));
function prologo(n = 0, poi = []) { $('#titolo').classList.remove('on'); prepara(); T = { n: -1, t: 0, fatto: false, poi, extra: { ...S.extra } }; S.extra = {}; RAD.classList.add('tut'); meta(''); if (n > nodo(4) && memo.n.borso) S.extra.PAG = 1; U.uDraw.value = fermo ? 420 : 0; vaiNodo(clamp(n, 0, NODI.length - 1)); }
function vaiNodo(n) {
  if (n >= NODI.length) return finePrologo(); const N = NODI[n];
  if (N.prova && !G) return vaiNodo(nodo(2)); if (N.p === 5 && !S.extra.PAG) return vaiNodo(n + 1);
  T.n = n; T.t = 0; T.fatto = false; T.nodo = N; T.lucen = 0; acceso(); const m = memo.n; m.n = N.prova ? nodo(2) : n; m.v = 2; memo.n = m;
  const C = RAD.classList; C.toggle('t-dati', N.p >= 6); C.toggle('t-ca', N.p >= 5);
  if (!G) { vediStendardi(!!N.stendardi); B0.visible = true; S.blocco = !N.muovi; S.via = null; S.pausaA = S.t + .25; }
  if (!S.extra.PAG && !G) macchiaColore(9, I.PAG.ax, I.PAG.az, 0);
  if (N.p === 2 && dist(I.PAG) > 2.7) { PL.x = I.PAG.x; PL.z = I.PAG.z; PL.vx = PL.vz = 0; }
  PV.classList.toggle('ferma', N.prova === 1); if (N.p === 5) album(); consegna();
}
function consegna() { const N = T.nodo, f = T.fatto; T_.classList.add('on'); T_.classList.toggle('fatto', f); $('#tu small').textContent = `${N.p} di ${NODI.length}`; $('#tu p').textContent = f && N.poi || N.testo; $('#tu span').textContent = f && N.rigaPoi || N.riga; const a = $('#tuA'); a.hidden = !f; a.textContent = N.poi ? 'Comincia il livello' : 'Avanti'; $('#tuP').hidden = true; }
// l'azione richiesta è riuscita: i primi passi scorrono da soli, card e tondo aspettano «Avanti»
function riuscito(p) { if (!T || T.nodo.p !== p || T.fatto) return; au.suona('prendi'); if (p < 5) return vaiNodo(T.n + 1); T.fatto = true; acceso(); consegna(); $('#tuA').focus({ preventScroll: true }); }
function avantiT() { if (!T) return false; if (!T.fatto) return T.nodo.prova === 1; if ($('#album').classList.contains('on')) chiudiAlbum(); vaiNodo(T.n + 1); return true; }
function saltaPasso() { const p = T.nodo.p; if (p === 2) apri('PAG'); if (p === 4) chiudi(); if ($('#album').classList.contains('on')) chiudiAlbum(); vaiNodo(p === 4 ? nodo(5) : T.n + 1); }
// il film della tappa: parte da solo una volta, quando il tutorial è finito (o saltato) e prima della prima prova
const filmTappa = poi => { const fatto = () => { const m = memo.n; m.film = 1; memo.n = m; poi(); }; if (TAP !== 1) return poi(); au.c?.suspend(); storia(() => { au.c?.resume(); fatto(); }, 'maurelio.mp4', 'copertina-maurelio.jpg'); };
function saltaTutto() { if (G) chiudi(); if ($('#album').classList.contains('on')) chiudiAlbum(); finePrologo(); }
function finePrologo() { const f = T.poi, m = memo.n; m.fatto = 1; delete m.n; memo.n = m; const p = S.extra.PAG || m.borso; S.extra = T.extra; if (p) S.extra.PAG = 1; T = null; for (const c of ['tut', 't-dati', 't-ca']) RAD.classList.remove(c); acceso(); T_.classList.remove('on'); PV.classList.remove('ferma'); $('#meta_').style.display = 'none'; vediStendardi(true); B0.visible = true; if (p) macchiaColore(9, I.PAG.ax, I.PAG.az, 8); PL.x = 3; PL.z = 22; S.blocco = true; filmTappa(() => comincia(f)); }
// la prova di esempio non lascia errori e regala la card di Borso
function provaT(ev) { if (ev === 'vinta') { S.extra.PAG = 1; const m = memo.n; m.borso = 1; memo.n = m; conta(); } delete S.errori.PAG; S.err = 0; }
function vicinoT() { const N = T.nodo; if (!N.muovi || S.blocco || G || T.fatto) return null; if (N.p === 2 && dist(I.PAG) < 2.8) return { t: 'Apri la prova', f: () => { apri('PAG'); riuscito(2); } }; return null; }
function frecceT(L) { const N = T.nodo; if (!N.muovi || G || T.fatto) return; if (N.paggio) L[7].push([I.PAG.ax, 4.3, I.PAG.az, T.t > 10 ? 1.7 : 1.1]); if (N.p === 6) ING.forEach(e => L[e.i].push([e.ax, e.y, e.az, .85])); }
function passoTut(dt) {
  const N = T.nodo; T.t += dt; if (N.p === 1 && dist(I.PAG) < 2.7) return riuscito(1); if (N.p === 6 && T.t > .5 && !T.fatto && hyp(PL.vx, PL.vz) < 1.5 && ING.some(e => dist(e) < 2.6)) riuscito(6);
  if (!T.fatto) { if (T.t > 10 && !T.lucen) { T.lucen = 1; acceso(N.luce, true); } if (T.t > 25) $('#tuP').hidden = false; }
  // il paggio fuori dallo schermo: una freccia sul bordo dice da che parte andare
  { const b = $('#meta_'); let si = false; if (N.paggio && !G) { const v = V3(I.PAG.ax, 2, I.PAG.az).project(cam), W = innerWidth, H = innerHeight, x = (v.x + 1) / 2 * W, y = (1 - v.y) / 2 * H; if (x < 60 || x > W - 60 || y < 150 || y > H - 60) { si = true; b.style.transform = `translate(${clamp(x, 80, W - 80) - 27}px,${clamp(y, 175, H - 90) - 27}px)`; b.firstChild.style.transform = `rotate(${Math.atan2(y - H / 2, x - W / 2)}rad)`; b.onclick = () => { b.blur(); vaiA(I.PAG.x, I.PAG.z); }; } } b.style.display = si ? 'block' : 'none'; }
}

// ---- righe che compaiono una volta sola, quando servono ----
const AIUTI = { facciata: LUOGO ? LUOGO.breve + ': qui guardi da vicino il luogo e i suoi oggetti.' : TAP === 2 ? 'Loggia: qui guardi da vicino le colonne, le botteghe e la Porta dei Mesi.' : 'Facciata: qui guardi da vicino le sculture della Cattedrale.', bordo: 'La freccia sul bordo indica uno stendardo lontano. Cliccala per andarci.', cartello: 'Qui ci sono due domande sulla Costituzione. Nessuna risposta è sbagliata.', arco: TAP === 1 ? 'A destra la nebbia si è diradata: di là c’è la Loggia. Il paggio ti fa ripassare, se vuoi.' : 'Il paggio ti fa ripassare: le card ricordate diventano d’argento.', argento: 'Te lo sei ricordato: la card diventa d’argento.', oro: 'Hai finito tutte le prove: la pagina è completa.', bianca: 'Freccia bianca: una curiosità. Puoi saltarla.', mappa: 'Non trovi la strada? Guarda da «Tutta la piazza», in alto.' };
let codaA = [], liberoA = 0, letti = {}; try { letti = JSON.parse(localStorage.getItem('duchi-aiuti')) || {}; } catch (e) { }
const salvaLetti = () => { if (!PROVA) try { localStorage.setItem('duchi-aiuti', JSON.stringify(letti)); } catch (e) { } };
function aiuto(k) { if (letti[k] || T) return; letti[k] = 1; salvaLetti(); codaA.push(k); }
function passoAiuti() { if (S.fase === 'gioco') { const fermi = G || S.blocco || S.mappa || S.intro > 0; if (fermi || S.cerca === undefined) S.cerca = S.t; else { if (!letti.bianca && CHI.some(c => dist(c) < 4.5)) aiuto('bianca'); if (!letti.mappa && S.t - S.cerca > 60 && innerWidth > 760 && Object.keys(S.fatti).length < 7) { aiuto('mappa'); acceso('#ma', true); setTimeout(() => T || acceso(), 7000); } } }
  if (!codaA.length || S.t < liberoA || S.facc || S.intro > 0 || S.fase !== 'gioco' || G && codaA[0] !== 'argento') return; nota(AIUTI[codaA.shift()], '', 6); liberoA = S.t + 6.5; }

// il video della storia, a tutto schermo e sempre saltabile
function storia(poi, file = VIDEO, attesa = 'copertina.jpg') { if (!file) return poi(); const F = $('#video'), v = $('#video video'); const via = () => { v.pause(); F.classList.remove('on'); v.onended = v.onerror = null; poi(); }; v.poster = attesa; v.muted = au.modo === 2; v.src = file; v.onended = v.onerror = via; $('#video button').onclick = via; F.classList.add('on'); v.play().catch(() => { v.controls = true; }); }
$('#tuA').onclick = avantiT; $('#tuP').onclick = saltaPasso; $('#salta').onclick = saltaTutto;
{ const m = memo.n; let f = []; try { f = JSON.parse(localStorage.getItem(CHIAVE + 'v4')) || []; } catch (e) { }
  const v = $('#via'); if (m.fatto && m.n === undefined) v.onclick = () => m.film ? comincia() : filmTappa(() => comincia()); else { v.onclick = () => m.n ? prologo(m.n, f) : storia(() => prologo(0, f)); if (m.n) v.textContent = 'Continua il tutorial'; }
  if (f.length) { v.hidden = !!m.fatto; $('#riprendi').after(v); } const r = $('#rivedi'); r.hidden = !(m.fatto || f.length && m.n === undefined); r.onclick = () => storia(() => prologo(0, f)); r.textContent = VIDEO ? 'Rivedi storia e tutorial' : 'Rivedi il tutorial'; if (f.length && !m.fatto && m.n === undefined) v.hidden = true;
  const M = $('#musT'); M.onclick = () => { muto(); M.textContent = $('#au').textContent; }; }
// il tutorial si gioca solo nella prima tappa
if (LUOGO) { const r = $('#rivedi'), v = $('#via'), film = poi => storia(poi, LUOGO.film, LUOGO.copertina); r.hidden = false; r.textContent = 'Guarda la storia'; r.onclick = () => film(() => { }); v.hidden = false; v.textContent = 'Inizia'; v.onclick = () => film(() => { comincia(); S.intro = 0; dialogo(LUOGO.entra); }); if (!$('#riprendi').hidden) v.hidden = true; }
if (TAP === 2) { const r = $('#rivedi'), v = $('#via'); r.hidden = false; r.textContent = 'Guarda la storia'; r.onclick = () => CITTA.racconta(storia, () => { }); v.hidden = false; v.textContent = 'Inizia'; v.onclick = () => CITTA.vista() ? comincia() : CITTA.racconta(storia, () => comincia()); if (!$('#riprendi').hidden) v.hidden = true; }
if (PROVA) { $('#riprendi').hidden = true; $('#titolo p').textContent = 'Prova dei sogni. Nella Loggia ti manca solo l’italiano. Le card della prima tappa mancano tutte: Borso le cerca in sogno. I tuoi progressi veri restano come sono.'; const v = $('#via'); v.hidden = false; v.textContent = 'Inizia la prova'; v.onclick = () => { comincia(['INF', 'FE', 'LA', 'EN', 'LIS', 'EL']); album(); }; $('#esciP').hidden = false; $('#esciP').onclick = () => vaiTappa(2); }
Object.assign(GG, { sogna, controllaFrase, sveglia, mancano, TAPPE }); Object.defineProperty(GG, 'SG', { get: () => SG });
Object.assign(GG, { NODI, nodo, prologo, vaiNodo, avantiT, memo, storia, respiro, rivela, aiuto, letti }); Object.defineProperty(GG, 'T', { get: () => T });
