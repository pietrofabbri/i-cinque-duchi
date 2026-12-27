import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# Una nota alta, una bassa e una in mezzo che nessuno dei tre falchi canta.
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
p=I['palazzo'];corde(p+.6,fine('palazzo'),[-10,-3,-2,1,2,1,-2,-3],.12);passi(p+.6,p+PA['federico0'][0]-.4,.42,.12)
for i in range(3):put(eff,p+.2+i*3.2,fruscio(2.6,400,2200),.10)
m=I['misura'];a,b=PA['lettore0'];l=b-a
for q,n in((0,9),(.34,-3),(.67,2)):put(mus,m+a+q*l,corda(n,2.4),.16)
d=I['media'];penna(d+.4,d+1.2,.14);penna(d+1.8,d+2.6,.14);put(mus,d+1.9,corda(2,2.4),.14);put(eff,d+PA['ercoleprimo0'][0]+.3,fruscio(.3,150,900),.35);put(eff,d+PA['isabella0'][0]+.4,fruscio(.4,150,900),.35)
put(eff,I['vola']+.2,fruscio(.5,300,2600),.3);corde(I['vola']+.4,fine('vola'),[-10,-3,2],.12)
corde(I['missione']+.4,fine('missione'),[-10,-3,2,4],.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.6,[2,4,6,9],.18)
chiudi()
