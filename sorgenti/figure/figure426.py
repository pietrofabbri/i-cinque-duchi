"""Malintzin e Hernan Cortes (film 426). Cortes: da un ritratto ad olio, copia di uno del Cinquecento, con barba grigia e armatura. Malintzin: nei codici e' disegnata senza lineamenti precisi, quindi il volto e' inventato, in prestito da una tavola egiziana; capelli raccolti a corna e huipil bianco ricamato vengono dai codici."""
import sys;sys.argv=sys.argv[:1]
from anno4 import *
def malintzin():
    F=Fig();O=V(0,2.43,.03);ca='#b97c54';cp='#1a1412'
    testa_vera(F,tuple(O),'cornelia','cornelia-fayum.jpg',cp,'#22140e',carne=ca,taglio='niente',collo=.055,largo=.110,uniforme=.96,luce=.5,occhi_=1.12);sopracciglia(F,O,cp,.009);calotta_capelli(F,O,cp,fronte=.215,lungo=-.20,lati=.215,spesso=.022)
    for s in(-1,1):F.add('corno_'+('s' if s<0 else 'd'),tubo([tuple(O+V(s*.20,-.16,-.24)),tuple(O+V(s*.30,.10,-.16)),tuple(O+V(s*.25,.34,.0)),tuple(O+V(s*.12,.47,.06))],np.array([.070,.078,.070,.030]),14),cp,'pelo','testa');F.add('nastro_'+('s' if s<0 else 'd'),unisci(*[tubo(np.stack([.082*np.sin(u),0*u,.082*np.cos(u)],-1)*(1-.05*k)+O+V(s*(.305-.012*k*k),.10+.09*k,-.15+.055*k),.017,7) for k in range(3)]),'#c8322e','lino','testa')
    v,uv=veste([(2.05,.17,0),(1.98,.30,0),(1.86,.42,.005),(1.60,.47,.02),(1.30,.50,.04),(.95,.53,.07),(.62,.56,.09)],9,seme=426,sz=.86,nv=130,nu=320,prof_p=.05);corpo(F,'#b8483a',seme=425,pieghe=14,carne=ca,mani=(.4,.4),sc='#8a5a3a',man='#fbf4e4',polso=('#c8322e','lino'),manica=1.18);F.add('huipil',v,'#fbf4e4','lino','corpo',uv)
    for y,c in((.70,'#c8322e'),(.80,'#2f7f7a'),(.88,'#e0a83a'),(1.72,'#c8322e'),(1.80,'#2f7f7a')):r=np.interp(y,[.62,.95,1.30,1.60,1.86],[.56,.53,.50,.47,.42])+.012;F.add('riga_%d'%int(y*100),tubo(np.stack([r*np.sin(u),y+0*u,np.interp(y,[.62,.95,1.3,1.6,1.86],[.09,.07,.04,.02,.005])+r*.86*np.cos(u)],-1),.018,7),c,'lino','corpo')
    F.add('greca',unisci(*[palla((.545*np.sin(a),.755,.082+.545*.86*np.cos(a)),.026,8,(1,1,.6)) for a in np.linspace(0,6.28,40)]),'#7a3f8a','lino','corpo');collana(F,'#3fa08a',y=1.93,n=13,r=.030,z=.31,w=.19,mat='gemma')
    return F
def cortes():
    F=Fig();O=V(0,2.46,.03);ca='#dcae8c';cp='#4f3a2c'
    testa_vera(F,tuple(O),'cortes4','cortes.jpg',cp,'#4a3a28',carne=ca,taglio='niente',collo=.08,largo=.122,uniforme=.94,luce=.5);sopracciglia(F,O,cp,.010);calotta_capelli(F,O,cp,fronte=.205,lungo=-.20,lati=.215,spesso=.022,mosso=.006);baffi(F,O,'#8a7a68',giu=-.18,largo=.12,sp=.022)
    attacca(F,'barba',lambda p:np.maximum(su(cap(np.stack([p[...,0]*.62,p[...,1],p[...,2]],-1),(0,-.225,.145),(0,-.44,.180),.100,.062),cap(np.stack([np.abs(p[...,0]),p[...,1],p[...,2]],-1),(.215,-.03,.06),(.150,-.25,.14),.044,.074),.04)+.007*np.sin(p[...,0]*95)*np.sin(p[...,1]*82+1.2),-ell(p,(0,-.150,.300),(.080,.030,.10))),(-.32,-.60,-.06),(.32,.05,.38),.0080,O,'#9a8a78','pelo')
    P=[(2.05,.17,0),(1.98,.30,0),(1.86,.42,.01),(1.66,.44,.05),(1.44,.39,.05),(1.32,.37,.04)];corpo(F,'#4a4a56',mat='oro',P=P,seme=427,pieghe=0,carne=ca,mani=(.4,.4),man='#4a4a56',mm='oro',polso=('#d3a043','oro'),sc='#3a3a44',manica=1.10,cinta='#7a4e34')
    v,uv=veste([(1.36,.38,.04),(1.10,.47,.06),(.84,.55,.08)],22,seme=5,sz=.87,nv=60,nu=300);F.add('gonnella',v,'#8a2f34','broccato','corpo',uv)
    for s in(-1,1):q='piede_'+('s' if s<0 else 'd');F.add('gamba_'+q[-1],tubo([(s*.2,.95,.02),(s*.2,.52,.01),(s*.2,.10,-.01)],np.array([.150,.135,.090]),18),'#4a4a56','oro',q);F.add('ginocchio_'+q[-1],palla((s*.2,.55,.08),.105,16),'#d3a043','oro',q);F.add('spallaccio_'+q[-1],palla((s*.40,1.90,.0),.185,20,(1,.75,1)),'#565664','oro','corpo')
    F.add('gorgiera',tubo(np.stack([.18*np.sin(u),2.08+0*u,.03+.175*np.cos(u)],-1),.042,9),'#f6f0e2','lino','corpo');F.add('filo',tubo(np.array([(0,2.0,.32),(0,1.66,.452),(0,1.36,.385)]),.014,7),'#d3a043','oro','corpo')
    return F
if __name__=='__main__':salva(malintzin=malintzin,cortes=cortes)
