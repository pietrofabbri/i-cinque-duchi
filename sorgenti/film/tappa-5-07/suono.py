import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.12):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
s=I['legge'];b=PA['lettore0'][1];corde(s+.6,fine('legge'),[4,8,11,16],.11);put(eff,s+b-.8,fruscio(1.2,900,3800),.10)
corde(I['freddo']+.3,fine('freddo'),[-8,-1,3,-4],.11);put(eff,I['freddo'],fruscio(DUR['freddo'],200,700),.07)
corde(I['pianeta']+.3,fine('pianeta'),[4,8,11,15,18],.10)
corde(I['colori']+.3,fine('colori'),[-1,3,8,11],.11)
p=I['passi'];a,b=PA['margherita2'];c,d=PA['margherita3']
for i in range(9):put(mus,p+a+(b-a)*i/8,corda([4,6,8,9,11,11,11,11,11][i],1.2),.11)
for i in range(7):put(mus,p+c+(d-c)*i/7,corda([8,2,13,-3,18,-8,22][i],1.0),.12)
corde(I['firma']+.2,fine('firma'),[-1,4,8],.11)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.9,[-8,-1,4,8,11],.16)
chiudi()
