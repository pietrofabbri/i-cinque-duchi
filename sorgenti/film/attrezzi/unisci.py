"""Mette le scene di un film dentro la pagina del gioco: cosi' stoffe, volti, luce e linee sono le stesse.
python3 unisci.py gioco.html figure_dati.js cartella_film uscita.html luogo1 luogo2…   (tempi.json sta nella cartella di lavoro)"""
import sys,json,os
g,dati,film,o,*luoghi=sys.argv[1:];QUI=os.path.dirname(os.path.abspath(__file__));BASE=QUI+'/../tappa-1-01/base.js'
g=open(g).read();i=g.index('const FIG_DATI=');j=g.index('\n',g.index('FIG_NV=',i));g=g[:i]+open(dati).read().strip()+"FIG_DATI.g.maurelio??=FIG_DATI.g.borso;"+g[j:]   # il gioco vuole la figura di Maurelio anche se il film non la usa
for a,b in (('sh=ombra(vW,N);float w=','sh=mix(ombra(vW,N),1.,.20);float w='),('N.y*.5+.5)*a2;','N.y*.5+.5)*max(a2,.34);'),('if(fu<=0.)return 0.;','if(fu<=0.||uVarco>5.)return 0.;')):   # nei film le figure stanno spesso in ombra: mani e pieghe non devono diventare nere. uVarco=9 toglie i banchi di nebbia del gioco (paesaggi aperti: funzione senzaNebbia())
    assert a in g,a;g=g.replace(a,b)
t=json.load(open('tempi.json'));pre="const MAC=new THREE.Group(),porta=new THREE.Group();{const a=new THREE.Group(),m=new THREE.Mesh();MAC.add(a,m);MAC.userData.m=m;scena.add(MAC)}\n"
D=f"const DUR={json.dumps(t['dur'])},PARLA={json.dumps(t['parla'])},TESTI={json.dumps(t['testi'],ensure_ascii=False)};\n"
L=''.join(open(f'{QUI}/../luoghi/{l}.js').read()+'\n' for l in luoghi)
i=g.rindex("return { storia, sveglia");open(o,'w').write(g[:i]+"if(TAP===1){\n"+pre+open(BASE).read()+D+L+open(film+'/scena.js').read()+open(QUI+'/cartello.js').read()+open(QUI+'/fine.js').read()+"\n}\n"+g[i:])
