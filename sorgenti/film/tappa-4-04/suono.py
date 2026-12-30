import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
fine=lambda n:I[n]+DUR[n]
NAV=[-10,-3,2,-3]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
corde(I['porta']+.3,fine('porta'),[-10,-3],.10)
corde(I['tebe']+.3,fine('tebe'),[-10,-9,-6,-5,-3,-5,-6,-9],.12)
s=I['scheda'];a,b=PA['hatshepsut2']
for i in range(3):put(mus,s+a+(b-a)*(.55+.17*i),corda([-6,-5,-3][i],2.0),.13);put(eff,s+a+(b-a)*(.55+.17*i),fruscio(.2,400,2400),.2)
m=I['muro']
for i in range(5):put(eff,m+PA['hatshepsut3'][0]+.1+.42*i,fruscio(.09,900,5000),.42)
put(mus,m+PA['hatshepsut3'][1],corda(-9,3),.12)
c=I['posto'];put(eff,c+PA['ercole0'][1]+.3,fruscio(.4,120,600),.4);corde(c+.5,c+PA['lettore1'][0],NAV,.12)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.8,[-10,-3,2,6,2,9],.17)
chiudi()
