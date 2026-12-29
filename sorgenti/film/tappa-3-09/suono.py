import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# La valigia (quattro note). Quattro note mescolate si separano e tornano in ordine.
fine=lambda n:I[n]+DUR[n]
VAL=[-10,-5,-3,2]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
c=I['piano'];a,b=PA['alfonso0'],PA['lucrezia0'];corde(c+.3,c+a[1]+.2,VAL[:3],.08);put(mus,c+b[0],corda(9,1.4),.16)
for i in range(3):put(eff,c+b[1]+.2+i*.24,fruscio(.09,120,700),.55)
put(eff,c+PA['lettore0'][0]-.5,fruscio(.8,120,600),.28)
corde(I['cortile']+.4,fine('cortile'),[-10,-3,0,5,-3,-10],.13)
f=I['fusione'];T=[x*(DUR['fusione']-1.6)/7 for x in(.9,2.2,3.9,6.0)];S={6:2,2:-10,8:4,4:-3}
for t,G in zip(T,([[6,2],[8,4]],[[6],[2],[8],[4]],[[2,6],[4,8]],[[2,4,6,8]])):
    put(eff,f+t,fruscio(.5,150,900),.25);i=0
    for g in G:
        for n in g:put(mus,f+t+.35+i*.14,corda(S[n],1.5),.13);i+=1
        i+=.6
corde(I['insieme']+.3,fine('insieme'),[-3,-9,-10],.12)
corde(I['missione']+.4,fine('missione'),VAL,.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.6,[2,4,6,9],.18)
chiudi()
