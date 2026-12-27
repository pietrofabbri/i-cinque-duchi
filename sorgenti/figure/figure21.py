"""Le figure nuove dei film prima delle tappe 1-21 e 1-22: Biagio Rossetti (architetto, 1447-1516) ed Ercole I d'Este (1431-1505).
Rossetti: nessun ritratto trovato. Volto inventato, in prestito da un cavaliere di Schifanoia, piu' vecchio; compasso e rotolo sono quelli del mestiere.
Ercole I: copia di Dosso Dossi: capelli grigi, berretto nero con la medaglia, armatura sulle braccia, sopravveste cremisi a disegni d'oro.
python3 figure21.py rossetti|ercole1 scrive figure.pkl e volti.png con borso, paggio e quella figura nella cartella corrente. Poi esporta.py."""
import sys;CHI=sys.argv[1:] or['rossetti','ercole1'];sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure4 import scarpe
from figure11 import attacca
from figure15 import gambe
from figure18 import barba
u=np.linspace(0,2*np.pi,100)
def rossetti():
    F=Fig();O=V(0,2.45,.03);ca='#d9a57e';cp='#8d8378';ve='#7a5230'
    testa_vera(F,tuple(O),'cavaliere','schifanoia-cavalieri.jpg',cp,'#4a4a3a',carne=ca,taglio='caschetto',collo=.06,largo=.122,uniforme=.8,luce=.75);barba(F,O,'#978d82',giu=.31,largo=.196)
    b=tornio([(-.03,.318),(0,.330),(.05,.334),(.10,.322),(.13,.330),(.20,.318),(.27,.262),(.31,.15),(.315,.001)],84,1,1.05,lambda q:.008*np.sin(9*q));F.add('berretto',(b[0]+V(0,2.63,.0),b[1]),'#2f3b52','velluto','testa')
    v,uv=veste([(2.05,.17,0),(1.97,.33,0),(1.84,.425,.01),(1.6,.42,.02),(1.38,.385,.04),(1.30,.38,.04),(1.10,.45,.08),(.70,.53,.12),(.52,.555,.13)],17,seme=221,nv=130,nu=300,sz=.86);F.add('veste',v,ve,'velluto','corpo',uv);V0=v[0].reshape(130,300,3)[-2];F.add('orlo',tubo(np.vstack([V0,V0[:1]]),.030,8),'#c9b48a','lino','corpo')
    F.add('collo',tubo(np.stack([.170*np.sin(u),2.075+.012*np.cos(u),.02+.165*np.cos(u)],-1),.032,10),'#f3ede0','lino');F.add('cintura',tubo(np.stack([.405*np.sin(u),1.335-.02*np.cos(u),.03+.405*.88*np.cos(u)],-1),.028,8),'#3a2216','cuoio')
    F.add('borsa',mesh(lambda p:ell(p,(-.30,1.17,.34),(.105,.125,.055)),(-.44,1.02,.26),(-.18,1.32,.42),.009),'#5a3620','cuoio','corpo');gambe(F,'#4a4f5e','#4a4f5e','#2a1d18')
    for s in(-1,1):braccio(F,s,(s*.35,1.90,0),(s*.53,1.50,.08),(s*.34,1.36,.42),r=(.150,.135,.088),col=ve,mat='velluto',polso=('#f3ede0','lino'),seme=s+221,manica=1.15,presa=.7,ms=1.0,carne=ca)
    # compasso nella destra di chi guarda, rotolo nell'altra
    P=V(.34,1.74,.52);F.add('compasso',unisci(tubo(np.stack([P+(V(.25,1.12,.56)-P)*t for t in np.linspace(0,1,8)]),.014,8),tubo(np.stack([P+(V(.47,1.12,.60)-P)*t for t in np.linspace(0,1,8)]),.014,8),palla(tuple(P),.032,12)),'#c79a48','oro','braccio_d')
    A,B=V(-.62,1.30,.40),V(-.06,1.44,.50);F.add('rotolo',tubo(np.stack([A+(B-A)*t for t in np.linspace(0,1,10)]),.052,14),'#eedfb8','lino','braccio_s');F.add('nastro',tubo(np.stack([A+(B-A)*t for t in np.linspace(.46,.54,4)]),.056,14),'#a3202f','lino','braccio_s');return F
def ercole1():
    F=Fig();O=V(0,2.47,.03);ca='#dca982';cp='#8b867c';ro='#7d1f2e';ac='#8b929c';ne='#1f1d24'
    testa_vera(F,tuple(O),'ercole1','ercole1-dossi.jpg',cp,'#4a4638',carne=ca,taglio='caschetto',collo=.07,largo=.128,uniforme=.7,luce=.7)
    def ber(p):
        y=p[...,1]-.05*p[...,0];q=np.stack([p[...,0],y,p[...,2]],-1);d=su(ell(q,(0,.275,-.03),(.365,.085,.365)),ell(q,(0,.225,-.04),(.318,.12,.328)),.04);d=np.maximum(d,.155+.08*p[...,2]-y);d=np.maximum(d,-ell(p,(0,.08,-.045),(.285,.24,.285)));return d+.004*np.sin(np.arctan2(p[...,0],p[...,2])*11)*np.clip((y-.2)*8,0,1)
    attacca(F,'berretto',ber,(-.46,.05,-.48),(.46,.46,.42),.0100,O,ne,'velluto');F.add('medaglia',palla(tuple(O+V(.15,.235,.288)),.050,16,(.85,1.15,.4)),'#c99a45','oro','testa')
    v,uv=veste([(2.03,.20,0),(1.95,.35,0),(1.82,.435,.01),(1.6,.43,.02),(1.40,.385,.03),(1.33,.38,.03),(1.12,.50,.09),(.86,.60,.13),(.72,.625,.14)],15,seme=222,nv=130,nu=300,sz=.88);F.add('sopravveste',v,ro,'broccato','corpo',uv);V0=v[0].reshape(130,300,3)[-2];F.add('orlo',tubo(np.vstack([V0,V0[:1]]),.028,8),'#b98a3c','oro','corpo')
    F.add('gorgera',unisci(*[tubo(np.stack([r*np.sin(u),y+.010*np.cos(u),.02+r*.96*np.cos(u)],-1),.026,10) for y,r in((2.09,.170),(2.045,.205),(2.0,.245))]),ac,'oro','corpo');F.add('cintura',tubo(np.stack([.405*np.sin(u),1.36-.03*np.cos(u),.03+.405*.9*np.cos(u)],-1),.026,8),'#2a1a16','cuoio')
    gambe(F,'#2f2a34','#2f2a34','#1f1a1c')
    for s in(-1,1):
        braccio(F,s,(s*.36,1.90,0),(s*.55,1.50,.08),(s*.36,1.38,.42),r=(.135,.115,.082),col=ac,mat='oro',polso=(ac,'oro'),seme=s+223,manica=1.0,presa=.7 if s>0 else .2,ms=1.05,carne=ca);k='s' if s<0 else 'd'
        F.add('spallaccio_'+k,unisci(*[mesh(lambda p,i=i:np.maximum(np.abs(ell(p,(s*(.385+.03*i),1.90-.085*i,.01),(.165-.008*i,.125,.175-.006*i)))-.010,1.84-.085*i-p[...,1]),(min(s*.18,s*.66),1.60,-.22),(max(s*.18,s*.66),2.08,.24),.0095) for i in range(3)]),ac,'oro','braccio_'+k)
    a,b=V(.36,1.30,.46),V(.48,1.88,.52);F.add('penna',tubo(np.stack([a+(b-a)*t for t in np.linspace(0,1,14)]),np.interp(np.linspace(0,1,14),[0,.3,.6,.9,1],[.008,.010,.040,.030,.004]),8),'#f3ede0','lino','braccio_d');return F
if __name__=='__main__':
    import pickle,time;D={};G=dict(borso=f.borso,paggio=f.paggio,rossetti=rossetti,ercole1=ercole1)
    for n in['borso','paggio',*CHI]:
        t=time.time();F=abbassa(G[n]());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
