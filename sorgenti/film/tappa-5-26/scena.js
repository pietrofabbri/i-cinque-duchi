// ===== ANNO 5, PRIMA DELLA TAPPA 5-26: il paggio e gli ospiti, e una maschera che un programma vedeva meglio di una persona =====
ACQUA5 = .71;
function cento526(t) { const e = DUR.cento, q = sm(e * .10, e * .45, t); foglio5('cento', t, 681, () => { [['uomini, pelle chiara', 1, 60, VER4], ['donne, pelle scura', 35, 690, ROS4]].forEach(([s, n, x0, c]) => { scr4(s, x0 + 265, 106, 42, INK4, 1); for (let i = 0; i < 100; i++) { const r = Math.floor(i / 10), k = i % 10, p = (i * 37 + 11) % 100, on = p < n && p < 100 * q; X.fillStyle = on ? ROS4 : '#d8c8a4'; X.beginPath(); X.arc(x0 + 58 + k * 46, 146 + r * 34, on ? 15 : 12, 0, 7); X.fill(); } scr4(n === 1 ? '1 su 100' : '35 su 100', x0 + 265, 528, 48, c, sm(e * .42, e * .5, t)); }); }); }
const INQ = [
  ['ospiti', t => { tende5({ acqua: ACQUA5 }); alf(TEN5, 1.9, -1.1, 0, ges5('alfonsoii0', t)); leo(TEN5, -.5, -1.2, .35, ges5('leonora0', t)); pag5(4.2, -1.3, -.4, 0, t); lett5(-2.6, -1.7, .5, 0, t); rip5(TEN5, 'ospiti', t, [1.6, 3.5, 7.0], [1.4, 2.9, 5.2], [1.5, 1.8, -5], [1.4, 1.8, -5], 50); giorno5(); velo('#14101c', 1 - rampa(0, .7, t)); }],
  ['legge', t => legge5('legge', 'lettore0', t, 'sabbia', () => pag5(-1.4, -2.6, -.9, 0, t))],
  ['studio', t => { maschera5(Math.sin(t * 2.4) > -.75 ? 1 : 0); cosa5(BIA5, 'maschera0', t, -1.5, 0, -2.6, .22); rip5(MSK5, 'studio', t, [2.8, 3.6, 5.6], [-.2, 2.6, 2.9], [.6, 2.6, -8], [-.7, 2.1, -8], 54); lumeA(); }],
  ['foto', t => { maschera5(1); cosa5(BIA5, 'maschera1', t, -1.5, 0, -2.6, .3); rip5(MSK5, 'foto', t, [1.6, 3.6, 1.6], [3.4, 3.9, -.2], [2.4, 3.2, -8], [4.8, 3.9, -8], 50); lumeA(); }],
  ['cento', t => cento526(t)],
  ['titolo', t => titolo(t, () => INQ[2][2](DUR.studio), 'Sbaglia, ma con chi?', 'Quinto anno, ventiseiesima tappa. La maschera bianca')]].map(([n, f]) => [DUR[n], n, f]);
