import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# Coro vuoto. Ogni volta che i quadratini raddoppiano, un tocco e una nota piu' alta. Gli occhi della Macchia: due note basse.
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.15):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.8),v)
corde(I['coro']+.4,fine('coro'),[-10,-3,2,5,2,-3],.17)
corde(I['quadrati']+.2,fine('quadrati'),[-10,-9,-3,-5],.14)
corde(I['chiede']+.2,fine('chiede'),[-12,-5,0,-1,-5],.14)
for i,n in enumerate((-10,-3,2,5,9)):put(eff,I['piu']+.2+i*1.5,tonfo(.07),.14);put(mus,I['piu']+.2+i*1.5,corda(n,2.4),.18)
corde(I['piu']+8.0,fine('piu'),[5,2,-3,2],.13)
s=I['occhi'];melma(s+.8,fine('occhi'),.07);put(mus,s+.95,corda(-15,3.0),.22);put(mus,s+1.5,corda(-14,3.0),.20)
corde(I['saluto']+.2,fine('saluto'),[-10,-5,-3,2,0],.14)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.4,[-10,-3,2,6],.20)
chiudi()
