import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.12):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
s=I['legge'];b=PA['lettore0'][1];corde(s+.6,fine('legge'),[4,8,11,16],.11);put(eff,s+b-.8,fruscio(1.2,900,3800),.10)
corde(I['nodo']+.3,fine('nodo'),[1,2,6,3],.11);a,b=PA['collana0']
for i in range(20):put(mus,I['perle']+a+(b-a)*.45+i*.16,corda(1+[0,3,7,10,12][i%5]+(i//5)*2-4,.9),.07)
corde(I['perle']+b+2,fine('perle'),[1,4,8,11],.10);corde(I['forma']+.3,fine('forma'),[1,4,8,13],.10)
q=I['busta'];a,b=PA['leonora1']
for n,s in [(1,.02),(4,.38),(3,.54),(8,.8)]:put(mus,q+a+(b-a)*s,corda(n,1.8),.14)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.9,[-8,1,4,8,13],.16)
chiudi()
