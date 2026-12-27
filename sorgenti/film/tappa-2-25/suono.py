import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# Quattro lati, quattro note che tornano alla prima. Col «po'» di Ercole la melodia non torna a casa.
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
corde(I['cantiere']+.6,fine('cantiere'),[-10,-3,2,4,6,9],.13)
def lati(q,k,d0,d1,N):
    a=PA[k][0];z0=I[q]+a+d0;T=DUR[q]-a-d1
    for i in range(4):
        z=z0+T*i/4;put(eff,z,fruscio(T/4*.8,300,1500),.16);put(eff,z+T/4*.8,fruscio(.12,900,3200),.16);put(mus,z,corda(N[i],2.4),.12)
    put(mus,z0+T,corda(N[4],2.8),.15)
lati('quadrato','rossetti0',.3,.9,[2,4,6,9,2]);lati('storto','ercoleprimo0',.9,1.5,[2,4,6,9,7])
corde(I['quanto']+.3,fine('quanto'),[-8,-1,3],.11)
a,b=PA['rossetti1'];z=I['giro']+a
for i,n in enumerate([2,4,6,9]):put(mus,z+(b-a)*(.34+.15*i),corda(n,2.2),.13)
corde(z+(b-a)+.2,fine('giro'),[2,-3,2],.12)
corde(I['detto']+.3,fine('detto'),[-8,-1,4],.12);corde(I['missione']+.4,fine('missione'),[-10,-3,2,4],.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.6,[2,4,6,9],.18)
chiudi()
