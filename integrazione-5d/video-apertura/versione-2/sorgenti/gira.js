const {chromium}=require('/opt/node-tools/node_modules/playwright');const fs=require('fs');
// uso: node gira.js cartella t1,t2,...   |   node gira.js cartella fps da a (indici)
(async()=>{const [,,dir,a,da,fi]=process.argv;fs.mkdirSync(dir,{recursive:true});const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await b.newPage({viewport:{width:1280,height:720}});p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>m.type()==='error'&&console.log('C',m.text().slice(0,400)));
await p.addInitScript(()=>{window.__fermo=true});await p.goto('file:///home/user/film2/film2.html');await p.waitForFunction(()=>window.film,null,{timeout:20000});await p.evaluate(()=>film.pronto());
const D=await p.evaluate(()=>film.DURATA);let L;if(da===undefined)L=a==='info'?[]:a.split(',').map((t,i)=>[+t,String(i).padStart(3,'0')]);else{L=[];const N=Math.floor(D*a);for(let i=+da;i<Math.min(+fi,N);i++)L.push([i/a,String(i).padStart(5,'0')])}
if(a==='info')console.log(JSON.stringify(await p.evaluate(()=>[film.DURATA,film.INIZI])));
for(const [t,n] of L){const f=dir+'/'+n+'.jpg';if(da!==undefined&&fs.existsSync(f))continue;const u=await p.evaluate(t=>film.foto(t),t);fs.writeFileSync(f+'.p',Buffer.from(u.split(',')[1],'base64'));fs.renameSync(f+'.p',f)}
await b.close()})()
