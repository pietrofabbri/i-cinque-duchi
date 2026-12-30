import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.12):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
s=I['legge'];b=PA['lettore0'][1];corde(s+.6,fine('legge'),[4,8,11,16],.11);put(eff,s+b-.8,fruscio(1.2,900,3800),.10)
for i in range(9):put(eff,I['campane']+.2+i*.62,corda([-4,1,4][i%3],1.6),.16)
q=I['giro']
for i in range(14):put(mus,q+.2+i*DUR['giro']/15,corda([1,4,8][i%3],.8),.06+.006*i)
corde(I['isole']+.3,fine('isole'),[1,4,8,11],.10);corde(I['albero']+.3,fine('albero'),[8,4,1],.11);corde(I['corda']+.3,fine('corda'),[-8,1,4,8],.11)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.9,[-8,1,4,8,13],.16)
chiudi()
