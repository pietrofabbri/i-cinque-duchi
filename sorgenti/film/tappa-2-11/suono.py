import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# Due melodie che partono e finiscono sulla stessa nota; nella corsa le note si avvicinano sempre di piu'.
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
p=I['porta'];corde(p+.6,fine('porta'),[-10,-3,2,5,2,-3],.12);passi(p+.6,p+PA['zenone0'][0]-.3,.42,.12)
for i in range(3):put(eff,p+.2+i*3.2,fruscio(2.6,250,1400),.12)
b=I['bivio'];put(eff,b+PA['isabella0'][0]-.4,fruscio(.3,150,900),.35);put(mus,b+PA['lettore0'][0],corda(-8,2),.18);corde(b+PA['isabella1'][0],fine('bivio'),[-3,-5,-7,-3],.13)
i=I['insieme'];corde(i+PA['ercoleprimo0'][0]+.3,fine('insieme'),[-3,2,4,-3],.13)
corde(I['sfida']+.4,fine('sfida'),[-10,-3,1],.11)
c=I['corsa'];v=DUR['corsa']*.72
for k in range(3):
    passi(c+k*v/3+.15*v/3,c+k*v/3+.85*v/3,.2,.10);put(mus,c+(k+.9)*v/3,corda([-3,2,5][k],2.2),.15)
passi(c+v+.3,fine('corsa')-.3,.2,.10);put(mus,fine('corsa')-.4,corda(9,2.4),.16)
corde(I['missione']+.4,fine('missione'),[-10,-3,2,4],.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.6,[2,4,6,9],.18)
chiudi()
