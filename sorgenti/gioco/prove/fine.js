// chiude il livello rispondendo giusto a tutto (stato salvato), guarda il finale e il dialogo di uscita
const {chromium}=require('/opt/node22/lib/node_modules/playwright');(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage({viewport:{width:1000,height:640}});p.on('pageerror',e=>{console.log('ERR',e.message.slice(0,300));process.exit(1)});
await p.addInitScript(()=>{window.__fermo=true});await p.goto('file:///tmp/gioco/sito/index.html#'+process.argv[2]);await p.waitForFunction(()=>window.__g,null,{timeout:20000});await p.waitForTimeout(400);
console.log(await p.evaluate(()=>[...document.querySelectorAll('button')].filter(b=>b.offsetParent).map(b=>b.textContent.trim()).join(' | ')));
const testi=[];await p.click('text=Inizia');await p.evaluate(()=>{for(let i=0;i<20;i++)__g.passo(.05)});
const dlg=async()=>{for(let i=0;i<40;i++){const t=await p.evaluate(()=>{const d=document.querySelector('#dlg');return d.classList.contains('on')?d.textContent.trim():''});if(!t)break;if(testi.at(-1)!==t)testi.push(t);await p.evaluate(()=>{__g.azione();for(let i=0;i<30;i++)__g.passo(.05)});await p.waitForTimeout(40)}};
await dlg();testi.push('---- fine livello');
await p.evaluate(()=>{const g=__g;['INF','IT','FE','LA','EN','LIS'].forEach(k=>{g.S.fatti[k]=1;});g.apri('EL',[{...g.PRV.EL.passi.find(x=>x.t==='scegli')}])});
await p.evaluate(async()=>{const g=__g,d=t=>new Promise(r=>setTimeout(r,t));const o=g.G.p.o.find(o=>o[2])[1];[...document.querySelectorAll('#prova .opz button')].find(b=>b.textContent.trim()===o).click();for(let i=0;i<6&&g.G;i++){g.azione();for(let j=0;j<10;j++)g.passo(.05);await d(60)}});
await p.waitForTimeout(7600);await p.evaluate(()=>{for(let i=0;i<20;i++)__g.passo(.05);__g.st.disegna(__g.scena,__g.cam)});await p.screenshot({path:'/tmp/gioco/fine.png'});await dlg();console.log(testi.join('\n'));await b.close()})()
