import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
fine=lambda n:I[n]+DUR[n]
NAV=[-10,-3,2,-3]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
corde(I['porta']+.3,fine('porta'),[-10,-3],.10)
corde(I['giardino']+.3,fine('giardino'),[-10,-6,-3,-1,2,-1,-3,-6],.12)
s=I['caselle'];a,b=PA['linneo2']
# tre caselle, tre note, poi insieme
for i,n in enumerate((-10,-6,-3)):put(mus,s+a+(b-a)*(.10+.25*i),corda(n,2.4),.12);put(mus,s+b+.3,corda(n,2.8),.09)
put(mus,I['giudizio']+PA['renata0'][0],corda(-15,3.4),.14);put(mus,I['giudizio']+PA['renata0'][1]+.5,corda(-14,3.4),.10)
c=I['posto'];put(eff,c+PA['ercole1'][1]+.3,fruscio(.4,120,600),.4);corde(c+.5,c+PA['lettore0'][0],NAV,.12)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.8,[-10,-3,2,6,2,9],.17)
chiudi()
