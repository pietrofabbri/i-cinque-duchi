"""La figura nuova del film prima della tappa 1-15: Francesco del Cossa, pittore (verso il 1436 - 1478).
Di lui non si conosce nessun ritratto sicuro. Il volto e' quello di un cortigiano senza nome che Cossa stesso ha dipinto dietro a Borso, nel mese di aprile a Schifanoia. Berretto dallo stesso affresco; grembiule e pennello immaginati.
python3 figure15.py scrive figure.pkl e volti.png con borso, paggio, cossa nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
def gambe(F,c1,c2,sc):
    for s,c in((-1,c1),(1,c2)):
        k='s' if s<0 else 'd';co=mesh(lambda p:su(cap(p,(0,.0,0),(0,-.47,.015),.130,.092),ell(p,(0,-.05,-.03),(.13,.13,.13)),.06),(-.19,-.62,-.2),(.19,.18,.2),.013);ga=mesh(lambda p:su(su(cap(p,(0,0,0),(0,-.44,0),.090,.058),ell(p,(0,-.15,-.032),(.080,.15,.07)),.05),sfera(p,(0,.0,.02),.086),.04),(-.15,-.55,-.15),(.15,.13,.15),.011);pi=mesh(lambda p:su(ell(p,(0,-.475,.02),(.07,.07,.10)),ell(p,(0,-.505,.13),(.058,.042,.115)),.05),(-.1,-.57,-.12),(.1,-.38,.27),.01)
        an=V(s*.150,1.02,0);gi=an+V(0,-.47,.015);F.add('coscia_'+k,(co[0]+an,co[1]),c,'lino','coscia_'+k);F.piv['coscia_'+k]=an;F.add('gamba_'+k,(ga[0]+gi,ga[1]),c,'lino','gamba_'+k);F.piv['gamba_'+k]=gi;F.add('scarpa_'+k,(pi[0]+gi,pi[1]),sc,'cuoio','gamba_'+k)
def cossa(viso=('cossa','schifanoia-aprile-dettaglio-960.jpg'),ca='#e0ab86',cp='#4a3020',ve='#5b6b3a',be='#8a4a5e',calze='#7a2f2a'):
    F=Fig();O=V(0,2.42,.03)
    testa_vera(F,tuple(O),*viso,cp,'#4a3420',carne=ca,taglio='corto',collo=.055,largo=.120,uniforme=.85,luce=.8,naso=.6)
    v,uv=veste([(2.10,.14,0),(2.02,.28,0),(1.90,.385,.02),(1.66,.395,.05),(1.44,.36,.06),(1.36,.35,.06),(1.26,.39,.10),(1.08,.44,.15),(.92,.47,.17)],15,seme=151,sz=.86,nv=130,nu=280);F.add('farsetto',v,ve,'velluto','corpo',uv)
    u=np.linspace(0,2*np.pi,100);F.add('collo',tubo(np.stack([.155*np.sin(u),2.085+.012*np.cos(u),.02+.150*np.cos(u)],-1),.030,10),'#f3ede0','lino')
    # grembiule bianco, con le ditate di colore
    y=np.linspace(1.86,.86,40);R=np.interp(y[::-1],[.86,1.08,1.26,1.36,1.44,1.66,1.90],[.515,.485,.435,.392,.402,.437,.425])[::-1];la=np.interp(y[::-1],[.86,1.34,1.40,1.86],[1.15,1.05,.75,.62])[::-1];q=np.linspace(-1,1,60);A=q[None]*la[:,None];r=R[:,None]*(1+.018*np.sin(A*9)*np.clip((1.4-y)*2,0,1)[:,None]);S=np.stack([r*np.sin(A),np.repeat(y[:,None],60,1),r*np.cos(A)*.90],-1);vv,tt=griglia(S,False);nn=normali(vv,tt);tt2=tt if nn[len(nn)//2,2]>0 else tt[:,::-1];F.add('grembiule',unisci((vv,tt2),(vv*V(.975,1,.975),tt2[:,::-1])),'#ece2cc','lino')
    F.add('laccio',tubo(np.stack([.410*np.sin(u),1.375-.01*np.cos(u),.410*.90*np.cos(u)],-1),.018,8),'#cbbd9c','lino')
    g=np.random.default_rng(15)
    for k,c in enumerate(('#b5302a','#2f5fa8','#d9a02c','#3f8a55')):
        L=[]
        for _ in range(4):yy=g.uniform(.98,1.75);a=g.uniform(-.55,.55)*(.7 if yy>1.4 else 1.4);rr=np.interp(yy,y[::-1],R[::-1])+.002;L.append(palla((rr*np.sin(a),yy,rr*np.cos(a)*.90),g.uniform(.020,.036),10,(1,1.2,.35)))
        F.add('colore%d'%k,unisci(*L),c,'lino')
    # berretto tondo, come nell'affresco
    fo=lambda q:.012*np.sin(4*q)+.010*np.sin(7*q+1);b=tornio([(-.02,.300),(0,.322),(.05,.340),(.10,.330),(.12,.312),(.135,.322),(.22,.325),(.31,.290),(.375,.205),(.40,.10),(.405,.001)],84,1,1.05,fo);bv=b[0].copy();bv[:,2]-=.20*np.clip(bv[:,1],0,1);F.add('berretto',(bv+V(0,2.60,.0),b[1]),be,'velluto','testa')
    gambe(F,calze,calze,'#3a2016')
    for s in(-1,1):braccio(F,s,(s*.33,1.93,0),(s*.51,1.50,.08),(s*.33,1.36,.42),r=(.140,.130,.090),col=ve,mat='velluto',polso=('#f3ede0','lino'),seme=s+151,manica=1.3,presa=.75 if s>0 else .25,ms=1.0,carne=ca)
    # pennello nella mano destra di chi guarda
    a,b_=V(.31,1.22,.50),V(.37,1.78,.60);F.add('pennello',tubo(np.stack([a+(b_-a)*t for t in np.linspace(0,1,12)]),.013,8),'#a8743c','cuoio','braccio_d');F.add('setole',unisci(palla(tuple(b_+V(.004,.03,.006)),.026,10,(1,1.7,1)),palla(tuple(b_+V(.008,.075,.012)),.014,8,(1,2.0,1))),'#b5302a','pelo','braccio_d')
    return F
if __name__=='__main__':
    import pickle,time;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,cossa=cossa).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
