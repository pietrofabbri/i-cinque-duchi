"""Hatshepsut (film 404). Volto da una statua del suo tempo (Metropolitan Museum, New York), che la mostra col copricapo dei faraoni. Barba posticcia, collare e gonnellino da altre statue sue. Incarnato immaginato."""
import sys;sys.argv=sys.argv[:1]
from anno4 import *
def hatshepsut():
    F=Fig();O=V(0,2.42,.03);ca='#b87f52';oro='#d3a043';bl='#2f5f9a'
    testa_vera(F,tuple(O),'hatshepsut4','hatshepsut4.jpg','#1f1a1c','#2a1a12',carne=ca,taglio='niente',collo=.055,largo=.108,uniforme=.96,luce=.45,occhi_=1.12)
    # nemes: stoffa a righe oro e blu, aperta ai lati, con due lembi sul petto
    def nm(p):
        x,y,z=np.abs(p[...,0]),p[...,1],p[...,2];d=ell(p,(0,.075,-.055),(.312,.310,.330));d=su(d,ell(np.stack([x,y,z],-1),(.27,-.12,-.13),(.165,.30,.10)),.05);d=np.maximum(d,-ell(p,(0,-.02,.13),(.232,.232,.34)));d=np.maximum(d,-ell(p,(0,.04,-.045),(.235,.24,.24)));return np.maximum(d,-.40-y)
    v,t=mesh(nm,(-.52,-.46,-.44),(.52,.44,.34),.0095)
    a=np.arctan2(v[:,0],v[:,2]+.05);k=np.floor((v[:,1]*.92+.10*np.abs(v[:,0]))/.036).astype(int)%2;kk=k[t[:,0]]
    F.add('nemes_o',(v+O,t[kk==0]),oro,'lino','testa');F.add('nemes_b',(v+O,t[kk==1]),bl,'lino','testa')
    for s in(-1,1):
        L=[[],[]]
        for i in range(11):
            y=-.34-.036*i;L[i%2].append(palla((s*(.205-.004*i),y,.165+.012*min(i,5)),.034,10,(2.3,.62,.9)))
        for i,c in enumerate((oro,bl)):v,t=unisci(*L[i]);F.add('lembo%d%s'%(i,'s' if s<0 else 'd'),(v+O,t),c,'lino','corpo')
    F.add('banda',tubo(np.stack([.262*np.sin(u),.192+.0*u,-.02+.300*np.cos(u)],-1)[np.r_[72:100,0:29]]+O,.018,8),oro,'oro','testa')
    v,t=unisci(tubo([(0,.20,.285),(0,.28,.335),(0,.34,.325)],np.array([.022,.034,.018]),10),palla((0,.345,.340),.024,10));F.add('ureo',(v+O,t),oro,'oro','testa')
    v,t=tubo([(0,-.255,.235),(0,-.34,.285),(0,-.47,.335),(0,-.52,.375)],np.array([.042,.046,.056,.040]),14);F.add('barba',(v+O,t),'#2a2430','lino','testa')
    v,t=unisci(*[tubo(np.array([(s*.205,-.06,.10),(s*.150,-.20,.17),(s*.03,-.262,.235)]),.007,6) for s in(-1,1)]);F.add('laccio',(v+O,t),'#2a2430','cuoio','testa')
    P=[(2.03,.15,0),(1.96,.29,0),(1.84,.375,.005),(1.62,.355,.01),(1.40,.300,.02),(1.26,.33,.04),(1.0,.40,.07),(.62,.46,.10),(.12,.50,.12)]
    corpo(F,'#f6efdf',P=P,seme=404,pieghe=30,prof_p=.04,carne=ca,man=ca,mm='pelle',polso=(oro,'oro'),mani=(.6,.3),sc='#d3a043',cinta='#d3a043',manica=1.0)
    L=[[],[],[]]
    for r in range(5):
        y=1.985-.050*r;R=raggio(P,y)+.030+.010*r
        for i in range(30):a=2*np.pi*i/30;L[r%3].append(palla((R*np.sin(a),y+.028*np.cos(a)*-1,R*.88*np.cos(a)+.012),.030,8,(1,1.05,.7)))
    for i,c in enumerate((oro,bl,'#b5442f')):F.add('collare%d'%i,unisci(*L[i]),c,'gemma' if i else 'oro','corpo')
    # scettro ricurvo nella destra
    F.add('scettro',unisci(tubo([(-.28,1.15,.50),(-.30,1.75,.50),(-.27,1.93,.50),(-.20,1.95,.50),(-.17,1.87,.50)],.022,10)),oro,'oro','braccio_s')
    return F
if __name__=='__main__':salva(hatshepsut=hatshepsut)
