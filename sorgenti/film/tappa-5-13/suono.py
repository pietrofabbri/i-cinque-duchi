import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.12):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
s=I['legge'];b=PA['lettore0'][1];corde(s+.6,fine('legge'),[4,8,11,16],.11);put(eff,s+b-.8,fruscio(1.2,900,3800),.10)
corde(I['servo']+.3,fine('servo'),[-8,-1,4,1],.11)
corde(I['prato']+.3,fine('prato'),[4,6,9,11,13],.10)
n=I['nastro'];a,b=PA['macchina1']
for i in range(6):q=n+a+.2+(b-a-.2)*(i+.7)/6;put(eff,q,fruscio(.07,700,3000),.3);put(mus,q,corda([4,4,4,4,11,16][i],1.0),.13)
corde(I['uno']+.3,fine('uno'),[16,11,9],.11)
corde(I['firma']+.2,fine('firma'),[4,8,11],.11)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.9,[-8,4,9,11,16],.16)
chiudi()
