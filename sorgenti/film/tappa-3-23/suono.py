import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# La valigia (quattro note). La domanda resta sospesa in alto, le obiezioni sono tre note uguali, la risposta scende a casa.
fine=lambda n:I[n]+DUR[n]
VAL=[-10,-5,-3,2]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
c=I['risposta'];a,b=PA['alfonso0'],PA['lucrezia0'];corde(c+.3,c+a[1]+.2,VAL[:3],.08);put(mus,c+b[0],corda(9,1.4),.15);put(eff,c+b[1]+.4,fruscio(.8,120,600),.35)
corde(I['aula']+.4,fine('aula'),[-10,-3,2,1,1,1,-3,-10],.12)
f=I['pagina'];a,b=PA['lettore1'];w=b-a
for u,n in((.60,4),(.74,1),(.88,-3)):put(mus,f+a+w*u,corda(n,2.2),.13)
corde(f+b+2.2,fine('pagina'),[-5,2],.12)
corde(I['salta']+.3,fine('salta'),[-3,2,1],.11);corde(I['missione']+.4,fine('missione'),VAL,.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.6,[2,4,6,9],.18)
chiudi()
