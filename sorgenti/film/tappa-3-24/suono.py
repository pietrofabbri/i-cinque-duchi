import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# La valigia (quattro note). Una nota per ogni istruzione, poi la penna che corre; il cornetto e' una nota fuori posto, ripetuta da chi copia.
fine=lambda n:I[n]+DUR[n]
VAL=[-10,-5,-3,2]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
c=I['mappa'];a,b=PA['alfonso0'],PA['lucrezia0'];corde(c+.3,c+a[1]+.2,VAL[:3],.08);put(mus,c+b[0],corda(9,1.4),.15);put(eff,c+b[1]+.4,fruscio(.8,120,600),.35)
corde(I['casa']+.4,fine('casa'),[-10,-5,-3,2,-7,-3,-5,-10],.12)
f=I['istruzioni'];a,b=PA['lettore1'];w=b-a
for u,n in((.38,-3),(.58,2),(.84,6)):put(mus,f+a+w*u,corda(n,2.0),.13)
put(eff,f+b+.2,fruscio(2.6,1200,5000),.16);corde(f+b+.4,f+b+2.8,[-10,-5,-3,2,4,6],.10);corde(f+b+5.0,f+b+7.2,[-3,2,6],.11)
f=I['corno'];a,b=PA['durer1'];put(mus,f+a+1.3,corda(1,1.6),.17)
for i in range(2):put(mus,f+b+.7+i*.5,corda(1,1.2),.13)
corde(I['missione']+.4,fine('missione'),VAL,.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.6,[2,4,6,9],.18)
chiudi()
