import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# Onde lente sotto la spiaggia. Il nome cambiato cambia anche il motivo, che poi torna com'era.
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
def onde(n):
    z=I[n]
    while z<fine(n)-1.6:put(eff,z,fruscio(1.6,120,700),.13);z+=2.6
for n in('riva','nome','prima','missione'):onde(n)
corde(I['riva']+.6,fine('riva'),[-10,-3,2,4,6,9],.13);corde(I['nome']+.3,fine('nome'),[-8,-1,3,4],.11);corde(I['prima']+.3,fine('prima'),[-3,2,-1],.10)
G=[2,4,6,9]
for q,k,S in(('ercolia','ercoleprimo0',[3,5,7,8]),('insieme','isabella1',G)):
    a,b=PA[k];z=I[q]+a;l=b-a
    for i in range(7):put(eff,z+l*((.28 if q=='ercolia' else .66)+.043*i),fruscio(.05,1200,4200),.16)
    corde(z+l*.3,z+l*1.1,S,.11)
corde(I['insieme']+PA['isabella1'][1]+1.0,fine('insieme'),[-3,2],.12);corde(I['missione']+.4,fine('missione'),[-10,-3,2,4],.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.6,[2,4,6,9],.18)
chiudi()
