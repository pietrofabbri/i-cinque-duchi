"""Figure del quinto anno. Volti da ritratti e fotografie vere (Commons); i colori delle foto in bianco e nero sono immaginati.
Alfonso II: figure18. Leonora d'Este: pettinatura e colletto dalla medaglia del MET (82240) fatta quando aveva quindici anni, di profilo; il viso di fronte e' in prestito dal ritratto di Lucrezia Borgia, sua nonna.
Chi e' vivo o e' morto da pochi anni non ha una figura."""
import sys;sys.argv=sys.argv[:1]
from anno4 import *
from figure18 import alfonso2,barba,gorgiera
def _t(F,O,n,cp,oc,ca,**k):testa_vera(F,tuple(O),n+'5',n+'5.jpg',cp,oc,carne=ca,**{**dict(taglio='niente',collo=.085,largo=.114,uniforme=.94,luce=.45),**k})
def leonora():
    F=Fig();O=V(0,2.41,.03);cp='#7a4a26';ca='#f0caad';ve='#3f7a72';gi='#d8b25a';u=np.linspace(0,2*np.pi,100)
    testa_vera(F,tuple(O),'lucrezia','lucrezia-dossi.jpg',cp,'#4a5a3a',carne=ca,taglio='niente',collo=.05,largo=.108,uniforme=.85,luce=.75,occhi_=1.12);sopracciglia(F,O,'#6a4426',.007)
    calotta_capelli(F,O,cp,fronte=.175,lati=.198,lungo=-.12,spesso=.018,mosso=.006)
    a=np.linspace(-2.0,2.0,40);tr=lambda f:tubo(np.stack([(.300+.030*np.cos(a*13+f))*np.sin(a),.115+.280*np.cos(a)+.018*np.sin(a*13+f),-.01-.05*np.abs(np.sin(a))+.026*np.sin(a*13+f)],-1)+O,.030,9)
    F.add('treccia',unisci(tr(0),tr(2.1),tr(4.2)),'#6a3e20','pelo','testa');c=O+V(0,.02,-.38);F.add('crocchia',unisci(*[tubo(np.stack([r*np.sin(u),r*np.cos(u),-.02+.05*k+.012*np.sin(7*u)],-1)+c,.045,10) for k,r in enumerate((.075,.125,.150))]),'#6a3e20','pelo','testa')
    F.add('perle',unisci(*[palla(tuple(O+V(.27*np.sin(q),.115+.268*np.cos(q),.050-.05*abs(np.sin(q)))),.013,8) for q in np.linspace(-1.5,1.5,19)]),'#f8f2e4','gemma','testa')
    corpo(F,ve,mat='velluto',P=DONNA,seme=501,pieghe=18,carne=ca,mani=(.35,.55),polso=('#f8f3e8','lino'),mm='broccato')
    # colletto alto e aperto davanti, come sulla medaglia
    w=np.linspace(-2.35,2.35,70);S=np.stack([np.stack([-(.165+.115*q)*np.sin(w),2.06+.16*q+.03*q*np.cos(w)*-1,-(.150+.125*q)*np.cos(w)+.02],-1) for q in np.linspace(0,1,8)]);v,t=griglia(S,False);n=normali(v,t);F.add('colletto',unisci((v,t),(v-n*.010,t[:,::-1])),ve,'velluto','corpo');F.add('orlo_c',tubo(S[-1],.017,8),'#f8f3e8','lino','corpo')
    y=np.linspace(1.90,1.40,8);r=raggio(DONNA,y);F.add('bottoni',unisci(*[palla((0,q,b*.87+.035),.022,10) for q,b in zip(y,r)]),gi,'oro','corpo');F.add('cintura',tubo(np.stack([.325*np.sin(u),1.33-.04*np.cos(u),.03+.325*.88*np.cos(u)],-1),.020,8),gi,'oro','corpo')
    y=np.linspace(1.28,.10,40);r=raggio(DONNA,y)
    for s in(-1,1):F.add('gallone_'+('s' if s<0 else 'd'),tubo(np.stack([s*(.05+.12*(1.28-y)),y,np.sqrt(np.maximum(.01,(r+.02)**2-(.05+.12*(1.28-y))**2))*.87+np.interp(y,[.05,.6,1.05,1.33],[.17,.13,.08,.03])],-1),.018,8),gi,'oro','corpo')
    return F
def fermi():
    F=Fig();O=V(0,2.43,.03);ca='#e0b08c';cp='#3a2c26';_t(F,O,'fermi',cp,'#6a7a80',ca,vivo=.9);calotta_capelli(F,O,cp,fronte=.345,lati=.212,lungo=-.10,spesso=.004);sopracciglia(F,O,cp,.010)
    completo(F,'#6a6660','#3a4a6a','x',carne=ca,panta='#55524e',seme=511,righe='#c9b98a',mani=(.55,.25));return F
def popper():
    F=Fig();O=V(0,2.42,.03);ca='#e6b898';cp='#d8d4cc';_t(F,O,'popper',cp,'#6a7a86',ca,vivo=.9,luce=.35);calotta_capelli(F,O,cp,fronte=.255,lati=.215,lungo=-.12,spesso=.010);sopracciglia(F,O,'#b8b0a4',.012)
    completo(F,'#4f5a48','#8a3a34','x',carne=ca,panta='#4a4640',gilet='#a08a5a',seme=512,mani=(.25,.45));return F
def newton():
    F=Fig();O=V(0,2.44,.03);ca='#e8b896';cp='#a89a88';_t(F,O,'newton',cp,'#5a5a50',ca,taglio='onde',collo=.07,luce=.6);sopracciglia(F,O,'#7a6654',.009)
    corpo(F,'#efe6d4',seme=513,pieghe=8,man='#6a4630',mm='velluto',polso=('#f8f3e8','lino'),carne=ca,mani=(.55,.25));mantello(F,'#6a4630',seme=514,apre=.42,orlo='#8a6040',basso=.10);pizzo_collo(F,lungo=.24,z=.40);return F
def neumann():
    F=Fig();O=V(0,2.42,.03);ca='#e6b494';cp='#2e2622';_t(F,O,'neumann',cp,'#4a3426',ca,vivo=.9,largo=.124);calotta_capelli(F,O,cp,fronte=.262,lati=.214,lungo=-.10,spesso=.008);sopracciglia(F,O,cp,.010)
    completo(F,'#34405a','#a8503c','x',carne=ca,panta='#34405a',seme=515,righe='#e8d8a8',fior='#f8f3e8',mani=(.75,.25));return F
def korolev():
    F=Fig();O=V(0,2.41,.03);ca='#e4b090';cp='#4a3a32';_t(F,O,'korolev',cp,'#4a3a2c',ca,vivo=.9,largo=.130);calotta_capelli(F,O,cp,fronte=.215,lati=.222,lungo=-.09,spesso=.010);sopracciglia(F,O,cp,.011)
    completo(F,'#5a5a66','#5a2f38','x',carne=ca,panta='#4a4a55',seme=516,mani=(.45,.25));F.add('medaglia',unisci(palla((-.20,1.80,.36),.030,12,(1,1,.4))),'#d9a93f','oro','corpo') if 0 else None;return F
def snow():
    F=Fig();O=V(0,2.44,.03);ca='#e6b898';cp='#6a4a34';_t(F,O,'snow',cp,'#5a6a72',ca,vivo=.9,luce=.3);calotta_capelli(F,O,cp,fronte=.275,lati=.212,lungo=-.12,spesso=.014,mosso=.006);sopracciglia(F,O,cp,.009)
    for s in(-1,1):attacca(F,'favorito_'+('s' if s<0 else 'd'),lambda p:ell(np.stack([p[...,0]*s,p[...,1],p[...,2]],-1),(.222,-.12,.055),(.045,.120,.070))+.004*np.sin(p[...,1]*90+p[...,2]*60),(min(s*.14,s*.32),-.28,-.06),(max(s*.14,s*.32),.04,.17),.0065,O,cp,'pelo')
    abito_corto(F,'#2f3440','#c9b48a',calze='#4a4a50',brache='#4a4a50',seme=517,carne=ca,bottoni='#8a7a50',mani=(.45,.35));u=np.linspace(0,2*np.pi,100);F.add('colletto',tubo(np.stack([.165*np.sin(u),2.10+.012*np.cos(u),.03+.160*np.cos(u)],-1),.045,10),'#f8f3e8','lino','corpo');F.add('fiocco',unisci(palla((0,2.04,.265),.036,12),*[palla((s*.085,2.045,.25),.055,14,(1.35,.75,.55)) for s in(-1,1)]),'#1f1c22','velluto','corpo');return F
def borges():
    F=Fig();O=V(0,2.43,.03);ca='#e0b090';cp='#3a2e2a';_t(F,O,'borges',cp,'#5a5048',ca,vivo=.9,luce=.5);calotta_capelli(F,O,cp,fronte=.225,lati=.214,lungo=-.13,spesso=.016);sopracciglia(F,O,cp,.011)
    completo(F,'#7a5a42','#4a3a5a','x',carne=ca,panta='#5a4638',seme=518,mani=(.85,.25));F.add('bastone',tubo([(-.35,1.55,.50),(-.40,.03,.62)],.026,12),'#4a2f20','cuoio','corpo');F.add('pomolo',palla((-.35,1.56,.50),.045,14),'#d3a043','oro','corpo');return F
def dijkstra():
    F=Fig();O=V(0,2.43,.03);ca='#e8b494';cp='#a08a72';_t(F,O,'dijkstra',cp,'#6a7a86',ca,luce=.4);calotta_capelli(F,O,cp,fronte=.215,lati=.222,lungo=-.14,spesso=.014,mosso=.006);barba(F,O,'#a08a72');occhiali(F,O,'#c9a24a')
    completo(F,'#c25a34','#c25a34','x',carne=ca,panta='#5a5a50',seme=519,mani=(.55,.25));return F
def shannon():
    F=Fig();O=V(0,2.45,.03);ca='#e8b898';cp='#2f2a2c';_t(F,O,'shannon',cp,'#5a7a8a',ca,vivo=.9,luce=.45,largo=.106);calotta_capelli(F,O,cp,fronte=.205,lati=.216,lungo=-.10,spesso=.026);sopracciglia(F,O,cp,.010)
    completo(F,'#5a6a86','#c9a24a','x',carne=ca,panta='#4a566e',seme=520,mani=(.45,.45));return F
def church():   # volto inventato: nessuna fotografia libera; lineamenti di un cortigiano di Schifanoia, capelli bianchi e occhiali tondi
    F=Fig();O=V(0,2.42,.03);ca='#e8bc9c';cp='#e2ded6';testa_vera(F,tuple(O),'c3','schifanoia-aprile-palio.jpg',cp,'#5a6a7a',carne=ca,taglio='niente',collo=.085,largo=.122,uniforme=.94,luce=.45);calotta_capelli(F,O,cp,fronte=.245,lati=.218,lungo=-.11,spesso=.013);sopracciglia(F,O,'#cfc9be',.011);occhiali(F,O,'#4a4a52')
    completo(F,'#3f4a5e','#6a2f3a','x',carne=ca,panta='#3f4a5e',gilet='#5a6478',seme=521,mani=(.35,.55));return F
def salva5(*N):
    """scrive figure.pkl e volti.png con borso, paggio, alfonso2, leonora e le figure date per nome"""
    import pickle,time;D={};G=globals()
    for n in('borso','paggio','alfonso2','leonora')+N:
        t=time.time();F=abbassa((getattr(f,n) if n in('borso','paggio') else G[n])());D[n]=dict(p=F.p,piv=F.piv);print(n,round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
