import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# Lo stesso motivo in due toni diversi per i due Ercole; il motivo di Cesare resta uguale dentro e fuori.
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
corde(I['casa']+.6,fine('casa'),[-10,-3,2,-5,4],.13)
b=I['chiama']+PA['ercoleprimo0'][0]
for i in range(9):put(eff,b+.15+i*.13,fruscio(.05,700,3000),.22)
corde(b+1.2,fine('chiama'),[2,6,9],.12)
a,e=PA['isabella0'];z=I['nomi']+a
corde(z+.2,z+1.6,[2,4,6],.13);corde(z+(e-a)*.66,z+(e-a)*.66+1.4,[-5,-3,-1],.13)
c=I['nomi']+PA['cesare2'][0];corde(c,c+1.4,[-3,4,9],.15);corde(c+3.6,c+5,[-3,4,9],.13)
corde(I['missione']+.4,fine('missione'),[-10,-3,2,4],.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.6,[2,4,6,9],.18)
chiudi()
