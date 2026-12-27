import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# Ogni riga dell'elenco ha la sua nota; quando il Lettore cerca le oche si risente la seconda.
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
corde(I['palatina']+.6,fine('palatina'),[-10,-5,-3,2,4],.13);corde(I['ordine']+.4,fine('ordine'),[-8,-1,4],.12)
a,b=PA['isabella0'];z=I['elenco']+a;l=b-a
for i,n in enumerate([2,4,-3]):put(mus,z+l*i*.34,corda(n,2.4),.15)
a,b=PA['lettore0'];z=I['elenco']+a;l=b-a;put(mus,z,corda(2,1.4),.12);put(mus,z+l*.21,corda(4,2.6),.17);put(mus,z+l*.7,corda(11,2.6),.14)
q=I['notte']
for i in range(int((DUR['notte']-1.6)/.42)):put(eff,q+.7+i*.42,fruscio(.22,1500,5200),.10)
corde(q+.4,fine('notte'),[-10,-3,-1,2],.10)
corde(I['missione']+.4,fine('missione'),[-10,-3,2,4],.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.6,[2,4,6,9],.18)
chiudi()
