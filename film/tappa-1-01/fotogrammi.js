// node fotogrammi.js prova T1 T2 …   una tavola di istanti    |    node fotogrammi.js tutti CARTELLA I N   i fotogrammi, parte I di N
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
(async () => {
  const [modo, ...a] = process.argv.slice(2), T = JSON.parse(fs.readFileSync(path.join(__dirname, 'tempi.json')));
  const dur = JSON.parse(fs.readFileSync('/tmp/film/durate.json')); const bocca = JSON.parse(fs.readFileSync('/tmp/film/bocca.json')); T.voci.forEach(v => { v.d = dur[v.id]; v.bocca = bocca[v.id]; });
  const b = await chromium.launch(), p = await b.newPage(); p.on('pageerror', e => console.log('ERRORE', e.message));
  await p.goto('file://' + path.join(__dirname, '../../prototipo/index.html')); await p.addScriptTag({ path: path.join(__dirname, 'scena.js') });
  await p.evaluate(T => F.prepara(T), T);
  const foto = (t, q) => p.evaluate(([t, q]) => F.disegna(t).toDataURL('image/jpeg', q), [t, q]).then(s => Buffer.from(s.split(',')[1], 'base64'));
  if (modo === 'prova') for (const t of a) fs.writeFileSync(`/tmp/film/p_${t}.jpg`, await foto(+t, .9));
  else { const [dir, i, n] = [a[0], +a[1], +a[2]]; fs.mkdirSync(dir, { recursive: true }); const N = T.durata * T.fps; for (let f = i; f < N; f += n) fs.writeFileSync(`${dir}/${String(f).padStart(5, '0')}.jpg`, await foto(f / T.fps, .93)); }
  await b.close();
})();
