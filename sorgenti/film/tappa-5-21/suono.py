import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.12):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
s=I['legge'];b=PA['lettore0'][1];corde(s+.6,fine('legge'),[4,8,11,16],.11);put(eff,s+b-.8,fruscio(1.2,900,3800),.10)
corde(I['camino']+.3,fine('camino'),[1,3,6,2],.11);put(eff,I['camino']+.4,fruscio(.5,90,700),.3)
corde(I['caffe']+.3,fine('caffe'),[1,4,8,11,13],.10);put(eff,I['caffe'],fruscio(DUR['caffe'],200,900),.05)
q=I['mappa'];a,b=PA['dijkstra1'];w=b-a
for i in range(5):put(mus,q+a+w*(i+.7)/6.2,corda([-4,1,4,8,13][i],1.4),.14)
a,b=PA['leonora1'];put(eff,q+a+(b-a)*.32,fruscio(.4,90,900),.4);put(mus,q+a+(b-a)*.55,corda(11,1.8),.14)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.9,[-8,1,4,8,13],.16)
chiudi()
