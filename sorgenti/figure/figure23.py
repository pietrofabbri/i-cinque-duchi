"""La figura nuova del film prima della tappa 1-23: Antonio Musa Brasavola, medico (1500-1555).
Dall'incisione del Rijksmuseum: berretto piatto, capelli corti, barba piena a punta, camicia aperta, veste con il collo largo rovesciato e il disegno a foglie sulla spalla. E' di profilo: il viso di fronte e i colori sono presi in prestito dal ritratto di Ercole II.
python3 figure23.py scrive figure.pkl e volti.png con borso, paggio, brasavola nella cartella corrente. Poi esporta.py."""
import sys;sys.argv=sys.argv[:1]
import figure as f
from figure import *
from figure4 import scarpe
from figure11 import attacca
from figure18 import barba
u=np.linspace(0,2*np.pi,100)
def brasavola():
    F=Fig();O=V(0,2.47,.03);ca='#dfae8a';cp='#4a3626';ve='#2f4a42';co='#b08a4a'
    testa_vera(F,tuple(O),'ercole2','ercole2-dellabate.jpg',cp,'#4a3a26',carne=ca,taglio='corto',collo=.07,largo=.122,uniforme=.8,luce=.7);barba(F,O,'#5a4230',giu=.385,largo=.190)
    def ber(p):
        y=p[...,1]-.12*p[...,0];q=np.stack([p[...,0],y,p[...,2]],-1);d=su(ell(q,(.02,.285,-.05),(.385,.070,.385)),ell(q,(0,.225,-.04),(.315,.12,.325)),.03);d=np.maximum(d,.150+.10*p[...,2]-y);d=np.maximum(d,-ell(p,(0,.08,-.045),(.285,.24,.285)));return d+.006*np.sin(np.arctan2(p[...,0],p[...,2])*22)*np.clip((y-.24)*12,0,1)
    attacca(F,'berretto',ber,(-.48,.05,-.50),(.50,.46,.42),.0100,O,'#26222a','velluto')
    prof=[(2.05,.17,0),(1.97,.33,0),(1.84,.43,.01),(1.6,.44,.02),(1.36,.42,.05),(1.08,.49,.10),(.60,.58,.14),(.07,.66,.18)]
    v,uv=veste(prof,16,seme=231,nv=130,nu=300,sz=.87);F.add('veste',v,ve,'velluto','corpo',uv);R=lambda y:np.interp(y,[p[0] for p in prof][::-1],[p[1] for p in prof][::-1])
    L=[]
    for s in(-1,1):   # collo largo rovesciato, chiaro
        y=np.linspace(2.03,1.05,50);q=np.linspace(0,1,10);ce=np.interp(y,[1.05,1.6,1.9,2.03],[.05,.06,.09,.13])[:,None];w=np.interp(y,[1.05,1.5,1.85,2.03],[.09,.19,.25,.18])[:,None];X=ce+q[None]*w;Rr=R(y)[:,None]+.035;X=np.minimum(X,Rr*.97);S=np.stack([s*X,np.repeat(y[:,None],10,1),np.sqrt(Rr**2-X**2)*.89+.03],-1);vv,tt=griglia(S,False);n=normali(vv,tt);tt=tt if n[:,2].mean()>0 else tt[:,::-1];L.append(unisci((vv,tt),(vv-V(0,0,.025),tt[:,::-1])))
    F.add('collo_l',unisci(*L),co,'velluto','corpo');w=np.linspace(-2.3,2.3,60);F.add('bavero',tubo(np.stack([.31*np.sin(w+np.pi),1.985+.05*np.cos(w),-.02+.27*np.cos(w+np.pi)],-1),.075,12),co,'velluto','corpo')
    F.add('camicia',tubo(np.stack([.165*np.sin(u),2.08+.012*np.sin(u*9),.02+.16*np.cos(u)],-1),.036,10),'#f3ede0','lino');F.add('petto',mesh(lambda p:ell(p,(0,1.80,.30),(.10,.27,.115)),(-.14,1.5,.14),(.14,2.1,.45),.010),'#f3ede0','lino','corpo')
    F.add('cintura',tubo(np.stack([.440*np.sin(u),1.33-.03*np.cos(u),.05+.44*.87*np.cos(u)],-1),.024,8),'#3a2216','cuoio')
    for s in(-1,1):braccio(F,s,(s*.36,1.90,0),(s*.54,1.50,.10),(s*.33,1.42,.44),r=(.160,.150,.088),col=ve,mat='velluto',polso=('#f3ede0','lino'),seme=s+231,manica=1.25,presa=.5,ms=1.0,carne=ca)
    # un rametto nella destra di chi guarda
    a,b=V(.30,1.34,.48),V(.40,1.90,.56);T=[tubo(np.stack([a+(b-a)*t for t in np.linspace(0,1,10)]),.011,7)]
    for i in range(9):
        c=a+(b-a)*(.35+.075*i);s=1 if i%2 else -1;T.append(palla(tuple(c+V(s*.055,.02,.01)),.045,10,(1.1,.6,.25)))
    F.add('rametto',unisci(*T),'#5f8f4a','lino','braccio_d');scarpe(F,'#2a1d18');return F
if __name__=='__main__':
    import pickle,time;D={}
    for n,g in dict(borso=f.borso,paggio=f.paggio,brasavola=brasavola).items():
        t=time.time();F=abbassa(g());D[n]=dict(p=F.p,piv=F.piv);print(n,sum(len(p['v']) for p in F.p.values()),round(time.time()-t,1),flush=True)
    pickle.dump(D,open('figure.pkl','wb'));from PIL import Image;Image.fromarray((np.concatenate(f.TESSERE,1)[::-1]*255).astype('uint8')).save('volti.png')
