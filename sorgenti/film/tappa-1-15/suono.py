import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# Pennello, carta e una corda bassa quando la goccia apre gli occhi.
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.15):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
corde(I['casa']+.4,fine('casa'),[-8,-4,-1,4,8,11,8],.17)
put(eff,I['posto']+.85,fruscio(.25,200,900),.30);corde(I['posto']+.4,fine('posto'),[-1,4,8,4],.14)
for k in range(7):penna(I['disegno']+.15+k*.30,I['disegno']+.45+k*.30,.13)
corde(I['disegno']+.4,fine('disegno'),[-8,-4,-1,4,8,4,-1],.14)
put(eff,I['lettera']+.2,fruscio(.4,900,4000),.20);corde(I['lettera']+.4,fine('lettera'),[-8,-1,3,-1],.14)
put(eff,I['goccia'],fruscio(.4,900,4000),.22);melma(I['goccia']+PA['borso1'][1]-.2,fine('goccia'),.09);corde(I['goccia']+.3,fine('goccia'),[-9,-6],.15)
corde(I['sapevi']+.4,fine('sapevi'),[-9,-4,0],.14)
corde(I['missione']+.3,fine('missione'),[-8,-1,4,6,4],.14);put(eff,I['missione']+PA['borso3'][1]-.4,fruscio(.4,900,4000),.20)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.4,[-8,-1,4,8],.18)
chiudi()
