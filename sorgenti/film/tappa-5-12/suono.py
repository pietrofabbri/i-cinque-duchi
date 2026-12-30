import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.12):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
s=I['legge'];b=PA['lettore0'][1];corde(s+.6,fine('legge'),[4,8,11,16],.11);put(eff,s+b-.8,fruscio(1.2,900,3800),.10)
corde(I['guardia']+.3,fine('guardia'),[-8,-4,-1,3],.11)
corde(I['galleria']+.3,fine('galleria'),[-3,0,4,7,11,12],.11)
c=I['caselle'];a,b=PA['paggio1'];d,e=PA['paggio2']
for i in range(8):put(mus,c+a+(b-a)*i/8,corda([4,8,8,8,8,8,11,16][i],.9),.13)
put(mus,c+d,corda(4,1.2),.14);put(mus,c+d+(e-d)*.45,corda(-2,2.0),.16)
corde(I['firma']+.2,fine('firma'),[4,8,11],.11)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.9,[-8,-3,4,7,12],.16)
chiudi()
