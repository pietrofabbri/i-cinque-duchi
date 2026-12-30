import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
fine=lambda n:I[n]+DUR[n]
NAV=[-10,-3,2,-3]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
corde(I['porta']+.3,fine('porta'),[-10,-3],.10)
corde(I['pozzi']+.3,fine('pozzi'),[-10,-9,-6,-5,-3,-5,-6,-9],.12)
s=I['fila'];a,b=PA['mansa2']
# cinque note in fila; quando cade la seconda, le altre non suonano piu'
for i,n in enumerate((-10,-6,-3,2,6)):put(mus,s+.2+i*.16,corda(n,2.0),.11)
put(eff,s+a+(b-a)*.2,fruscio(.7,200,900),.35);put(mus,s+b+.3,corda(-10,2.6),.12)
put(mus,I['oro']+PA['mansa3'][0],corda(-3,2.6),.12)
c=I['posto'];put(eff,c+PA['ercole1'][1]+.3,fruscio(.4,120,600),.4);corde(c+.5,c+PA['lettore0'][0],NAV,.12)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.8,[-10,-3,2,6,2,9],.17)
chiudi()
