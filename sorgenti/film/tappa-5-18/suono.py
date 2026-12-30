import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.12):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
s=I['legge'];b=PA['lettore0'][1];corde(s+.6,fine('legge'),[4,8,11,16],.11);put(eff,s+b-.8,fruscio(1.2,900,3800),.10)
for i in range(10):put(eff,I['coro']+.1+i*.3,corda([-3,-2,3,4,9,10,1,2,7,8][i],.7),.07)
put(eff,I['cavo'],fruscio(DUR['cavo'],90,260),.12);corde(I['cavo']+.3,fine('cavo'),[1,4,8,11],.10)
q=I['turni'];a,b=PA['cavo1'];put(eff,q+a+(b-a)*.24,fruscio(.4,300,3000),.4);put(mus,q+a+(b-a)*.72,corda(8,1.6),.14)
corde(I['somma']+.3,fine('somma'),[-8,4,8,-1,3],.11)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.9,[-8,-1,4,8,11],.16)
chiudi()
