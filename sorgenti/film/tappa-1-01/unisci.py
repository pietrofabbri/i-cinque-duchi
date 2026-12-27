# mette la scena dentro la pagina del gioco: python3 unisci.py <index.html del gioco> <base.js dei film> <uscita>
import sys,json
g,b,o=sys.argv[1:];g=open(g).read();b=open(b).read()
import os;D=os.path.dirname(os.path.abspath(__file__))+'/'
assert g.count("uniform sampler2D uMot;")==1;g=g.replace("uniform sampler2D uMot;","uniform sampler2D uMot; uniform float uSmor;",1)
v="col_=col_/(1.+col_*.32)*1.12;";assert v in g
# uSmor: la figura perde i colori a chiazze e resta il disegno
g=g.replace(v,v+"if(uSmor>0.){float l=dot(sqrt(clamp(col_,0.,1.)),vec3(.3,.6,.1)),q=smoothstep(-.02,.10,uSmor-.02-.72*fbm(vW.xy*1.5+vW.z*.6));float tr=riga((vW.x+vW.y)*6.5,.10)*(1.-smoothstep(.22,.50,l));vec3 ca=vec3(.93,.92,.89)*(.74+.30*smoothstep(.12,.62,l));ca=mix(ca,vec3(.36,.29,.25),tr*.55);col_=mix(col_,ca*ca,q);}",1)
assert 'const U = {' in g;g=g.replace('const U = {','const U = { uSmor: { value: 0 },',1)
t=json.load(open(D+'tempi.json'))
pre="const MAC=new THREE.Group(),porta=new THREE.Group();{const a=new THREE.Group(),m=new THREE.Mesh();MAC.add(a,m);MAC.userData.m=m;scena.add(MAC)}\n"
dati=f"const DUR={json.dumps(t['dur'])},PARLA={json.dumps(t['parla'])},PANI={t['pani']},METRI={t['metri']},PG='Il paggio',SM='San Maurelio';\nconst TESTI={json.dumps(t['testi'],ensure_ascii=False)};\n"
fine=open(D+'fine.js').read()
i=g.rindex("return { storia, sveglia");open(o,'w').write(g[:i]+"if(TAP===1){\n"+pre+b+dati+open(D+'scena1.js').read()+open(D+'cartello.js').read()+fine+"\n}\n"+g[i:])
