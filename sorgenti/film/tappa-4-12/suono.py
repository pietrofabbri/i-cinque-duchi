import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
fine=lambda n:I[n]+DUR[n]
NAV=[-10,-3,2,-3]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
corde(I['porta']+.3,fine('porta'),[-10,-3],.10)
corde(I['qufu']+.3,fine('qufu'),[-10,-8,-3,-1,2,-1,-3,-8],.12)
s=I['taglio'];a,b=PA['confucio2']
for q,n in((.06,-3),(.56,2)):put(eff,s+a+(b-a)*q,fruscio(.12,900,3000),.4);put(mus,s+a+(b-a)*q+.1,corda(n,2.4),.12)
put(mus,I['senso']+PA['confucio3'][1]+.2,corda(-10,3.0),.12)
c=I['posto'];put(eff,c+PA['ercole1'][1]+.3,fruscio(.4,120,600),.4);corde(c+.5,c+PA['lettore0'][0],NAV,.12)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.8,[-10,-3,2,6,2,9],.17)
chiudi()
