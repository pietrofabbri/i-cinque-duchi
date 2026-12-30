// ===== TAPPA: 1 = piazza della Cattedrale, 2 = Loggia dei Merciai. TAP e RAD (la sua pagina) arrivano da citta.js =====
const CHIAVE = `${RADICE}${TAP}-`, ZM = TAP === 1 ? 33.4 : 25.4, NT = DUCHI_TAPPE[TAP] || null; // ZM: fin dove si cammina verso chi gioca
// secondo anno (tappe 201-230): si gioca con Ercole, e ad aspettarlo c'è Isabella
// terzo anno (301-330): Alfonso non viaggia. Nelle casse entra il paggio, e fuori ad aspettarlo c'è Lucrezia
const ANNO = TAP > 200 ? Math.floor(TAP / 100) : 1, EROE = ['Borso', 'Ercole', 'Il paggio', 'Il paggio', 'Il paggio'][ANNO - 1], AIUTO = TAP === 530 ? 'il libro di Leonora' : ['il paggio', 'Isabella', 'Lucrezia', 'Renata', 'Leonora'][ANNO - 1], conAIUTO = TAP === 530 ? 'Il libro di Leonora' : ['Il paggio', 'Isabella', 'Lucrezia', 'Renata', 'Leonora'][ANNO - 1]; // 5-30: Leonora è morta nel 1581, ad aspettare c'è il suo libro
const CATT = VICINI.find(v => v[0]).slice(); // la pianta della Cattedrale, serve anche nel sogno
// la tappa 2 usa le stesse sagome vere, girate: il fianco sud della Cattedrale guarda chi gioca, l'angolo della facciata è a sinistra
if (TAP !== 1) {
  const gira = (v, da, u) => { const r = v.slice(0, da); for (let i = da; i < v.length; i += 2) r.push(-v[i + 1] - 24 * u, v[i] - 28 * u); return r; }, medio = (v, da) => { let s = 0, n = 0; for (let i = da + 1; i < v.length; i += 2) { s += v[i]; n++; } return s / n; };
  const V = VICINI.map(v => gira(v, 2, 10)).filter(v => medio(v, 2) < 200), L = LONTANI.map(v => gira(v, 0, 2)).filter(v => medio(v, 0) < 40);
  VICINI.splice(0, VICINI.length, ...V); LONTANI.splice(0, LONTANI.length, ...L);
}
