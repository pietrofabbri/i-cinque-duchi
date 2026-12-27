import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# Cinque note uguali per i cinque addendi; dopo il cambio, un accordo solo. La risposta suona sempre allo stesso modo.
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
corde(I['ara']+.6,fine('ara'),[-10,-3,2,4,6],.13);corde(I['augusto']+.4,fine('augusto'),[-8,-1,4],.12)
for q,l in(('prima','lettore0'),('dopo','lettore1')):
    z=I[q]+PA[l][0];put(mus,z,corda(2,2.6),.15);put(mus,z+.15,corda(9,2.6),.15)
a,b=PA['isabella0'];z=I['cambio']+a;put(eff,I['cambio']+.1,fruscio(.3,400,2500),.35)
for i in range(5):put(mus,z+(b-a)*.1*i,corda(-3,1.4),.13)
for n in(-3,4,9):put(mus,z+(b-a)*.85,corda(n,2.8),.13)
corde(I['niente']+.2,fine('niente'),[6,1],.13)
corde(I['missione']+.4,fine('missione'),[-10,-3,2,4],.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.6,[2,4,6,9],.18)
chiudi()
