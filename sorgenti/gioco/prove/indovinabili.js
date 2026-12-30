// indovinabili.js: quante volte la risposta giusta di una domanda a scelta e' la piu' lunga (e quindi si indovina senza sapere).
// uso: node sorgenti/gioco/prove/indovinabili.js [scarto]   elenca le domande in cui supera le altre di almeno «scarto» lettere (di solito 9)
const fs = require('fs'), D = __dirname + '/../../../dati/tappe-nuove/', min = +process.argv[2] || 9;
const pulito = s => String(s).replace(/\[\[[^|\]]*\||\]\]|<[^>]+>/g, ''); let n = 0, lunghe = 0; const casi = [];
for (const f of fs.readdirSync(D).filter(f => /^tappa-\d-\d\d\.js$/.test(f)).sort()) {
  const s = fs.readFileSync(D + f, 'utf8'), nomi = [...s.matchAll(/^const (PRV\w*|RIC\w*) *=/gm)].map(m => m[1]); let dati;
  try { dati = new Function(s + '\nreturn [' + nomi + '];')(); } catch (e) { console.log(f, 'non letto:', e.message); continue; }
  const gira = o => { if (!o || typeof o !== 'object') return; if (Array.isArray(o.o) && o.o.length > 1 && o.o.every(r => Array.isArray(r) && r.length >= 3)) {
    const g = o.o.findIndex(r => r[2]); if (g >= 0) { const l = o.o.map(r => pulito(r[1]).length), d = l[g] - Math.max(...l.filter((_, i) => i !== g)); n++; if (d > 0) lunghe++; if (d >= min) casi.push(`${f.slice(6, 10)}  +${d}  ${pulito(o.d || '').slice(0, 90)}`); } }
    Object.values(o).forEach(gira); };
  gira(dati);
}
console.log(casi.join('\n')); console.log(`${n} domande; la giusta e' la piu' lunga in ${lunghe} (${Math.round(100 * lunghe / n)}%, a caso sarebbe il 33%); oltre lo scarto di ${min}: ${casi.length}`);
