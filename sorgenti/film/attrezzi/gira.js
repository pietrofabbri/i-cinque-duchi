const {chromium}=require('/opt/node22/lib/node_modules/playwright');const fs=require('fs');
// node gira.js cartella t1,t2 | node gira.js cartella 24 resto modulo | node gira.js cartella cart
(async()=>{const [,,dir,a,resto,mod]=process.argv;fs.mkdirSync(dir,{recursive:true});const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await b.newPage({viewport:{width:1280,height:720}});p.on('pageerror',e=>console.log('ERR',e.message.slice(0,500)));p.on('console',m=>m.type()==='error'&&!/ERR_FILE/.test(m.text())&&console.log('C',m.text().slice(0,900)));
await p.addInitScript(()=>{window.__fermo=true});await p.goto('file://'+process.cwd()+'/film.html#piazza');await p.waitForFunction(()=>window.film,null,{timeout:30000});await p.evaluate(()=>film.pronto());
const D=await p.evaluate(()=>film.DURATA);
if(a==='cart'){const T=await p.evaluate(()=>film.TESTI);fs.writeFileSync('testi.json',JSON.stringify(T));for(let i=0;i<T.length;i++){const u=await p.evaluate(i=>film.cartello_(i),i);fs.writeFileSync(dir+'/'+i+'.png',Buffer.from(u.split(',')[1],'base64'))}console.log(D,T.length);await b.close();return}
let L=[];if(resto===undefined)L=a.split(',').map(t=>[+t,(+t).toFixed(2).padStart(6,'0')]);else for(let i=+resto;i<Math.round(D*a);i+=+mod)L.push([i/a,String(i).padStart(5,'0')]);
for(const [t,n] of L){const f=dir+'/'+n+'.jpg';if(resto!==undefined&&fs.existsSync(f))continue;const u=await p.evaluate(t=>film.foto(t),t);fs.writeFileSync(f+'.p',Buffer.from(u.split(',')[1],'base64'));fs.renameSync(f+'.p',f)}
await b.close()})()
