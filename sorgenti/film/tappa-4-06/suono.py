import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
fine=lambda n:I[n]+DUR[n]
NAV=[-10,-3,2,-3]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
corde(I['porta']+.3,fine('porta'),[-10,-3],.10)
corde(I['steppa']+.3,fine('steppa'),[-10,-8,-5,-3,-1,-3,-5,-8],.12)
s=I['albero'];a,b=PA['gengis1']
# la stessa nota di base, e ogni figlio ne aggiunge una sua
for i,n in enumerate((-3,-1,2)):put(mus,s+a+(b-a)*(.62+.14*i),corda(-10,2.0),.10);put(mus,s+a+(b-a)*(.62+.14*i)+.10,corda(n,2.0),.12)
put(mus,I['citta']+PA['gengis2'][0],corda(-15,3.4),.14);put(mus,I['citta']+PA['gengis2'][1]+.6,corda(-14,3.4),.10)
c=I['posto'];put(eff,c+PA['ercole1'][1]+.3,fruscio(.4,120,600),.4);corde(c+.5,c+PA['lettore1'][0],NAV,.12)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.8,[-10,-3,2,6,2,9],.17)
chiudi()
