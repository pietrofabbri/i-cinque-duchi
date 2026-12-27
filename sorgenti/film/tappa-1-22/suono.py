import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# Il cantiere di Ercole: scalpelli, colpi di tosse, il ritmo dei turni.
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
def tosse(d=.22,seme=1):
    s=np.arange(int(d*SR))/SR;g=np.random.default_rng(seme);n=g.normal(0,1,len(s));n=np.convolve(n,np.ones(9)/9,'same')-np.convolve(n,np.ones(80)/80,'same');return n*np.minimum(1,s*90)*np.exp(-s*17)*1.3
for i,n in enumerate(('cantieri','nome','pagina','tocca','missione')):cantiere(I[n],fine(n),.05 if i in(0,4) else .025,31+i)
corde(I['cantieri']+.4,fine('cantieri'),[-13,-8,-6,-1,4,-1],.14)
corde(I['nome']+.3,fine('nome'),[-4,-1,3,-1,-4,-8],.12)
corde(I['pagina']+.3,fine('pagina'),[-9,-10,-11],.13);put(eff,I['pagina']+.3,fruscio(.6,900,4000),.16)
for k in range(10):put(eff,I['turni']+1.6+k*1.02+.24,scalpello(900 if k%2 else 1150,.2),.12)
corde(I['turni']+.4,fine('turni'),[-8,-6,-4,-1]*3,.11)
corde(I['tocca']+.3,fine('tocca'),[-8,-4,-9],.12)
c=PA['ercoleprimo2'];penna(I['missione']+.1,I['missione']+.95,.16)
for k in range(3):put(eff,I['missione']+c[1]-.6+k*.36,tosse(seme=k),.16)
corde(I['missione']+.3,fine('missione'),[-13,-8,-6,-1,3],.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.4,[-8,-1,4,8],.18)
chiudi()
