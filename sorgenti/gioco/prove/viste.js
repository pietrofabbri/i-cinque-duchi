// dialoghi e alcune tavole di prova: node viste.js chiostro "IT:5,LA:0"
const {chromium}=require('/opt/node22/lib/node_modules/playwright');(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage({viewport:{width:1000,height:640}});p.on('pageerror',e=>{console.log('ERR',e.message.slice(0,300));process.exit(1)});
await p.addInitScript(()=>{window.__fermo=true});await p.goto('file:///tmp/gioco/sito/index.html#'+process.argv[2]);await p.waitForFunction(()=>window.__g,null,{timeout:20000});await p.waitForTimeout(500);
await p.evaluate(()=>{const g=__g;g.comincia();g.S.intro=0;g.U.uDraw.value=420});let n=0;
for(const v of process.argv[3].split(',')){const[k,i]=v.split(':');await p.evaluate(([k,i])=>{const g=__g;g.apri(k,g.PRV[k].passi.slice(+i).map(p=>({...p})));for(let j=0;j<30;j++)g.passo(.05);g.st.disegna(g.scena,g.cam)},[k,i]);await p.waitForTimeout(150);await p.screenshot({path:`/tmp/gioco/v${++n}_${process.argv[4]||0}.png`})}
await b.close()})()
