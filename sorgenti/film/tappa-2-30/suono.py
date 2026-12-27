import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# Il motivo dei viaggi torna intero. Una nota per ogni persona che entra nella carta.
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
corde(I['torna']+.5,fine('torna'),[-10,-3,2,4,6,9],.13)
for i in range(4):put(eff,I['manca']+.1+.22*i,fruscio(.07,200,900),.14)
corde(I['manca']+1.2,fine('manca'),[-8,-1,3],.10);corde(I['riga']+.3,fine('riga'),[-3,2],.11)
a,b=PA['isabella1'];put(eff,I['lettera'],fruscio(.4,900,4000),.12);corde(I['lettera']+a,I['lettera']+b,[-10,-3,2],.10)
p=min(.32,(DUR['persone']-2)/12)
for i,n in enumerate([-10,-8,-3,-1,2,4,6,9,11,14]):put(mus,I['persone']+.5+i*p,corda(n,2.4),.12)
corde(I['bianco']+.4,fine('bianco'),[-10,-3,2,4],.12)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.6,[2,4,6,9],.18)
chiudi()
