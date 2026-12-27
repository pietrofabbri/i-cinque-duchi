import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# Quattro pezzi, quattro note. Arrivano mescolate (3,1,4,2), poi in ordine. Zoccoli all'inizio e lungo le strade.
fine=lambda n:I[n]+DUR[n]
N=[2,4,6,9]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
def zoccoli(t0,t1,v=.10):
    z=t0
    while z<t1:
        for d in(0,.13,.26):put(eff,z+d,fruscio(.045,500,1800),v)
        z+=.52
corde(I['cortile']+.6,fine('cortile'),[-10,-3,2,4,6],.13);zoccoli(I['cortile']+.4,I['cortile']+2.4,.12)
corde(I['chiede']+.3,fine('chiede'),[-8,-1,3,4],.11);corde(I['elenco']+.3,fine('elenco'),[-3,2,6],.12)
a,b=PA['corriere1']
for i,n in enumerate(N):put(mus,I['pezzi']+a+(b-a)*(.42+.10*i),corda(n,2.0),.13)
zoccoli(I['strade']+.3,fine('strade')-.3,.09)
for i,n in enumerate(N):put(mus,I['strade']+.2+.35*i,corda(n,2.4),.10)
for k,i in enumerate([2,0,3,1]):put(mus,I['fila']+.15+.25*k,corda(N[i],2.0),.12)
a,b=PA['isabella0'];corde(I['fila']+b,I['fila']+b+1.4,N,.13);corde(I['missione']+.4,fine('missione'),[-10,-3,2,4],.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.6,[2,4,6,9],.18)
chiudi()
