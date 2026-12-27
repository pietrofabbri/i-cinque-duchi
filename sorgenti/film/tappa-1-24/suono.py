import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# Un tamburo lontano, coperto. Quando Mosti parla di chi non e' tornato resta quasi solo il silenzio.
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
def tamb(d=.30,f=96.):
    s=np.arange(int(d*SR))/SR;g=np.random.default_rng(3);return np.sin(2*np.pi*(f*s-30*s*s))*np.exp(-s*16)+np.convolve(g.normal(0,1,len(s)),np.ones(12)/12,'same')*np.exp(-s*26)*.7
def marcia(t0,t1,v=.10,p=.60):
    t=t0;k=0
    while t<t1-.3:
        put(eff,t,tamb(),v*(1 if k%4==0 else .55))
        if k%4==3:put(eff,t+p*.5,tamb(.2,120),v*.45)
        t+=p;k+=1
marcia(I['appello']+.4,fine('appello'),.11);corde(I['appello']+.4,fine('appello'),[-13,-8,-6,-1],.13)
corde(I['nomi']+.3,fine('nomi'),[-8,-9,-13],.12)
corde(I['davvero']+.5,fine('davvero'),[-20,-15],.13)
corde(I['verita']+.3,fine('verita'),[-13,-10,-8,-5],.12);a,b=PA['borso0'];put(eff,I['verita']+a+(b-a)*.42,fruscio(.5,900,4200),.20)
penna(I['permessi']+1.2,I['permessi']+2.6,.10);put(eff,I['permessi']+5.2,tamb(.25,150),.24);put(eff,I['permessi']+8.4,fruscio(1.0,900,4000),.16)
corde(I['permessi']+.4,fine('permessi'),[-8,-4,-1,-6,-3,1,-4,-8],.12)
marcia(I['missione']+.3,fine('missione'),.06);corde(I['missione']+.3,fine('missione'),[-13,-8,-4,-1],.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.4,[-8,-1,4,8],.18)
chiudi()
