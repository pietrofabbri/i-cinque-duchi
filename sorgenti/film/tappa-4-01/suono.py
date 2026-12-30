import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# Il motivo del quarto anno: quattro note che partono e tornano al punto di partenza, come la nave che non esce.
fine=lambda n:I[n]+DUR[n]
NAV=[-10,-3,2,-3]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
corde(I['nave']+.4,fine('nave'),NAV+[-10],.12)
c=I['porta'];put(eff,c+.1,fruscio(.6,90,420),.45);corde(c+.8,fine('porta'),[-10,-3],.09)
d=I['disegno'];put(eff,d+.3,fruscio(.5,300,2200),.22);put(mus,d+PA['renata0'][0],corda(1,2.2),.12)
corde(I['uruk']+.3,fine('uruk'),[-10,-8,-3,-1,-3,-8],.12)
p=I['pezzi'];a,b=PA['lettore1']
for i,n in enumerate([-10,-8,-3,2]):put(mus,p+a+(b-a)*(.02+.24*i),corda(n,2.2),.13)
put(mus,I['mattoni']+PA['gilgamesh1'][0],corda(-8,2.6),.12)
c=I['posto'];put(eff,c+PA['lettore2'][0]-.5,fruscio(.4,120,600),.4);corde(c+.5,c+PA['lettore2'][0],NAV,.12)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.8,[-10,-3,2,6,2,9],.17)
chiudi()
