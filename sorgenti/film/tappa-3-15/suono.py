import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# La valigia (quattro note). Puntini: note staccate e fitte. Istruzioni: le stesse note, tenute.
fine=lambda n:I[n]+DUR[n]
VAL=[-10,-5,-3,2]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
c=I['malato'];a,b=PA['alfonso0'],PA['lucrezia0'];corde(c+.3,c+a[1]+.2,VAL[:3],.08);put(mus,c+b[0],corda(9,1.4),.16);put(eff,c+b[1]+.4,fruscio(.8,120,600),.35)
corde(I['camerino']+.4,fine('camerino'),[-10,-3,2,5,0,-3],.13)
f=I['punti'];a,b=PA['lettore1'];w=b-a
for i in range(16):put(mus,f+.4+i*.10,corda(VAL[i//4]+12,.35),.05)
for i,n in enumerate(VAL):put(mus,f+a+w*.50+i*w*.1,corda(n,2.4),.10)
put(eff,f+b+.9,fruscio(1.8,200,1400),.22);corde(f+b+1.2,fine('punti')-.6,[-10,-5,2,5],.10)
corde(I['fresco']+.3,fine('fresco'),[2,-3],.12);corde(I['missione']+.4,fine('missione'),VAL,.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.6,[2,4,6,9],.18)
chiudi()
