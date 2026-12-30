import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
fine=lambda n:I[n]+DUR[n]
NAV=[-10,-3,2,-3]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
corde(I['porta']+.3,fine('porta'),[-10,-3],.10)
corde(I['segovia']+.3,fine('segovia'),[-10,-9,-7,-3,-7,-9,-10,-15],.14)
s=I['tabelle'];a,b=PA['castiglia2']
for q in(.18,.70):put(eff,s+a+(b-a)*q,fruscio(.35,900,3800),.32)
for i,n in enumerate((-10,-3,-10,-3,2)):put(mus,s+a+(b-a)*(.10+.19*i),corda(n,1.8),.10)
put(mus,I['righe']+PA['castiglia3'][0],corda(-15,3.6),.15)
for i,n in enumerate((-10,-3,2)):put(mus,I['nonno']+.6+i*.28,corda(n,3.0),.12)
c=I['posto'];put(eff,c+PA['ercole1'][1]+.3,fruscio(.4,120,600),.4);corde(c+.5,c+PA['lettore0'][0],NAV,.12)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.8,[-10,-3,2,6,2,9],.17)
chiudi()
