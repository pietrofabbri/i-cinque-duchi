// ===== CORNICE: fregio miniato che cresce con i progressi; SUONO: corde pizzicate generate =====
class Cornice {
  constructor(cv) { this.cv = cv; this.x = cv.getContext('2d'); this.p = 0; this.meta = 1; this.fatto = -1; }
  misura(w, h) { const r = Math.min(devicePixelRatio || 1, 2); this.cv.width = w * r; this.cv.height = h * r; this.w = w; this.h = h; this.r = r; this.b = w < 760 ? 20 : 46; this.fatto = -1; this.semi(); }
  semi() { // elementi in ordine di crescita lungo il perimetro
    const { w, h, b } = this, m = b / 2, lati = [[m, h - m, m, m], [m, m, w - m, m], [w - m, m, w - m, h - m], [w - m, h - m, m, h - m]], tot = 2 * (w + h); let s = 0, k = 1; this.e = [];
    const r = () => rnd(k++ * 1.7); const passo = b * 1.25;
    for (const [x0, y0, x1, y1] of lati) { const L = Math.hypot(x1 - x0, y1 - y0), dx = (x1 - x0) / L, dy = (y1 - y0) / L, n = Math.max(2, Math.round(L / passo));
      for (let i = 0; i < n; i++) { const t = (i + .5) / n, x = x0 + dx * L * t, y = y0 + dy * L * t, g = i % 2 ? 1 : -1; this.e.push({ t: (s + L * t) / tot, x, y, a: Math.atan2(dy, dx), g, q: L / n, tipo: Math.floor(r() * 5), c: Math.floor(r() * 5), r1: r(), r2: r() }); } s += L; }
  }
  passo(dt) { const v = this.meta - this.p; if (Math.abs(v) > .0005) this.p += Math.sign(v) * Math.min(Math.abs(v), dt * (this.meta === 1 ? .2 : .11)); if (Math.abs(this.p - this.fatto) > .002 || this.fatto < 0) { this.fatto = this.p; this.dis(); } }
  dis() {
    const { x, w, h, b, r } = this; x.setTransform(r, 0, 0, r, 0, 0); x.clearRect(0, 0, w, h);
    x.fillStyle = '#17224d'; x.beginPath(); x.rect(0, 0, w, h); x.rect(b, b, w - 2 * b, h - 2 * b); x.fill('evenodd');
    x.lineWidth = b > 30 ? 3 : 2; x.strokeStyle = '#ffffff'; x.strokeRect(b - 1.5, b - 1.5, w - 2 * b + 3, h - 2 * b + 3); 
    const C = ['#4f86e0', '#e2502f', '#3fae86', '#e08ab0', '#f0b840'];
    for (const e of this.e) { const k = Math.min(1, (this.p - e.t) * 26); if (k <= 0) continue; const R = b * .34 * k; x.save(); x.translate(e.x, e.y); x.rotate(e.a); x.scale(1, e.g);
      x.strokeStyle = '#c9d6ff'; x.lineWidth = 1; x.beginPath(); x.moveTo(-e.q / 2, 0); x.bezierCurveTo(-e.q * .3, -b * .38, e.q * .2, -b * .38, e.q / 2, 0); x.stroke();
      x.beginPath(); for (let a = 0; a < 7 * k; a += .25) { const q = R * (1 - a / 8.5); x.lineTo(Math.cos(a + 3.6) * q, Math.sin(a + 3.6) * q); } x.stroke();
      const f = C[e.c]; if (e.tipo < 3) { const n = e.tipo === 0 ? 5 : 6; for (let i = 0; i < n; i++) { const a = i / n * 6.283; x.fillStyle = f; x.beginPath(); x.ellipse(Math.cos(a) * R * .45, Math.sin(a) * R * .45, R * .36, R * .24, a, 0, 7); x.fill(); x.stroke(); } this.oro(0, 0, R * .26); }
      else { x.fillStyle = f; for (const d of [-1, 1]) { x.beginPath(); x.moveTo(0, 0); x.quadraticCurveTo(R * .5 * d, -R * 1.1, R * 1.1 * d, -R * .2); x.quadraticCurveTo(R * .5 * d, R * .2, 0, 0); x.fill(); x.stroke(); } }
      for (const [px, py] of [[-e.q * .33, b * .2], [e.q * .34, -b * .27]]) { this.oro(px, py, b * .062 * k); x.strokeStyle = '#c9d6ff'; x.lineWidth = .7; for (let i = 0; i < 5; i++) { const a = i * 1.25 + e.r1 * 6; x.beginPath(); x.moveTo(px + Math.cos(a) * b * .075, py + Math.sin(a) * b * .075); x.lineTo(px + Math.cos(a) * b * .12, py + Math.sin(a) * b * .12); x.stroke(); } }
      x.restore(); }
  }
  oro(px, py, r) { const x = this.x, g = x.createRadialGradient(px - r * .4, py - r * .4, 0, px, py, r); g.addColorStop(0, '#fff3b8'); g.addColorStop(.5, '#e2ad3d'); g.addColorStop(1, '#8f5a17'); x.fillStyle = g; x.beginPath(); x.arc(px, py, Math.max(.1, r), 0, 7); x.fill(); x.strokeStyle = '#4a2f1d'; x.lineWidth = .8; x.stroke(); }
}

class Suono { // liuto con l'algoritmo di Karplus-Strong, modo dorico
  constructor() { this.on = true; this.modo = 0; this.liv = 0; this.pt = 0; this.i = 0; this.br = 0; this.cache = {}; }
  avvia() { if (this.c) { this.c.resume(); return; } try { this.c = new (window.AudioContext || window.webkitAudioContext)(); this.m = this.c.createGain(); this.m.gain.value = this.on ? .5 : 0; const d = this.c.createDelay(1), f = this.c.createGain(); d.delayTime.value = .27; f.gain.value = .28; this.m.connect(this.c.destination); this.m.connect(d); d.connect(f); f.connect(d); f.connect(this.c.destination); this.mu = this.c.createGain(); this.mu.gain.value = this.modo === 0 ? .8 : 0; this.mu.connect(this.c.destination); const e2 = this.c.createGain(); e2.gain.value = .5; this.mu.connect(e2); e2.connect(d); this.pt = this.c.currentTime + .8; } catch (e) { this.c = null; } }
  // 0 musica ed effetti, 1 solo effetti, 2 senza audio: nel gioco nessuna informazione passa solo dal suono
  muto() { this.modo = (this.modo + 1) % 3; this.on = this.modo < 2; this.volumi(); return this.modo; }
  volumi() { if (!this.c) return; const t = this.c.currentTime; this.m.gain.setTargetAtTime(this.on && !this.zitto ? .5 : 0, t, .05); this.mu.gain.setTargetAtTime(this.modo === 0 && !this.zitto && !this.sotto ? .8 : 0, t, .15); }
  corda(n) { if (this.cache[n]) return this.cache[n]; const sr = this.c.sampleRate, f = 146.83 * Math.pow(2, n / 12), N = Math.round(sr / f), L = Math.floor(sr * 2.2), b = this.c.createBuffer(1, L, sr), d = b.getChannelData(0); for (let i = 0; i < N; i++) d[i] = Math.random() * 2 - 1; for (let i = N; i < L; i++) d[i] = .4975 * (d[i - N] + (i > N ? d[i - N - 1] : 0)); for (let i = 0; i < L; i++) d[i] *= Math.min(1, (L - i) / (sr * .3)); return this.cache[n] = b; }
  nota(n, t, v = .3, dove) { if (!this.c) return; const s = this.c.createBufferSource(), g = this.c.createGain(); s.buffer = this.corda(n); g.gain.value = v; s.connect(g); g.connect(dove || this.m); s.start(Math.max(t, this.c.currentTime)); }
  suona(k) { if (!this.c) return; const t = this.c.currentTime; ({ prendi: [12, 19], giusto: [12, 16, 19, 24], errore: [1, 0], oro: [0, 7, 12, 16, 19, 24, 28, 31], macchia: [-11, -12, -10], voce: [7] }[k] || []).forEach((n, i) => this.nota(n, t + i * (k === 'oro' ? .11 : .075), k === 'voce' ? .07 : .32)); }
  silenzio(v) { this.zitto = v; this.volumi(); }
  frullo() { if (!this.c || !this.on) return; const sr = this.c.sampleRate, L = Math.floor(sr * .55), b = this.c.createBuffer(1, L, sr), d = b.getChannelData(0); let y = 0; for (let i = 0; i < L; i++) { y += .22 * (Math.random() * 2 - 1 - y); d[i] = y * Math.pow(Math.max(0, Math.sin(i / sr * 6.283 * 13)), 3) * (1 - i / L); } const s = this.c.createBufferSource(), g = this.c.createGain(); s.buffer = b; g.gain.value = .5; s.connect(g); g.connect(this.m); s.start(); }
  // flauto dolce: una sinusoide con poco soffio di armonici
  flauto(n, t, d, v) { const f = 293.66 * Math.pow(2, n / 12), g = this.c.createGain(); g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(v, t + .035); g.gain.setTargetAtTime(v * .75, t + .05, .12); g.gain.setTargetAtTime(0, t + Math.max(.06, d - .05), .035); g.connect(this.mu); for (const [k, a] of [[1, 1], [2, .16], [3, .07]]) { const o = this.c.createOscillator(), h = this.c.createGain(); o.frequency.value = f * k; h.gain.value = a; o.connect(h); h.connect(g); o.start(t); o.stop(t + d + .25); } }
  tamburo(t, v) { const o = this.c.createOscillator(), g = this.c.createGain(); o.frequency.setValueAtTime(150, t); o.frequency.exponentialRampToValueAtTime(62, t + .09); g.gain.setValueAtTime(v, t); g.gain.exponentialRampToValueAtTime(.001, t + .16); o.connect(g); g.connect(this.mu); o.start(t); o.stop(t + .18); }
  // melodia al flauto e al liuto, bordone di quinta scelto in modo che suoni bene con la nota in corso
  passo() { if (!this.c || this.modo || this.zitto) { if (this.c) this.pt = Math.max(this.pt, this.c.currentTime + .3); return; }
    while (this.pt < this.c.currentTime + .4) { const B = BRANI[this.br % BRANI.length], N = B.n; if (this.i >= N.length) { this.i = 0; this.br++; this.acc = 0; this.pt += 2.4; this.titolo = null; continue; } if (this.i === 0) { this.acc = 0; this.pros = 0; if (this.suTitolo) this.suTitolo(B.t); }
      const [n, d] = N[this.i++], t = Math.max(this.pt, this.c.currentTime + .02); if (n !== null) { this.flauto(n, t, d, .085); this.nota(n, t, .15, this.mu); }
      if (this.acc >= this.pros - .01) { const m = n === null ? 3 : ((n % 12) + 12) % 12, R = [3, 8, 5, 10, 0].find(r => [0, 7, 4, 3].includes((m - r + 24) % 12)) ?? 3; this.nota(R - 12, t, .24, this.mu); this.nota(R - 5, t + .05, .13, this.mu); this.tamburo(t, .10); if (d < .9) this.tamburo(t + .42, .045); this.pros = this.acc + .84; }
      this.acc += d; this.pt = t + d; } }
}
