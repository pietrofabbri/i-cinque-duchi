import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
fine=lambda n:I[n]+DUR[n]
NAV=[-10,-3,2,-3]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
corde(I['porta']+.3,fine('porta'),[-10,-3],.10)
corde(I['baghdad']+.3,fine('baghdad'),[-10,-9,-6,-5,-3,-2,-5,-9],.12)
s=I['regola'];a,b=PA['khwarizmi2']
# una nota per riga eseguita
for i,n in enumerate((-10,-6,-3,2,6)):put(mus,s+a+(b-a)*.25+i*((b-a)*.75+1.6)/5,corda(n,2.0),.12)
put(mus,I['errore']+PA['khwarizmi3'][0],corda(-9,2.6),.12)
c=I['posto'];put(eff,c+PA['ercole1'][1]+.3,fruscio(.4,120,600),.4);corde(c+.5,c+PA['lettore0'][0],NAV,.12)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.8,[-10,-3,2,6,2,9],.17)
chiudi()
