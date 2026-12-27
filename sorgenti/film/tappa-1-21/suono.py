import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# Il cantiere: colpi di scalpello lontani, corde ferme come un passo.
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
def scalpello(f=2300.,d=.16):
    s=np.arange(int(d*SR))/SR;g=np.random.default_rng(int(f));return (np.sin(2*np.pi*f*s)*.4+np.sin(2*np.pi*f*1.52*s)*.25)*np.exp(-s*38)+g.normal(0,.25,len(s))*np.exp(-s*160)
def cantiere(t0,t1,v=.045,seme=0):
    g=np.random.default_rng(seme);t=t0+.3
    while t<t1-.3:
        for _ in range(g.integers(2,5)):put(eff,t,scalpello(g.uniform(1900,2700)),v*g.uniform(.6,1));t+=.34
        t+=g.uniform(.6,1.5)
for i,n in enumerate(('angolo','tasca','posto','missione')):cantiere(I[n],fine(n),.045 if i%2==0 else .03,21+i)
corde(I['angolo']+.4,fine('angolo'),[-13,-8,-6,-1,-4],.14)
a,b=PA['paggio0'];d=b-a
for x,y in((-.2,d*.16),(d*.20,d*.38),(d*.42,d*.60)):penna(I['pianta']+a+x,I['pianta']+a+y,.15)
corde(I['pianta']+.4,fine('pianta'),[-8,-4,-8,-9],.13)
put(eff,I['tasca']+.3,fruscio(1.0,900,4000),.16);a,b=PA['borso1'];put(eff,I['tasca']+a+(b-a)*.62,fruscio(.5,900,4200),.22);corde(I['tasca']+.4,fine('tasca'),[-9,-4,-10,-11],.13)
corde(I['posto']+.3,fine('posto'),[-8,-1,-6,-1],.13)
for i in range(3):put(eff,I['sistema']+2.6+i*1.9+1.4,scalpello(900+i*160,.25),.16)
corde(I['sistema']+.4,fine('sistema'),[-13,-8,-4,-1,-6,-1,-4,-8],.12)
corde(I['missione']+.3,fine('missione'),[-13,-8,-6,-1],.14)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.4,[-8,-1,4,8],.18)
chiudi()
