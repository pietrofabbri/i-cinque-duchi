// ===== ANNO 5, PRIMA DELLA TAPPA 5-2: la crepa nel tubo, e Popper dimezza =====
ACQUA5 = .03;
const pop = persona('popper');
// il tubo di piombo che va all'orto, in vista perche' la terra si e' spostata
{ const B = new Impasto(true), m = M4; B.add(tubo([[-9, .10, .3], [-4, .12, -.2], [2, .10, .5], [9, .12, .0]], .16, 60), m(0, 0, 0), '#8d95a5'); for (const x of [-6.4, -2.2, 2.4, 6.2]) B.add(new THREE.TorusGeometry(.17, .05, 8, 18), m(x, .12, x < -3 ? .12 : x < 0 ? .0 : x < 4 ? .48 : .3, 1, 1, 1, 0, Math.PI / 2), '#6a7284'); TEN5.add(B.mesh(st.mat)); }
const PROVE502 = [[32, 1], [48, 0], [40, 1], [44, 0], [42, 0], [41, 0]];
function tubo502(t) { const D = DUR.meta, a = PARLA.popper1[0], b = PARLA.popper1[1] + .9, w = (b - a) / 6; foglio5('meta', t, 502, () => { const x = q => 110 + q * 16.6, y = 330; let lo = 0, hi = 64, n = 0; for (let i = 0; i < 6; i++) if (t > a + w * i + .35) { PROVE502[i][1] ? lo = PROVE502[i][0] : hi = PROVE502[i][0]; n = i + 1; }
  X.fillStyle = '#c3c8d2'; X.beginPath(); X.roundRect(x(0), y - 34, x(64) - x(0), 68, 14); X.fill(); X.fillStyle = '#6fa8c4'; X.fillRect(x(0) + 4, y - 12, x(40.5) - x(0) - 4, 24); X.strokeStyle = INK4; X.lineWidth = 6; X.beginPath(); X.roundRect(x(0), y - 34, x(64) - x(0), 68, 14); X.stroke();
  X.fillStyle = 'rgba(70,58,50,.62)'; if (lo > 0) X.fillRect(x(0), y - 37, x(lo) - x(0), 74); if (hi < 64) X.fillRect(x(hi), y - 37, x(64) - x(hi), 74);
  scr4('0', x(0), y + 88, 36, '#6a5a48', 1); scr4('64', x(64), y + 88, 36, '#6a5a48', 1); for (let i = 0; i < n; i++) { const [q, s] = PROVE502[i], u = i === n - 1; X.strokeStyle = s ? BLU4 : ROS4; X.lineWidth = u ? 9 : 5; X.beginPath(); X.moveTo(x(q), y - 62); X.lineTo(x(q), y + 44); X.stroke(); if (u) { scr4('' + q, x(q), y - 122, 60, INK4, 1); scr4(s ? 'acqua' : 'asciutto', x(q), y - 78, 38, s ? BLU4 : ROS4, 1); } } for (let i = 0; i < 6; i++) { X.fillStyle = i < n ? VER4 : '#d8ccb0'; X.beginPath(); X.arc(515 + i * 50, 512, 15, 0, 7); X.fill(); } scr4('prove', 440, 524, 38, '#6a5a48', 1, 'right'); }); }
const INQ = [
  ['orto', t => { const g = dice('paggio0', t), h = dice('alfonsoii0', t); tende5({ acqua: ACQUA5 }); pag5(-1.9, -.6, .35, 'paggio0', t, { bs: .4 + .4 * g, bd: .4 + .5 * g }); alf(TEN5, .7, -1.0, -.3, somma(parla('alfonsoii0', t), { bs: .3 + .3 * h, bd: .3 + 1.0 * h })); rip5(TEN5, 'orto', t, [.2, 3.6, 7.8], [-.4, 2.8, 4.4], [.0, 1.9, -5], [-.4, 1.8, -5], 50); giorno5(); velo('#14101c', 1 - rampa(0, .7, t)); }],
  ['legge', t => legge5('legge', 'lettore0', t, 'sabbia', () => pag5(-1.4, -2.6, -.9, 0, t))],
  ['bottega', t => { vienna5(); pop(VIE5, .2, -3.2, .05, ges5('popper0', t)); rip5(VIE5, 'bottega', t, [-1.2, 3.3, 4.8], [.6, 2.7, 1.6], [.6, 2.6, -7], [.8, 2.35, -7], 52); lumeA(); }],
  ['meta', t => tubo502(t)],
  ['torto', t => { vienna5(); pop(VIE5, -1.9, -3.1, -.2, ges5('popper2', t, .4, .4, .5, .3)); rip5(VIE5, 'torto', t, [-1.6, 2.9, 2.2], [-1.9, 2.7, 1.2], [-2.1, 2.3, -7], [-2.3, 2.3, -7], 50); lumeA(); }],
  ['buca', t => { const g = dice('paggio1', t); tende5({ acqua: ACQUA5 }); pag5(2.0, -.9, -.2, 'paggio1', t, { bs: .5 + .4 * g, bd: .5 + .5 * g }); leo(TEN5, -.4, -1.2, .25, ges5('leonora0', t, .5, .3, .1, .5)); rip5(TEN5, 'buca', t, [1.4, 2.9, 4.4], [.9, 2.7, 3.0], [.8, 1.8, -5], [.7, 1.8, -5], 50); giorno5(); }],
  ['titolo', t => titolo(t, () => INQ[5][2](DUR.buca), 'Metà della metà', 'Quinto anno, seconda tappa. Karl Popper')]].map(([n, f]) => [DUR[n], n, f]);
