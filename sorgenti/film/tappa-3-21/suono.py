import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# La valigia (quattro note). Passi rumorosi di notte. I punti del contorno sono note staccate, la curva le lega.
fine=lambda n:I[n]+DUR[n]
VAL=[-10,-5,-3,2]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
c=I['notte'];a,b=PA['alfonso0'],PA['lucrezia0'];corde(c+.3,c+a[1]+.2,VAL[:3],.07);put(mus,c+b[0],corda(9,1.4),.16)
for i in range(4):put(eff,c+.35+i*.62,fruscio(.09,90,420),.8)
put(eff,c+b[1]+.4,fruscio(.8,120,600),.35)
corde(I['palatina']+.4,fine('palatina'),[-10,-3,-10,-5,0,-5],.13)
f=I['rana'];put(eff,f+.3,fruscio(DUR['rana']*.5,900,4000),.12);put(mus,f+DUR['rana']*.68,corda(-6,.8),.18)
f=I['lettera'];a,b=PA['lettore1'];w=b-a
for i in range(13):put(mus,f+.4+i*(a+w*.30-.4)/13,corda([0,2,4,7][i%4]+(i//4)*2,.5),.07)
corde(f+a+w*.36,f+a+w*.62,[-10,-5,-3,2,5],.11);put(eff,f+a+w*.72,fruscio(w*.3,300,2400),.16)
corde(f+b+1.0,fine('lettera'),VAL,.10);corde(I['missione']+.4,fine('missione'),VAL,.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.6,[2,4,6,9],.18)
chiudi()
