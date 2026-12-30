"""Omero (film 415). Volto dal busto romano del British Museum, copia di un originale greco: e' un volto inventato gia' nell'antichita', perche' di Omero non si sa niente. Le pupille nel marmo mancano: qui ci sono."""
import sys;sys.argv=sys.argv[:1]
from anno4 import *
def omero():
    F=Fig();O=V(0,2.46,.03);ca='#d8a47e';cp='#d2c8b6'
    testa_vera(F,tuple(O),'omero4','omero4.jpg',cp,'#6a7a86',carne=ca,taglio='niente',collo=.08,largo=.122,uniforme=.93,luce=.5);sopracciglia(F,O,'#b8ac98',.011)
    calotta_capelli(F,O,cp,fronte=.20,lungo=-.10,mosso=.007);R=[]
    for s in(-1,1):
        for i,(y,z,r) in enumerate([(.12,.03,.066),(.03,.05,.072),(-.06,.03,.074),(-.14,.0,.070),(.08,-.09,.070),(-.02,-.10,.076),(-.12,-.10,.074)]):R.append(palla((s*(.285+.02*(i%2)),y,z),r,16,(.9,1,1.05)))
    v,t=unisci(*R);F.add('riccioli',(v+O,t),cp,'pelo','testa')
    attacca(F,'barba',lambda p:np.maximum(su(cap(np.stack([p[...,0]*.62,p[...,1],p[...,2]],-1),(0,-.225,.145),(0,-.50,.170),.110,.066),cap(np.stack([np.abs(p[...,0]),p[...,1],p[...,2]],-1),(.215,-.04,.06),(.150,-.26,.14),.048,.080),.04)+.016*np.sin(p[...,0]*75)*np.sin(p[...,1]*62+1.2)*np.sin(p[...,2]*50),-ell(p,(0,-.150,.300),(.070,.026,.10))),(-.32,-.66,-.06),(.32,.04,.36),.0078,O,cp,'pelo');baffi(F,O,cp,giu=-.19,largo=.10,sp=.022)
    w=np.linspace(0,2*np.pi,60);F.add('fascia',tubo(np.stack([.312*np.sin(w),.205+0*w,-.05+.322*np.cos(w)],-1)+O,.020,8),'#a8412f','lino','testa')
    corpo(F,'#efe4cc',seme=415,pieghe=20,carne=ca,cinta='#7a5234',mani=(.7,.45),sc='#7a5234',manica=1.25);P=LUNGA;L=[]
    for k in range(8):
        t=np.linspace(0,1,60);yy=2.02-.74*t-.066*k;x=-.29+.68*t+.012*k*np.cos(t*3);r=raggio(P,yy)+.045;L.append(tubo(np.stack([x,yy,np.sqrt(np.maximum(.002,r**2-x**2))*.90+.02],-1),.047,9))
    F.add('drappo',unisci(*L),'#8a5a3c','lino','corpo');F.add('spalla',tubo([(-.29,2.00,.12),(-.33,2.02,-.04),(-.26,1.90,-.26),(-.18,1.5,-.42),(-.10,.8,-.54)],np.array([.11,.14,.15,.19,.14]),14),'#8a5a3c','lino','corpo')
    return F
if __name__=='__main__':salva(omero=omero)
