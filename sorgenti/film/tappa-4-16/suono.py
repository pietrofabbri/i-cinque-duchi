import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
fine=lambda n:I[n]+DUR[n]
NAV=[-10,-3,2,-3]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
corde(I['porta']+.3,fine('porta'),[-10,-3],.10)
corde(I['pietre']+.3,fine('pietre'),[-15,-10,-9,-3,-9,-10,-15,-10],.12)
for i in range(4):put(eff,I['pietre']+PA['ashoka1'][1]+.5+i*.55,fruscio(.06,1400,4200),.35)
s=I['dato'];a,b=PA['ashoka2']
for q,N in((.0,(-10,)),(.36,(-10,-3)),(.76,(-10,-3,2))):
    for j,n in enumerate(N):put(mus,s+a+(b-a)*q+j*.06,corda(n,2.4),.11)
put(mus,I['manca']+PA['ashoka3'][0],corda(-15,3.4),.14)
c=I['posto'];put(eff,c+PA['ercole1'][1]+.3,fruscio(.4,120,600),.4);corde(c+.5,c+PA['lettore0'][0],NAV,.12)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.8,[-10,-3,2,6,2,9],.17)
chiudi()
