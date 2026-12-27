import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# Una nota per ogni porta aperta: salgono, e solo la settima si risolve.
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
corde(I['corte']+.6,fine('corte'),[-10,-3,2,4,6],.13);corde(I['dubbio']+.4,fine('dubbio'),[-8,-1,4,2],.12)
e=PA['ercoleprimo0'][0];z=I['porte'];c=(e-.65)/7
for k,n in enumerate([-10,-8,-6,-5,-3,-1,2]):
    q=z+.5+k*c;put(eff,q,fruscio(.22,350,2400),.34);put(mus,q+.2,corda(n,2.0),.15)
put(mus,z+e,corda(6,2.8),.14);put(mus,z+e+.15,corda(9,2.8),.14)
corde(z+e+2.4,fine('porte'),[-3,2],.12)
corde(I['sera']+.4,fine('sera'),[-10,-3,-5,2,4],.12)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.6,[2,4,6,9],.18)
chiudi()
