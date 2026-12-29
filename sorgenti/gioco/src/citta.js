// ===== CITTÀ: le tappe sono luoghi vicini, e si passa dall'uno all'altro a piedi =====
// Ogni tappa è un mondo a sé (creaTappa) con la sua copia della pagina. Se ne muove uno solo per volta; l'altro resta fermo, com'era.
// Il cambio avviene quando la nebbia copre tutto lo schermo: non si ricarica niente e Borso continua a camminare.
// «Prova i sogni»: la seconda tappa quasi finita e la prima senza card, in una memoria a parte. I progressi veri non si toccano.
const PROVA = (() => { if (['#loggia', '#piazza', '#chiostro', '#vicolo', '#meis', '#palazzo', '#castello', '#teatro', '#paradiso', '#renata', '#romei', '#lucrezia', '#beatrice', '#cossa', '#bonacossi', '#marfisa', '#santanna', '#ariostea', '#massari', '#diamanti', '#quadrivio', '#orto', '#risorgimento', '#ariosto', '#angeli', '#certosa', '#vigne', '#portici', '#cristoforo', '#otzi', '#crotone', '#campidoglio', '#vivario', '#appia', '#elea', '#tuscolo', '#sforzesco', '#foro', '#atrio', '#bivio', '#passo', '#portico', '#battistero', '#normanni', '#taranto', '#agro', '#suburra', '#chiusi', '#arapacis', '#aquisgrana', '#venezia', '#copisti', '#alberti', '#piazzanuova', '#salone', '#mosaico', '#corrieri', '#spiaggia', '#consiglio', '#alessandria', '#frombork', '#palatino', '#agora'].includes(location.hash)) return false; if (location.hash === '#sogni') return true; try { return sessionStorage.getItem('duchi-prova') === '1'; } catch (e) { return false; } })();
const RADICE = PROVA ? 'prova-1-' : 'duchi-1-', LUOGHI = { 1: 'piazza', 2: 'loggia', 4: 'chiostro', 5: 'vicolo', 6: 'meis', 7: 'palazzo', 8: 'castello', 9: 'teatro', 10: 'paradiso', 11: 'renata', 12: 'romei', 13: 'lucrezia', 14: 'beatrice', 15: 'cossa', 16: 'bonacossi', 17: 'marfisa', 18: 'santanna', 19: 'ariostea', 20: 'massari', 21: 'diamanti', 22: 'quadrivio', 23: 'orto', 24: 'risorgimento', 25: 'ariosto', 26: 'angeli', 27: 'certosa', 28: 'vigne', 29: 'portici', 30: 'cristoforo', 201: 'otzi', 202: 'crotone', 203: 'campidoglio', 204: 'vivario', 205: 'appia', 206: 'elea', 207: 'tuscolo', 208: 'sforzesco', 209: 'foro', 210: 'atrio', 211: 'bivio', 212: 'passo', 213: 'portico', 214: 'battistero', 215: 'normanni', 216: 'taranto', 217: 'agro', 218: 'suburra', 219: 'chiusi', 220: 'arapacis', 221: 'aquisgrana', 222: 'venezia', 223: 'copisti', 224: 'alberti', 225: 'piazzanuova', 226: 'salone', 227: 'mosaico', 228: 'corrieri', 229: 'spiaggia', 230: 'consiglio', 301: 'alessandria', 302: 'frombork', 303: 'palatino', 304: 'agora' };
// Le tappe dalla 1-4 in poi stanno ognuna in un file suo, tappe/1-NN.js, caricato solo quando serve: figure, prove e luogo. Il file chiama DUCHI_TAPPE[n] = { ... }.
const DUCHI_TAPPE = window.DUCHI_TAPPE = {};
const nomeTappa = n => n < 200 ? `1-${String(n).padStart(2, '0')}` : `${Math.floor(n / 100)}-${String(n % 100).padStart(2, '0')}`;
const caricaFile = f => new Promise((si, no) => { const s = document.createElement('script'); s.src = `tappe/${f}.js`; s.onload = si; s.onerror = no; document.head.append(s); });
window.DUCHI_ANNI = {}; // dal secondo anno: i personaggi che ci sono sempre stanno in tappe/anno-N.js
const caricaTappa = n => { if (n < 4 || DUCHI_TAPPE[n]) return Promise.resolve(); const a = Math.floor(n / 100); return (a > 1 && !window.DUCHI_ANNI[a] ? caricaFile('anno-' + a) : Promise.resolve()).then(() => caricaFile(nomeTappa(n))); };
function vaiProva() { try { sessionStorage.setItem('duchi-prova', '1'); } catch (e) { } location.hash = 'sogni'; location.reload(); }
if (PROVA) try { for (const n of [1, 2]) for (const c of ['v4', 'carte', 'sogni']) localStorage.removeItem(RADICE + n + '-' + c); localStorage.setItem(RADICE + '2-carte', '{"extra":{"COST":1,"CAT":1},"argento":{},"visti":{}}'); } catch (e) { }
// dal titolo si sceglie la tappa ricaricando la pagina; camminando no
function vaiTappa(n) { try { sessionStorage.removeItem('duchi-prova'); localStorage.setItem('duchi-tappa', n); } catch (e) { } location.hash = LUOGHI[n]; location.reload(); }
const CITTA = {
  mondi: {}, ora: 0, stampo: document.querySelector('.mondo').cloneNode(true),
  crea(n) { if (this.mondi[n]) return this.mondi[n]; let r = document.querySelector('.mondo'); if (this.ora) { r = this.stampo.cloneNode(true); r.hidden = true; document.body.append(r); } return this.mondi[n] = { ...creaTappa(n, r), r }; },
  // il luogo vicino si costruisce prima di arrivarci, così sotto la nebbia non si aspetta
  avvicina(n) { if (window.__fermo || PROVA || this.mondi[n]) return; setTimeout(() => { const m = this.crea(n); setTimeout(() => this.ora !== n && m.scalda(), 900); }, 1200); },
  // il video fra la prima e la seconda tappa: parte da solo una volta, quando Borso entra nella nebbia verso la Loggia
  // vale come visto anche per chi era già nella Loggia; il segno resta pure in memoria, se il browser non salva
  visto: false,
  vista() { try { return this.visto || !!localStorage.getItem('duchi-video-2'); } catch (e) { return this.visto; } },
  segnaVisto() { this.visto = true; try { localStorage.setItem('duchi-video-2', '1'); } catch (e) { } },
  racconta(storia, poi) { storia(() => { this.segnaVisto(); poi(); }, 'loggia.mp4', 'copertina-loggia.jpg'); },
  passa(n, o) { const da = this.mondi[this.ora]; da.esci(); if (this.ora === 2 && !PROVA) this.segnaVisto(); if (n === 2 && !PROVA && !this.vista()) return this.racconta(da.storia, () => this.arriva(n, { ...o, K: {} })); this.arriva(n, o); },
  arriva(n, o) { const da = this.mondi[this.ora], a = this.crea(n); da.r.hidden = true; a.r.hidden = false; this.ora = n; a.entra(o); try { localStorage.setItem('duchi-tappa', n); history.replaceState(null, '', '#' + LUOGHI[n]); } catch (e) { } },
  avvia() { let n = PROVA ? 2 : +Object.keys(LUOGHI).find(k => '#' + LUOGHI[k] === location.hash); if (!n) try { n = +localStorage.getItem('duchi-tappa'); if (!LUOGHI[n]) n = 1; } catch (e) { n = 1; } const via = k => { const m = this.crea(k); this.ora = k; m.sveglia(); }; caricaTappa(n).then(() => via(n), () => via(1)); } };
