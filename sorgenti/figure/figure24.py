"""La figura nuova del film prima della tappa 1-24: Tancredi Mosti, comandante dei Bersaglieri del Po (1826-1903).
Nessun ritratto libero trovato: volto inventato, in prestito da un cortigiano di Schifanoia, con baffi e pizzo dell'Ottocento. Divisa scura, cappello alto con le piume e fascia tricolore: dal quadro della battaglia di Cornuda, il resto e' ricostruito.
python3 figure24.py scrive figure.pkl e volti.png con borso, paggio, mosti nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure11 import attacca,pelo_
from figure15 import gambe
u=np.linspace(0,2*np.pi,100)
def mosti():
    F=Fig();O=V(0,2.45,.03);ca='#deac88';cp='#2e211a';bl='#27324e';ro='#a3202f';oro='#c99a45'
    testa_vera(F,tuple(O),'c3','schifanoia-aprile-palio.jpg',cp,'#3f3024',carne=ca,taglio='corto',collo=.06,largo=.122,uniforme=.85,luce=.75)
    def baffi(p):
        q=np.stack([np.abs(p[...,0]),p[...,1],p[...,2]],-1);return su(cap(q,(.010,-.100,.294),(.090,-.125,.256),.024,.016),cap(q,(.090,-.125,.256),(.150,-.105,.222),.015,.005),.012)+.002*np.sin(p[...,0]*260+p[...,1]*160)
    attacca(F,'baffi',baffi,(-.19,-.17,.16),(.19,-.04,.34),.0055,O,cp,'pelo');attacca(F,'pizzo',lambda p:cap(p,(0,-.205,.262),(0,-.320,.245),.036,.010)+.003*np.sin(p[...,0]*180),(-.09,-.36,.16),(.09,-.15,.33),.0055,O,cp,'pelo')
    # cappello tondo a cilindro basso, tesa, coccarda e piume scure
    T=tornio([(-.012,.290),(0,.44),(.018,.445),(.030,.43),(.036,.315),(.05,.305),(.30,.285),(.325,.26),(.33,.001)],84,1,1.05,lambda q:.0*q);F.add('cappello',(T[0]+V(0,2.655,-.02),T[1]),'#1c1c22','velluto','testa');F.add('nastro',tubo(np.stack([.312*np.sin(u),2.72+0*u,-.02+.325*np.cos(u)],-1),.022,8),ro,'lino','testa')
    c=V(-.20,2.82,.215);F.add('cocc1',palla(tuple(c),.062,16,(1,1,.35)),'#3f7a4a','lino','testa');F.add('cocc2',palla(tuple(c+V(-.004,0,.014)),.042,16,(1,1,.35)),'#f3ede0','lino','testa');F.add('cocc3',palla(tuple(c+V(-.008,0,.026)),.022,14,(1,1,.4)),ro,'lino','testa')
    L=[]
    for i in range(7):w=.05*(i-3);L.append(pelo_(np.array([[-.24,2.84,.17],[-.38-.02*i,2.98+w*.8,.06],[-.46,2.98+w*1.6,-.12],[-.44,2.84+w*2,-.30]]),.050,i))
    F.add('piume',unisci(*L),'#1f3a30','pelo','testa')
    prof=[(2.09,.15,0),(2.02,.29,0),(1.90,.40,.01),(1.68,.405,.03),(1.45,.36,.03),(1.36,.355,.03),(1.18,.43,.06),(.98,.475,.07)]
    v,uv=veste(prof,11,seme=241,sz=.86,nv=130,nu=300,prof_p=.06);F.add('giubba',v,bl,'velluto','corpo',uv);R=lambda y:np.interp(y,[p[0] for p in prof][::-1],[p[1] for p in prof][::-1])*.86
    F.add('colletto',tubo(np.stack([.155*np.sin(u),2.09+.014*np.cos(u),.02+.152*np.cos(u)],-1),.045,10),ro,'velluto');F.add('bottoni',unisci(*[palla((s*(.085+.05*(y-1.4)),y,float(np.sqrt(R(y)**2-(.085*.86)**2))+.030),.023,10,(1,1,.55)) for s in(-1,1) for y in np.linspace(1.44,1.94,6)]),oro,'oro','corpo')
    F.add('cinturone',tubo(np.stack([.378*np.sin(u),1.385-.01*np.cos(u),.03+.378*.88*np.cos(u)],-1),.034,10),'#1c1714','cuoio');F.add('fibbia',palla((0,1.375,.375),.050,14,(1.2,.9,.4)),oro,'oro','corpo')
    # fascia tricolore di traverso
    for k,c in enumerate(('#3f7a4a','#f3ede0',ro)):
        t=np.linspace(-1,1,60);x=t*.33;y=1.68+t*.29+(k-1)*.055;r=np.interp(y,[p[0] for p in prof][::-1],[p[1] for p in prof][::-1])+.030;z=np.sqrt(np.maximum(.003,r**2-x**2))*.86+.02;F.add('fascia%d'%k,tubo(np.stack([x,y,z],-1),.031,8),c,'lino','corpo')
    gambe(F,'#3f4558','#3f4558','#17161a')
    for s in(-1,1):
        braccio(F,s,(s*.355,1.92,0),(s*.54,1.50,.08),(s*.34,1.36,.42),r=(.140,.122,.082),col=bl,mat='velluto',polso=(ro,'lino'),seme=s+241,manica=1.08,presa=.55 if s>0 else .2,ms=1.0,carne=ca);k='s' if s<0 else 'd'
        F.add('spallina_'+k,palla((s*.40,1.985,.0),.105,16,(1.25,.42,1.0)),oro,'oro','braccio_'+k)
    P=[V(.42,1.33,.10),V(.56,.90,-.06),V(.62,.50,-.16)];F.add('sciabola',tubo(np.array([P[0]+(P[1]-P[0])*t if t<1 else P[1]+(P[2]-P[1])*(t-1) for t in np.linspace(0,2,14)]),.028,10),'#6b6f78','oro','corpo');F.add('elsa',unisci(tubo(np.array([V(.40,1.33,.12),V(.36,1.44,.17),V(.33,1.52,.20)]),.022,8),palla((.41,1.34,.11),.05,10,(1.2,.4,1.2))),oro,'oro','corpo');return F
if __name__=='__main__':
    import pickle,time;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,mosti=mosti).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
