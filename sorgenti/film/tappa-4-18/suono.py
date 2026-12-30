import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
fine=lambda n:I[n]+DUR[n]
NAV=[-10,-3,2,-3]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
corde(I['porta']+.3,fine('porta'),[-10,-3],.10)
corde(I['citta']+.3,fine('citta'),[-15,-10,-9,-7,-3,-7,-9,-10],.14)
for i in range(5):put(eff,I['citta']+i*(DUR['citta']/5),fruscio(1.8,150,600),.09)
s=I['linee'];a,b=PA['solimano2']
for i in range(4):put(mus,s+a+(b-a)*(.08+.07*i),corda([-10,-9,-3,2][i],1.2),.10)
for i in range(6):put(mus,s+a+(b-a)*(.50+.075*i),corda([-10,-3,-9,2,-3,-7][i],1.2),.10)
put(mus,I['fede']+PA['solimano3'][0],corda(-15,3.2),.14)
c=I['posto'];put(eff,c+PA['ercole1'][1]+.3,fruscio(.4,120,600),.4);corde(c+.5,c+PA['lettore0'][0],NAV,.12)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.8,[-10,-3,2,6,2,9],.17)
chiudi()
