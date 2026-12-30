import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
fine=lambda n:I[n]+DUR[n]
NAV=[-10,-3,2,-3]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
corde(I['porta']+.3,fine('porta'),[-10,-3],.10)
corde(I['sikri']+.3,fine('sikri'),[-10,-9,-6,-5,-3,-2,1,2],.12)
s=I['scatola'];a,b=PA['akbar2']
for d in(.0,.22):put(eff,s+a+d,fruscio(.08,80,420),.5)
corde(s+b,fine('scatola'),[-10,-6,-3],.11)
put(mus,I['dubbio']+PA['akbar3'][0],corda(-9,2.6),.12)
c=I['posto'];put(eff,c+PA['ercole1'][1]+.3,fruscio(.4,120,600),.4);corde(c+.5,c+PA['lettore0'][0],NAV,.12)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.8,[-10,-3,2,6,2,9],.17)
chiudi()
