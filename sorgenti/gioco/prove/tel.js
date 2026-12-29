// gioca tutte le prove della tappa scegliendo le risposte giuste dai dati, e fotografa ogni passo
const {chromium}=require('/opt/node22/lib/node_modules/playwright');(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage({viewport:{width:+(process.argv[4]||390),height:+(process.argv[5]||844)},deviceScaleFactor:1,hasTouch:true,isMobile:true});p.on('pageerror',e=>{console.log('ERR',e.message.slice(0,300));process.exit(1)});
await p.addInitScript(()=>{window.__fermo=true});await p.goto('file:///tmp/gioco/sito/index.html#'+(process.argv[2]||'chiostro'));await p.waitForFunction(()=>window.__g,null,{timeout:30000});await p.waitForTimeout(800);
await p.evaluate(()=>{const g=__g;g.comincia();g.S.intro=0;g.U.uDraw.value=420});
const r=await p.evaluate(async KK=>{const g=__g,dorme=t=>new Promise(r=>setTimeout(r,t)),out=[];const passi=n=>{for(let i=0;i<n;i++)g.passo(.05)};
for(const k of KK){g.apri(k);passi(20);await dorme(120);let giri=0,tipi='';
const PV=document.querySelector('#prova');while(g.G&&giri++<90){const G=g.G,p=G.p;if(!p||PV.classList.contains('risolto')){g.azione();passi(4);await dorme(50);continue}
 {const W=innerWidth,H=innerHeight,m=[];const pr=PV.getBoundingClientRect();if(pr.left<-1||pr.right>W+1)m.push('pannello fuori '+Math.round(pr.right));if(pr.bottom>H+1||pr.top<-1)m.push('pannello alto '+Math.round(pr.top)+'..'+Math.round(pr.bottom));
 for(const e of PV.querySelectorAll('button,.fb,h2,h3,p,b,span')){const q=e.getBoundingClientRect();if(!q.width)continue;if(q.right>W+1||q.left<-1)m.push('fuori: '+e.textContent.slice(0,30));if(e.tagName==='BUTTON'&&e.scrollWidth>e.clientWidth+2)m.push('testo largo: '+e.textContent.slice(0,30));}
 if(PV.scrollHeight>PV.clientHeight+2&&!/auto|scroll/.test(getComputedStyle(PV).overflowY))m.push('tagliato '+PV.scrollHeight+'/'+PV.clientHeight);if(m.length&&G.__m!==p){G.__m=p;out.push([k,p.t,(p.d||'').slice(0,40),[...new Set(m)].slice(0,3).join(' ; ')])}}
 const B=[...PV.querySelectorAll('.opz button')].filter(b=>!b.disabled),t=b=>(b.querySelector('span')||b).textContent.trim();const nd=x=>{const d=document.createElement('i');d.innerHTML=x;return d.textContent.trim()};let b;
 if(p.t==='scegli')b=B.find(b=>p.o.some(o=>o[2]&&nd(o[1])===t(b)));else if(p.t==='rifletti')b=B[0];
 else if(p.t==='componi'){const n=PV.querySelectorAll('.caselle u.q').length?[...PV.querySelectorAll('.caselle u')].findIndex(u=>u.classList.contains('q')):0;b=B.find(b=>t(b)===nd(p.p[n]))}
 else if(p.t==='smista'){b=B[p.q[0][1]]} else if(G.sol)b=G.sol();
 if(giri===1||tipi.at(-1)!==p.t[0])tipi+=p.t[0];
 if(!b){out.push([k,'NESSUN TASTO',p.t,p.d]);break} b.click();passi(2);await dorme(p.t==='smista'||p.t==='tieni'?200:25)
 if(!PV.classList.contains('risolto')&&PV.querySelector('.fb.no')?.textContent)out.push([k,'ERRORE',p.t,PV.querySelector('.fb').textContent])}
 out.push([k,giri,tipi,!!g.S.fatti[k]||!!g.S.extra?.[k],!!g.G]);}
return {out,card:document.querySelector('#ca')?.textContent,vis:Object.keys(localStorage)}},process.argv[3].split(','));console.log(JSON.stringify(r));await p.evaluate(()=>{for(let i=0;i<20;i++)__g.passo(.05);__g.st.disegna(__g.scena,__g.cam)});await p.screenshot({path:'/tmp/gioco/tel.png'});await b.close()})()
