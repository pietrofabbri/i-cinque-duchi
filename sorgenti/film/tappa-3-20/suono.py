import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# La valigia (quattro note). Ogni quadro che parte porta via una nota; con le copie le note tornano, ma piu' leggere.
fine=lambda n:I[n]+DUR[n]
VAL=[-10,-5,-3,2]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
corde(I['vuota']+.4,fine('vuota'),[-10,-3],.11);corde(I['festa']+.3,fine('festa'),[-10,-5,2,5,2],.13)
f=I['mappa']
for t,n in((.8,2),(2.0,-3),(3.0,-5)):put(eff,f+t,fruscio(1.1,150,1000),.22);put(mus,f+t+1.1,corda(n,2.0),.13)
c=I['copie']
for i,n in enumerate(VAL):put(mus,c+DUR['copie']*.45+i*.05,corda(n+12,2.2),.08)
corde(I['manca']+.3,fine('manca'),[-3,2,-3],.11);corde(I['missione']+.4,fine('missione'),VAL,.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.6,[2,4,6,9],.18)
chiudi()
