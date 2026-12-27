import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# Un motivo di cinque note. Cifrato e' lo stesso, spostato di tre gradi; quando il disco gira a meta', si sposta di nuovo nel mezzo.
fine=lambda n:I[n]+DUR[n]
G=[2,4,6,9,6];S=[n+3 for n in G]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
corde(I['novella']+.6,fine('novella'),[-10,-3]+G,.13)
a,b=PA['alberti0'];z=I['disco']+a
for i in range(3):put(eff,z+.25+i*(b-a)*.12,fruscio(.09,900,3200),.16)
corde(z,fine('disco'),G+S,.10)
corde(I['sicuro']+.3,fine('sicuro'),[-8,-1,4],.12)
a,b=PA['isabella0'];z=I['conta']+a
for i in range(5):put(mus,z+(b-a)*(.16+.26*i/4.4),corda(11,1.4),.13)
corde(z+(b-a)*.5,fine('conta'),[-3,2,4,6],.11)
corde(I['letto']+.3,fine('letto'),G,.12)
a,b=PA['alberti1'];z=I['meta']+a
for i in range(4):put(eff,z+(b-a)*(.12+.08*i),fruscio(.09,900,3200),.16)
corde(z,z+(b-a)*.9,S[:2]+[n+4 for n in S[2:]],.11)
corde(I['missione']+.4,fine('missione'),[-10,-3,2,4],.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.6,[2,4,6,9],.18)
chiudi()
