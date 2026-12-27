// ===== CAMMINO: la nebbia che si dirada, e il passaggio a piedi nella tappa vicina =====
// Dalla piazza si va a destra, verso la Loggia, quando l'informatica è superata. Dalla Loggia si torna a sinistra quando si vuole.
const VERSO = TAP === 1 ? { n: 2, lato: 1 } : { n: 1, lato: -1 }, NOME = LUOGO ? LUOGO.nome : TAP === 1 ? 'Piazza della Cattedrale' : 'Loggia dei Merciai, 1473';
const aperto = () => !PROVA && !T && !LUOGO && (TAP === 2 || !!S.fatti.INF);
let nebT = 0;
function passoCammino(dt, gioca) {
  const v = TAP === 1 ? st.pu.uVarco : st.pu.uVarcoS, a = aperto(); v.value = clamp(v.value + (a ? dt : -dt) * .4, 0, 1);
  // quanto si è dentro la nebbia del passaggio: 0 in piazza, 1 sul confine
  const q = !a || !gioca || G || S.facc || S.mappa ? 0 : TAP === 1 ? clamp((PL.x - 25.2) / 2.4, 0, 1) : clamp((-20.6 - PL.x) / 1.8, 0, 1);
  S.velo = mix(S.velo || 0, q, 1 - Math.exp(-dt * (q > (S.velo || 0) ? 9 : 2.2))); if (S.velo < .002) S.velo = 0; st.pu.uVelo.value = Math.min(1, S.velo * 1.04); st.pu.uVelT.value = performance.now() / 1000 % 900;
  if (q === 1 && S.velo > .97) return CITTA.passa(VERSO.n, { z: PL.z, vx: PL.vx, vz: PL.vz, passo: PL.passo, K: { ...K }, modo: au.modo, scala: st.scala, zoom: S.zoom });
  // dove la nebbia resta chiusa si dice perché
  if (gioca && !G && !T && !PROVA && PL.x > 27.4 && !(TAP === 1 && a) && S.t > nebT) { nebT = S.t + 9; nota(LUOGO ? LUOGO.chiuso : TAP === 1 ? 'Qui la nebbia è fitta. Si dirada con la prova di San Maurelio.' : 'Di là comandava Salinguerra, prima dei mercanti. Questa tappa non è ancora costruita.', '', 5); }
}
const progressi = () => { try { return JSON.parse(localStorage.getItem(CHIAVE + 'v4')) || []; } catch (e) { return []; } };
function sveglia_() { VITA.si = true; document.title = 'I cinque duchi: tappa 1-' + TAP; window.__g = GG; misura(); ul = performance.now(); cont = 0; requestAnimationFrame(ciclo); }
function esci() { VITA.si = false; for (const k in K) K[k] = 0; giu = null; S.via = null; au.c?.suspend(); st.dorme(); }
function scalda() { if (S.fase === 'titolo') { misura(); ritratti(); } st.dorme(); }
function entra(o) {
  st.scala = o.scala; sveglia_(); try { letti = JSON.parse(localStorage.getItem('duchi-aiuti')) || letti; } catch (e) { }
  au.modo = o.modo; au.on = o.modo < 2; $('#au').textContent = SUONO[o.modo];
  if (S.fase === 'titolo') { comincia(progressi()); S.intro = 0; U.uDraw.value = 420; U.uSpot.value.forEach(q => { if (q.w) q.z = q.w; }); cor.p = cor.meta; } else { au.avvia(); au.volumi(); conta(); }
  S.zoom = o.zoom; S.blocco = false; S.pausaA = S.t + .3; Object.assign(K, o.K);
  // si entra dal lato opposto a quello da cui si è usciti, e si fa qualche passo oltre la nebbia
  const l = VERSO.lato, c = cella(l * 24.5 - (l < 0 ? -4.6 : 0), clamp(o.z, 9, ZM - 6)); PL.x = GX + c % NX * GP; PL.z = GZ + ((c / NX) | 0) * GP; PL.vx = -l * Math.abs(o.vx); PL.vz = 0; PL.ry = -l * Math.PI / 2; PL.passo = o.passo; vaiA(PL.x - l * 6, PL.z);
  st.pu[TAP === 1 ? 'uVarco' : 'uVarcoS'].value = aperto() ? 1 : 0; S.velo = 1; scatto = 1; passo(.001); scatto = 0; nota(NOME, '', 3);
}
return { storia, sveglia: sveglia_, esci, entra, scalda };
