const immagine = u => new Promise((r, n) => { const i = new Image(); i.onload = () => r(i); i.onerror = n; i.src = u; });
const INIZI = []; let DURATA = 0; for (const [d] of INQ) { INIZI.push(DURATA); DURATA += d; }
// fogli e tabelle restano fermi mentre la voce spiega: l'inquadratura si avvicina piano. In scena.js: const RESPIRO = { nomeScena: [ingrandimento finale, x, y] }
const COPIA_ = document.createElement('canvas'); COPIA_.width = FW; COPIA_.height = FH;
function respira(i, t) {
  const r = typeof RESPIRO === 'undefined' ? null : RESPIRO[INQ[i][1]]; if (!r) return;
  const [z, x = 640, y = 330] = r, s = 1 + (z - 1) * t / INQ[i][0], c = COPIA_.getContext('2d');
  c.drawImage(foglioF, 0, 0); X.save(); X.setTransform(1, 0, 0, 1, 0, 0); X.globalAlpha = 1; X.globalCompositeOperation = 'source-over'; X.filter = 'none'; X.imageSmoothingQuality = 'high';
  X.drawImage(COPIA_, x - x * s, y - y * s, FW * s, FH * s); X.restore();
}
window.film = { cartello_, TESTI, DURATA, INIZI, async pronto() { await Promise.all(['700 40px Jost', '700 40px Grenze', '700 40px Atkinson', '400 40px Atkinson'].map(f => document.fonts.load(f))); st.scala = RIS; st.misura(FW, FH); await new Promise(r => { const f = () => FIG_MOT.pronto && FIG_TV.pronto && (window.ATTESE || []).every(o => o.pronto) ? r() : setTimeout(f, 50); f(); }); S.fase = 'gioco'; }, chi(t) { let i = INQ.length - 1; while (i && t < INIZI[i] - 1e-6) i--; return i; }, foto(t) { const i = this.chi(t); U.uT.value = t; INQ[i][2](t - INIZI[i]); respira(i, t - INIZI[i]); return foglioF.toDataURL('image/jpeg', .93); } };
