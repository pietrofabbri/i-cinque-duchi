import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# La valigia (quattro note). Le casse si aprono scendendo, le risposte risalgono: le stesse note al contrario.
fine=lambda n:I[n]+DUR[n]
VAL=[-10,-5,-3,2]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
c=I['vestito'];a=PA['alfonso0'];corde(c+.3,c+a[1]+.2,VAL[:3],.12)
for i in range(3):put(eff,c+a[1]+.2+i*.24,fruscio(.09,120,700),.55)
put(eff,c+PA['lettore0'][0]-.5,fruscio(.8,120,600),.28);corde(c+PA['lettore0'][1]+.2,fine('vestito'),[-10,-9],.10)
b=I['castello'];corde(b+.4,fine('castello'),[-10,-3,2,5,2,-3,-10,2],.12)
corde(I['quante']+.3,fine('quante'),[-3,2],.12)
d=I['dentro'];q=(DUR['dentro']-1.6)/3
for i,n in enumerate([9,4,2,-3]):put(mus,d+.4+i*q,corda(n,2.0),.18);put(eff,d+.4+i*q,fruscio(.3,150,900),.3)
corde(I['smetti']+.3,fine('smetti'),[-3,-9],.12)
f=I['fuori'];q=(DUR['fuori']-1.9)/4
for i,n in enumerate([-3,2,4,9]):put(mus,f+.5+(i+.5)*q,corda(n,2.2),.19)
corde(I['missione']+.4,fine('missione'),VAL,.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.6,[2,4,6,9],.18)
chiudi()
