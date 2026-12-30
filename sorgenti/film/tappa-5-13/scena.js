// ===== ANNO 5, PRIMA DELLA TAPPA 5-13: il servo del duca, e la macchina sul prato che aggiunge una tacca =====
ACQUA5 = .32;
// la testina parte dalla casella 1, scorre le quattro tacche e ne scrive una quinta
const dove513 = t => { const [a, b] = PARLA.macchina1, u = clamp((t - a - .2) / (b - a - .2), 0, 1) * 6, i = Math.floor(u); return 1 + Math.min(6, i + sm(.45, .95, u - i)); };
const INQ = [
  ['servo', t => { tende5({ acqua: ACQUA5 }); alf(TEN5, .4, -1.2, .1, ges5('alfonsoii0', t)); leo(TEN5, -1.6, -1.6, .4, { bs: .3, bd: .3 }); pag5(2.4, -1.6, -.4, 0, t); rip5(TEN5, 'servo', t, [.6, 3.3, 6.0], [.4, 2.8, 3.8], [.6, 1.9, -5], [.4, 2.0, -5], 50); giorno5(); velo('#14101c', 1 - rampa(0, .7, t)); }],
  ['legge', t => legge5('legge', 'lettore0', t, 'verde', () => pag5(-1.4, -2.6, -.9, 0, t))],
  ['prato', t => { prato5(4, 1, t, 'macchina0'); rip5(PRA5, 'prato', t, [2.6, 3.6, 6.2], [-1.6, 2.5, 1.0], [1.2, 2.6, -8], [-1.8, 1.7, -8], 54); }],
  ['nastro', t => { const d = dove513(t); prato5(d > 6.98 ? 5 : 4, d, t, 'macchina1'); const x = -3.9 + d * .65; ripresa(PRA5, [x * .75 + .2, 2.7, .7], [x * .75, 1.35, -8], 50); }],
  ['uno', t => { prato5(5, 7, t, 'macchina2'); rip5(PRA5, 'uno', t, [1.2, 2.5, .2], [-.4, 2.8, 2.2], [.7, 1.6, -8], [-.2, 1.9, -8], 50); }],
  ['firma', t => { tende5({ acqua: ACQUA5 }); leo(TEN5, -3.1, -3.2, .05, ges5('leonora0', t, .7, .5, .1, .4)); alf(TEN5, -.8, -2.7, -.5, { bs: .3, bd: .3 }); rip5(TEN5, 'firma', t, [-1.7, 2.8, 2.7], [-2.2, 2.7, 1.8], [-1.9, 1.9, -5], [-2.3, 1.95, -5], 50); giorno5(); }],
  ['titolo', t => titolo(t, () => INQ[4][2](DUR.uno), 'Ho aggiunto uno', 'Quinto anno, tredicesima tappa. La macchina di Turing')]].map(([n, f]) => [DUR[n], n, f]);
