import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
fine=lambda n:I[n]+DUR[n]
NAV=[-10,-3,2,-3]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
corde(I['porta']+.3,fine('porta'),NAV,.11)
corde(I['cairo']+.3,fine('cairo'),[-10,-9,-5,-3,-5,-9,-10,-3],.12)
# la fila: le note escono nell'ordine in cui sono entrate; il mucchio: al contrario
a=I['coda'];b=PA['battuta1'][1]
for i,n in enumerate([-10,-8,-5,-3]):put(mus,a+.3+i*.22,corda(n,1.8),.12);put(mus,a+b*.45+i*b*.16,corda(n,1.8),.12)
a=I['pila'];b=PA['battuta2'][1]
for i,n in enumerate([-10,-8,-5,-3]):put(mus,a+.3+i*.22,corda(n,1.8),.12);put(mus,a+b*.45+i*b*.16,corda([-3,-5,-8,-10][i],1.8),.12)
put(mus,I['perso']+PA['battuta3'][0],corda(-9,2.6),.12)
c=I['posto'];put(eff,c+PA['ercole1'][1]+.3,fruscio(.4,120,600),.4);corde(c+.5,c+PA['lettore1'][0],NAV,.12)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.8,[-10,-3,2,6,2,9],.17)
chiudi()
