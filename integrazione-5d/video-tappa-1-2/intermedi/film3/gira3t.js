const {chromium}=require('/opt/node-tools/node_modules/playwright');const fs=require('fs');
// node gira3.js tappa cartella t1,t2 | node gira3.js tappa cartella 24 da a   (salta i fotogrammi dell'altra tappa e quelli già fatti)
(async()=>{const [,,tap,dir,a,da,fi]=process.argv;fs.mkdirSync(dir,{recursive:true});const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await b.newPage({viewport:{width:1280,height:720}});p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>m.type()==='error'&&console.log('C',m.text().slice(0,300)));
await p.addInitScript(()=>{window.__fermo=true});await p.goto('file:///home/user/film3/film3t.html#'+(tap==='2'?'loggia':'piazza'));await p.waitForFunction(()=>window.film,null,{timeout:20000});
const lg=fs.existsSync('loggia0.jpg')?'data:image/jpeg;base64,'+fs.readFileSync('loggia0.jpg').toString('base64'):'';await p.evaluate(u=>film.pronto(u),lg);
const I=await p.evaluate(()=>[film.DURATA,film.INIZI,film.CHI]);if(a==='info'){console.log(JSON.stringify(I));await b.close();return}
if(a==='cart'){const T=await p.evaluate(()=>film.TESTI);fs.writeFileSync('scarto.json',JSON.stringify(T));for(let i=0;i<T.length;i++){const u=await p.evaluate(i=>film.cartello_(i),i);fs.writeFileSync(dir+'/'+i+'.png',Buffer.from(u.split(',')[1],'base64'))}await b.close();return}
const chi=t=>{let i=I[1].length-1;while(i&&t<I[1][i]-1e-6)i--;return I[2][i]};let L=[];if(da===undefined)L=a.split(',').map(t=>[+t,(+t).toFixed(2).padStart(6,'0')]);else for(let i=+da;i<Math.min(+fi,Math.round(I[0]*a));i++)L.push([i/a,String(i).padStart(5,'0')]);
for(const [t,n] of L){const c=chi(t),f=dir+'/'+n+'.jpg';if(c==='B'||(c?c!=tap:tap!=='1')||(da!==undefined&&fs.existsSync(f)))continue;const u=await p.evaluate(t=>film.foto(t),t);fs.writeFileSync(f+'.p',Buffer.from(u.split(',')[1],'base64'));fs.renameSync(f+'.p',f)}
await b.close()})()
