// Un minuto di film sulla tappa 1-1. Si carica dentro prototipo/index.html: piazza, facciata e figure sono quelle del gioco.
// F.disegna(t) disegna l'istante t (secondi) su un canvas 1920 x 1080. Nessun orologio: stesso t, stessa immagine.
window.F = (() => {
  const W = 640, H = 360, S = 3;
  const buf = document.createElement('canvas'); buf.width = W; buf.height = H; const c = buf.getContext('2d');
  const out = document.createElement('canvas'); out.width = W * S; out.height = H * S; const o = out.getContext('2d');
  let Z, cue = {}, PIG, LAMP, BICI = [], por = {};
  const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
  const ease = x => { x = cl(x); return x * x * (3 - 2 * x); };
  const fra = (t, a, b) => ease((t - a) / (b - a));
  const mix = (a, b, k) => a + (b - a) * k;
  const rnd = s => { s = Math.sin(s * 127.1) * 43758.5453; return s - Math.floor(s); };

  async function prepara(cues) {
    cue = cues; Z = z1prepare();
    await Promise.all(Object.values(Z.IMG).map(i => i.decode().catch(() => 0)));
    PIG = z1propImg(Z1ART_PROPS.pic); LAMP = z1propImg(Z1ART_PROPS.lamp);
    BICI = Z1PROPS.filter(p => p.t === 'bici').map(p => ({ u: p.u, v: p.v, img: z1propImg(Z1ART_PROPS.bici, p.c) }));
    for (const k of ['r_maurelio', 'r_borso']) por[k] = Z.IMG[k];
    acqua = fondoPo();
  }

  // ---------- la piazza ----------
  // percorso di Borso: tempi e punti (u, v)
  const VIA = [[0, 7.0, 25.5], [2.6, 7.0, 25.5], [6.6, 3.0, 13], [9.6, -2.2, 5.0], [99, -2.2, 5.0]];
  function borso(t) {
    let i = 0; while (i < VIA.length - 2 && t >= VIA[i + 1][0]) i++;
    const [a, u0, v0] = VIA[i], [b, u1, v1] = VIA[i + 1], k = cl((t - a) / (b - a)), va = u0 !== u1 || v0 !== v1;
    return { u: mix(u0, u1, k), v: mix(v0, v1, k), va };
  }
  const PIC = [...Array(9)].map((_, i) => ({ u: 1.5 + rnd(i + 3) * 6 - 2, v: 11 + rnd(i * 5 + 1) * 5, d: rnd(i * 9) < .5 ? -1 : 1, via: 5.6 + rnd(i * 7) * .9 }));
  function piazza(t, cx, cy, scala = 1, borsoFisso) {
    c.save(); c.imageSmoothingEnabled = false; c.fillStyle = '#8f8270'; c.fillRect(0, 0, W, H);
    const vw = W / scala, vh = H / scala; c.scale(scala, scala);
    cx = Math.round(cx * scala) / scala; cy = Math.round(cy * scala) / scala;
    c.translate(-cx, -cy); c.drawImage(Z.ground, 0, 0);
    const el = [];
    Z.B.filter(b => b.x1 > cx && b.x0 < cx + vw && b.y1 > cy && b.y0 < cy + vh).forEach(b => el.push([b.depth, () => {
      c.drawImage(b.c, b.x0, b.y0);
      if (b.cat) c.drawImage(Z.IMG.facciata, Math.round(Z.X(-19.9)), Math.round(Z.Y(1.0) - Z.IMG.facciata.height)); }]));
    const omb = (u, v, r = 6) => { c.fillStyle = 'rgba(30,20,15,.28)'; c.beginPath(); c.ellipse(Z.X(u), Z.Y(v), r, r * .45, 0, 0, 7); c.fill(); };
    const fig = (img, u, v, w, h, col = 0, riga = 0) => el.push([Z.Y(v), () => { omb(u, v); c.drawImage(img, col * w, riga * h, w, h, Math.round(Z.X(u) - w / 2), Math.round(Z.Y(v) - h + 1), w, h); }]);
    fig(Z.IMG.maurelio, -3.4, 2.4, 16, 24, Math.floor(t * 1.3) % 2);
    const b = borsoFisso || borso(t); const passo = b.va ? [0, 1, 0, 2][Math.floor(t * 7) % 4] : 0;
    fig(Z.IMG.borso, b.u, b.v, 16, 24, passo, b.riga ?? 3);
    BICI.forEach(p => el.push([Z.Y(p.v), () => c.drawImage(p.img, Math.round(Z.X(p.u) - 8), Math.round(Z.Y(p.v) - 9))]));
    Z1PROPS.filter(p => p.t === 'lamp').forEach(p => el.push([Z.Y(p.v), () => c.drawImage(LAMP, Math.round(Z.X(p.u) - 4), Math.round(Z.Y(p.v) - LAMP.height))]));
    PIC.forEach((p, i) => { const f = Math.max(0, t - p.via), x = Z.X(p.u) + p.d * f * 70, y = Z.Y(p.v) - f * (46 + i * 5) - f * f * 12;
      el.push([f ? 1e6 : Z.Y(p.v), () => { if (!f) { c.fillStyle = 'rgba(30,20,15,.2)'; c.fillRect(x + 1, y + 4, 4, 1); }
        c.save(); c.translate(Math.round(x), Math.round(y)); if (p.d < 0) c.scale(-1, 1);
        const becca = !f && Math.sin(t * 5 + i * 2.1) > .8 ? 1 : 0; c.drawImage(PIG, 0, becca);
        if (f) { c.fillStyle = '#6f727c'; const su = Math.floor(t * 14 + i) % 2; c.fillRect(1, su ? -3 : 3, 4, 2); } c.restore(); }]); });
    el.sort((a, d) => a[0] - d[0]).forEach(e => e[1]()); c.restore();
  }

  // ---------- il Po: sponda di Voghenza e sponda di San Giorgio (schema, non carta) ----------
  let acqua;
  const CIELO = ['#6f7d80', '#7f8b8a', '#909a94', '#a1a79c', '#b1b2a4', '#bfbcab']; // nebbia di pianura, non un tramonto
  function fondoPo() {
    const k = document.createElement('canvas'); k.width = W; k.height = 170; const x = k.getContext('2d');
    for (let j = 0; j < 170; j++) for (let i = 0; i < W; i++) { const f = Math.pow(j / 170, 1.25) * 5.2, n = Math.floor(f), r = f - n;
      const soglia = [0, .5, .125, .625, .75, .25, .875, .375, .1875, .6875, .0625, .5625, .9375, .4375, .8125, .3125][(j % 4) * 4 + i % 4];
      x.fillStyle = CIELO[Math.min(5, n + (r > soglia ? 1 : 0))]; x.fillRect(i, j, 1, 1); }
    return k;
  }
  function chiesa(x, y, k, col) { // aula semplice con tetto a due falde; k: 0 assente, 1 presente
    if (k <= 0) return; c.save(); c.globalAlpha = Math.floor(k * 6) / 6; c.fillStyle = col[0]; c.fillRect(x, y - 24, 40, 24); c.fillStyle = col[1]; c.fillRect(x + 40, y - 24, 22, 24);
    for (let i = 0; i < 12; i++) { c.fillStyle = col[2]; c.fillRect(x - 2 + i, y - 25 - i, 44 - i * 2 + 22 + (i ? 0 : 2), 1); }
    c.fillStyle = '#2a2320'; c.fillRect(x + 16, y - 12, 8, 12); c.fillRect(x + 18, y - 14, 4, 2); c.fillRect(x + 46, y - 17, 3, 6); c.fillRect(x + 54, y - 17, 3, 6);
    c.fillStyle = col[2]; c.fillRect(x + 19, y - 43, 1, 7); c.fillRect(x + 17, y - 41, 5, 1); c.restore(); }
  function po(t, k) { // k: 0..1, avanzamento della scena
    c.save(); c.imageSmoothingEnabled = false; const pan = Math.round(mix(0, 250, ease(cl((k - .22) / .56))));
    c.drawImage(acqua, 0, 0);
    const P = p => -Math.round(pan * p);
    c.fillStyle = '#97a097'; for (let i = -10; i < 960; i++) { const h = 5 + rnd(Math.floor(i / 7)) * 5 + rnd(Math.floor(i / 23)) * 7; c.fillRect(i + P(.35), 170 - h, 1, h + 1); }
    for (let j = 170; j < H; j++) { const q = (j - 170) / 190; c.fillStyle = ['#a9ab9d', '#979d93', '#848d86', '#717d79', '#5f6d6b', '#4f5e5e'][Math.min(5, Math.floor(q * 6 + rnd(j) * .7))]; c.fillRect(0, j, W, 1); }
    for (let i = 0; i < 330; i++) { const j = 172 + Math.pow(rnd(i * 3.3), 1.6) * 186, q = (j - 170) / 190, l = 4 + q * 26 * rnd(i * 1.7);
      const x = ((rnd(i * 8.1) * 1100 + t * (3 + q * 9) - pan * (.45 + q * .6)) % 1100 + 1100) % 1100 - 100; c.fillStyle = i % 3 ? 'rgba(205,208,194,.34)' : 'rgba(45,58,60,.30)'; c.fillRect(Math.round(x), Math.round(j), Math.round(l), 1); }
    // sponda sinistra: Voghenza
    const X1 = P(.7); c.fillStyle = '#6d7565'; for (let i = 0; i < 270; i++) { const h = 12 * Math.pow(1 - i / 270, .5) + 2 * rnd(Math.floor(i / 5)); c.fillRect(X1 + i, Math.round(214 - h), 1, Math.round(h + 6 * (1 - i / 270)) + 1); }
    chiesa(X1 + 92, 206, 1 - fra(k, .42, .56), ['#a98d68', '#86704f', '#6d4636']);
    // sponda destra: San Giorgio, oltre il Po
    const X2 = 560 + P(.95); c.fillStyle = '#626b58'; for (let i = 0; i < 420; i++) { const h = 15 * Math.pow(i / 420, .4) + 2 * rnd(Math.floor(i / 6) + 90); c.fillRect(X2 + i, Math.round(226 - h), 1, Math.round(h + 8 * Math.pow(i / 420, .5)) + 1); }
    chiesa(X2 + 132, 216, fra(k, .60, .76), ['#b8674b', '#8f4d39', '#5c3429']);
    // barca
    const bx = Math.round(mix(230, 392, k)), by = 236 + Math.round(Math.sin(t * 1.6)); c.fillStyle = '#231d1a'; c.fillRect(bx, by, 46, 4); c.fillRect(bx + 3, by + 4, 40, 2); c.fillRect(bx - 4, by - 2, 6, 3); c.fillRect(bx + 44, by - 2, 6, 3);
    c.fillRect(bx + 10, by - 15, 5, 15); c.fillRect(bx + 10, by - 19, 5, 4); const rm = Math.round(Math.sin(t * 1.6) * 3); for (let i = 0; i < 40; i++) c.fillRect(bx + 16 + Math.round(i * .18) - rm, by - 27 + i, 1, 1);
    c.fillStyle = 'rgba(25,30,32,.4)'; for (let i = 0; i < 9; i++) c.fillRect(bx + 2 + Math.round(3 * Math.sin(t * 2 + i)), by + 7 + i * 2, 42 - i * 3, 1);
    // canne in primo piano
    for (let i = 0; i < 110; i++) { const x0 = rnd(i * 2.9) * 1250 - pan * 1.7, h = 46 + rnd(i * 4.4) * 78, v = Math.sin(t * .9 + x0 * .02) * 5; if (x0 < -20 || x0 > W + 20) continue;
      if (rnd(Math.floor(i / 11) * 6.1) < .25) continue; c.fillStyle = i % 4 ? '#1c2524' : '#2a3530';
      for (let j = 0; j < h; j++) c.fillRect(Math.round(x0 + v * Math.pow(j / h, 2)), H - j, j < h * .5 ? 2 : 1, 1); if (i % 5 === 0) c.fillRect(Math.round(x0 + v) - 1, Math.round(H - h - 5), 3, 9); }
    c.restore();
  }

  // ---------- ritratti del gioco, in primo piano ----------
  function ritratto(k, img, x0, x1, y0, y1, zoom) { c.save(); c.imageSmoothingEnabled = false; c.fillStyle = img === 'r_borso' ? '#20262a' : '#1b1c20'; c.fillRect(0, 0, W, H);
    c.drawImage(por[img], Math.round(mix(x0, x1, k)), Math.round(mix(y0, y1, k)), Math.round(48 * zoom), Math.round(54 * zoom)); c.restore(); }
  function palpebre(x, y, zoom, col) { c.fillStyle = col; [[18, 25], [27, 25]].forEach(([i, j]) => c.fillRect(Math.round(x + i * zoom), Math.round(y + j * zoom), Math.round(4 * zoom), Math.round(2 * zoom))); }

  function parla(t, x, y, z) { const v = cue.voci.find(v => t >= v.t && t < v.t + v.d); if (v && v.bocca[Math.floor((t - v.t) * 12)]) { c.fillStyle = '#5e332e'; c.fillRect(Math.round(x + 23 * z), Math.round(y + 31 * z) - 1, Math.round(3 * z), Math.round(z)); } }

  // ---------- pagina vuota, moneta, data ----------
  function pagina(k) { c.fillStyle = '#17130f'; c.fillRect(0, 0, W, H); const x = 175, y = Math.round(mix(44, 30, k)), w = 290, h = 400;
    c.fillStyle = '#b79f78'; c.fillRect(x, y, w, h); c.fillStyle = '#c4ad86'; c.fillRect(x + 4, y + 3, w - 10, h);
    for (let i = 0; i < 620; i++) { c.fillStyle = i % 3 ? 'rgba(110,82,48,.13)' : 'rgba(235,215,175,.2)'; c.fillRect(x + 4 + Math.floor(rnd(i) * (w - 12)), y + 4 + Math.floor(rnd(i * 1.9) * 350), 1 + i % 4, 1 + i % 2); }
    c.fillStyle = 'rgba(96,66,38,.28)'; for (let r = 0; r < 14; r++) c.fillRect(x + 40, y + 46 + r * 21, 206, 1); // righe tracciate a secco: il testo non c'è
    c.fillStyle = 'rgba(96,66,38,.22)'; c.fillRect(x + 40, y + 24, 1, 380); c.fillRect(x + 246, y + 24, 1, 380);
    for (let i = 0; i < 5; i++) { c.fillStyle = 'rgba(40,24,10,.16)'; c.fillRect(x, y, 4 + i * i * 2, h); } }
  const LET = { S: ['0111', '1000', '0110', '0001', '1110'], M: ['10001', '11011', '10101', '10001', '10001'], A: ['0110', '1001', '1111', '1001', '1001'], V: ['10001', '10001', '01010', '01010', '00100'],
    R: ['1110', '1001', '1110', '1010', '1001'], E: ['111', '100', '110', '100', '111'], L: ['100', '100', '100', '100', '111'], I: ['1', '1', '1', '1', '1'], '.': ['0', '0', '1', '0', '0'] };
  function moneta(t, k) { c.fillStyle = '#17130f'; c.fillRect(0, 0, W, H); const cx = 320, cy = 300, R = 236;
    for (let j = -R; j <= R; j++) { const l = Math.sqrt(R * R - j * j); if (cy + j < 0 || cy + j > H) continue; c.fillStyle = '#7d7a70'; c.fillRect(Math.round(cx - l), cy + j, Math.round(2 * l), 1); }
    for (let i = 0; i < 1500; i++) { const a = rnd(i) * 6.28, r = Math.sqrt(rnd(i * 2.3)) * (R - 6); c.fillStyle = i % 2 ? 'rgba(45,42,38,.22)' : 'rgba(200,196,180,.16)'; c.fillRect(Math.round(cx + Math.cos(a) * r), Math.round(cy + Math.sin(a) * r), 1 + i % 3, 1); }
    for (let i = 0; i < 116; i++) for (const [r, d] of [[R - 9, 3], [R - 62, 2]]) { const a = i / 116 * 6.283; c.fillStyle = '#4d4a44'; c.fillRect(Math.round(cx + Math.cos(a) * r) + 1, Math.round(cy + Math.sin(a) * r) + 1, d, d); c.fillStyle = '#b5b1a2'; c.fillRect(Math.round(cx + Math.cos(a) * r), Math.round(cy + Math.sin(a) * r), d, d); }
    const T = [...'S.MAVRELIVS'], px = 5, largh = T.map(l => (LET[l][0].length + 1.5) * px), tot = largh.reduce((a, b) => a + b, 0), r0 = R - 36; let s = -tot / 2; const luce = mix(-1.0, 1.0, k);
    T.forEach((l, i) => { const a = (s + largh[i] / 2) / r0 - Math.PI / 2; s += largh[i]; const vic = cl(1 - Math.abs((a + Math.PI / 2) - luce) * 2.2);
      c.save(); c.translate(cx + Math.cos(a) * r0, cy + Math.sin(a) * r0); c.rotate(a + Math.PI / 2); const G = LET[l], w = G[0].length;
      for (const [d, col] of [[2, '#45423c'], [0, `rgb(${Math.round(mix(168, 246, vic))},${Math.round(mix(164, 236, vic))},${Math.round(mix(150, 204, vic))})`]]) { c.fillStyle = col; G.forEach((q, y) => [...q].forEach((v, x) => v === '1' && c.fillRect((x - w / 2) * px + d, (y - 2.5) * px + d, px, px))); }
      c.restore(); }); }
  const CIF = { 7: ['11111', '00001', '00010', '00100', '01000', '01000', '01000'], 5: ['11111', '10000', '11110', '00001', '00001', '10001', '01110'] };
  function cifre() { c.fillStyle = '#17130f'; c.fillRect(0, 0, W, H); const px = 17, y0 = 74, y0c = 74 + 17 * 3; [['7', 190], ['5', 365]].forEach(([n, x0]) => CIF[n].forEach((q, y) => [...q].forEach((v, x) => { if (v === '1') { c.fillStyle = '#d9d2bf'; c.fillRect(x0 + x * px, y0 + y * px, px - 1, px - 1); } }))); c.fillStyle = '#d9d2bf'; c.fillRect(312, y0c, 16, 16); }

  // ---------- testi a piena definizione ----------
  function scritta(txt, x, y, corpo, alpha = 1, stile = '', al = 'left', col = '#f4f1e8') { o.save(); o.globalAlpha = alpha; o.font = `${stile} ${corpo}px "Bitstream Charter"`; o.textAlign = al; o.lineJoin = 'round';
    o.strokeStyle = 'rgba(12,12,14,.82)'; o.lineWidth = corpo * .16; o.strokeText(txt, x, y); o.fillStyle = col; o.fillText(txt, x, y); o.restore(); }
  function sottotitolo(t) { const s = cue.voci.find(v => t >= v.t - .05 && t < v.t + v.d + .55); if (!s) return; s.righe.forEach((r, i) => scritta(r, 960, 1012 - (s.righe.length - 1 - i) * 60, 48, 1, '', 'center', s.chi === 'borso' ? '#f3c9b4' : '#f4f1e8')); }

  function disegna(t) {
    const q = cue.scene, dentro = n => t >= q[n][0] && t < q[n][1], K = n => cl((t - q[n][0]) / (q[n][1] - q[n][0])); let nero = 0;
    const alto = Z.Y(1) - 372, basso = Z.Y(6) - 210;
    if (dentro('arrivo')) { const k = fra(t, 1.0, 6.8); piazza(t, mix(Z.X(-7) - 320, Z.X(-.8) - 320, k), mix(alto, basso, k)); nero = 1 - fra(t, .3, 1.6); }
    else if (dentro('incontro')) { const s = 3; piazza(t, Z.X(-2.8) - W / 2 / s, Z.Y(2.7) - H / 2 / s - 6, s); }
    else if (dentro('volto')) { const k = K('volto'), z = mix(13.5, 14, k), x = 320 - 24 * z, y = -mix(150, 166, k); ritratto(k, 'r_maurelio', x, x, y, y, z); parla(t, x, y, z); if (Math.abs(t - q.volto[0] - 2.6) < .09) palpebre(x, y, z, '#c99f82'); }
    else if (dentro('po')) { po(t, K('po')); nero = Math.max(1 - fra(t, q.po[0], q.po[0] + .5), fra(t, q.po[1] - .5, q.po[1])); }
    else if (dentro('pagina')) { pagina(K('pagina')); nero = 1 - fra(t, q.pagina[0], q.pagina[0] + .4); }
    else if (dentro('moneta')) moneta(t, K('moneta'));
    else if (dentro('data')) cifre();
    else if (dentro('domanda')) { const s = 2; piazza(t, Z.X(-2.8) - W / 2 / s - 20 + 24 * K('domanda'), Z.Y(2.4) - H / 2 / s - 26, s); }
    else if (dentro('domanda2')) { const k = K('domanda2'), z = mix(14.6, 15, k), x = 320 - 24 * z, y = -mix(182, 192, k); ritratto(k, 'r_maurelio', x, x, y, y, z); parla(t, x, y, z); if (Math.abs(t - q.domanda2[0] - 3) < .09) palpebre(x, y, z, '#c99f82'); }
    else if (dentro('risposta')) ritratto(K('risposta'), 'r_borso', 60, 48, -128, -134, 10.5);
    else if (dentro('titoli')) { c.fillStyle = '#17130f'; c.fillRect(0, 0, W, H); }
    else { const k = K('fine'); piazza(t, Z.X(-2.8) - 320, mix(basso, alto + 60, ease(k)), 1, { u: -2.2, v: 5, va: false }); nero = 0; }
    o.imageSmoothingEnabled = false; o.globalAlpha = 1; o.drawImage(buf, 0, 0, W * S, H * S);
    if (nero > 0) { o.fillStyle = `rgba(0,0,0,${nero})`; o.fillRect(0, 0, W * S, H * S); }
    if (dentro('arrivo')) scritta('Ferrara, piazza della Cattedrale', 96, 984, 54, fra(t, 1.4, 2.0) * (1 - fra(t, 4.4, 5.0)));
    if (dentro('data')) { const d = t - q.data[0]; if (d > 1.1 && d < 2.3) scritta('le sette e cinque?', 960, 800, 66, 1, 'italic', 'center', '#a89f8c'); else if (d > 2.4 && d < 3.6) scritta('sette a cinque?', 960, 800, 66, 1, 'italic', 'center', '#a89f8c'); else if (d > 4) scritta('7 maggio, festa di san Maurelio', 960, 800, 72, fra(d, 4, 4.4), '', 'center'); }
    if (dentro('moneta')) ['scritta dalle fonti,', 'disegno nostro'].forEach((r, i) => scritta(r, 1870, 70 + i * 38, 30, .8, '', 'right'));
    if (dentro('po')) scritta('disegno schematico', 1870, 70, 30, .8 * (1 - nero), '', 'right');
    if (dentro('titoli')) { const a = 1 - fra(t, q.titoli[1] - .5, q.titoli[1] - .1); scritta('I cinque duchi', 240, 500, 92, a); scritta('Tappa 1, piazza della Cattedrale', 240, 580, 44, a); scritta('Voci sintetiche. Fonti: Guarini 1621, Frizzi 1847.', 240, 900, 32, a, '', 'left', '#a89f8c'); }
    sottotitolo(t); return out;
  }
  return { prepara, disegna, out };
})();
