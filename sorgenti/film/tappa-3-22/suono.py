import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# La valigia (quattro note). Ogni cosa che si apre sale di una nota, ogni cosa che si chiude la ripete tornando giu'.
fine=lambda n:I[n]+DUR[n]
VAL=[-10,-5,-3,2]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
c=I['mantello'];a,b=PA['alfonso0'],PA['lucrezia0'];corde(c+.3,c+a[1]+.2,VAL[:3],.08);put(eff,c+a[1]+.25,fruscio(.35,200,1600),.5);put(mus,c+b[0],corda(9,1.4),.15);put(eff,c+b[1]+.4,fruscio(.8,120,600),.35)
corde(I['certaldo']+.4,fine('certaldo'),[-10,-5,-3,2,4,2,-3,-5],.12)
f=I['scatole'];a,b=PA['boccaccio1'];w=b-a
for u,n in((0,-5),(.26,2),(.52,2),(.78,-5)):put(mus,f+a+w*u,corda(n,2.2),.13)
corde(f+b+.7,fine('scatole'),[-10,-5,-3,2],.10)
f=I['aperta'];a,b=PA['lettore1']
for i in range(2):put(mus,f+.2+i*.45,corda([-5,2][i],1.2),.10)
put(mus,f+a,corda(1,1.0),.16);put(mus,f+b+.4,corda(2,2.2),.15);put(mus,f+b+.8,corda(-5,2.2),.13)
corde(I['missione']+.4,fine('missione'),VAL,.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.6,[2,4,6,9],.18)
chiudi()
