import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
fine=lambda n:I[n]+DUR[n]
NAV=[-10,-3,2,-3]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
corde(I['porta']+.3,fine('porta'),[-10,-3],.10)
corde(I['messico']+.3,fine('messico'),[-10,-7,-5,-3,-5,-7,-10,2],.14)
s=I['ponte'];a,b=PA['malintzin2']
for q,n in((.08,-10),(.40,-3),(.74,-10),(.80,-3),(.86,2)):put(mus,s+a+(b-a)*q,corda(n,2.2),.11)
put(eff,s+a+(b-a)*.72,fruscio(.4,900,3800),.3)
put(mus,I['chiesto']+PA['malintzin3'][0],corda(-15,3.8),.15)
c=I['posto'];put(eff,c+PA['ercole1'][1]+.3,fruscio(.4,120,600),.4);corde(c+.5,c+PA['lettore0'][0],NAV,.12)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.8,[-10,-3,2,6,2,9],.17)
chiudi()
