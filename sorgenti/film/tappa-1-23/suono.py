import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# L'orto: uccelli lontani e corde morbide; quando il paggio sta male la musica si ferma su due note basse.
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
def uccello(seme=0):
    g=np.random.default_rng(seme);L=[]
    for _ in range(g.integers(2,5)):
        d=g.uniform(.05,.11);s=np.arange(int(d*SR))/SR;f=g.uniform(2600,3900);L+=[np.sin(2*np.pi*(f*s+g.uniform(-3500,3500)*s*s))*np.sin(np.pi*s/d)**2,np.zeros(int(g.uniform(.03,.10)*SR))]
    return np.concatenate(L)
def scatto(f=900.,d=.09):
    s=np.arange(int(d*SR))/SR;g=np.random.default_rng(int(f));return (np.sin(2*np.pi*f*s)*.5+np.sin(2*np.pi*f*2.7*s)*.25+g.normal(0,.3,len(s))*np.exp(-s*220))*np.exp(-s*55)
g=np.random.default_rng(23);t=I['orto']+.4;k=0
while t<fine('male')-.5:put(eff,t,uccello(k),.035);t+=g.uniform(.9,2.2);k+=1
corde(I['orto']+.4,fine('orto'),[-8,-4,-1,3,-1,-6],.14)
put(eff,I['male']+.3,fruscio(.25,1500,6000),.16);corde(I['male']+1.0,fine('male'),[-20,-19],.18)
corde(I['letto']+.3,fine('letto'),[-13,-9,-4,-13,-10],.12)
for x,f in((3.4,900),(7.0,600),(8.4,420),(9.4,760)):put(eff,I['indirizzi']+x,scatto(f,.2),.18)
penna(I['indirizzi']+9.5,I['indirizzi']+10.2,.13);corde(I['indirizzi']+.4,fine('indirizzi'),[-8,-1,-4,3,-1,-6,-4,-8],.12)
corde(I['regola']+.3,fine('regola'),[-8,-3,1],.13)
put(eff,I['missione']+1.3,scatto(380,.25),.16);corde(I['missione']+.3,fine('missione'),[-8,-4,-1,4],.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.4,[-8,-1,4,8],.18)
chiudi()
