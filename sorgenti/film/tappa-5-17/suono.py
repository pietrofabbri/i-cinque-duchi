import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.12):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
s=I['legge'];b=PA['lettore0'][1];corde(s+.6,fine('legge'),[4,8,11,16],.11);put(eff,s+b-.8,fruscio(1.2,900,3800),.10)
corde(I['ordine']+.3,fine('ordine'),[-3,1,4,6],.11)
put(eff,I['strada'],fruscio(DUR['strada'],70,420),.22);corde(I['strada']+.3,fine('strada'),[1,6,8,13],.10)
q=I['buste'];a,b=PA['furgone1']
for i in range(3):put(mus,q+a+(b-a)*(.46+.14*i),corda([4,8,11][i],1.6),.14)
corde(I['firma']+.3,fine('firma'),[-8,-1,4,8],.10)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.9,[-8,1,6,8,13],.16)
chiudi()
