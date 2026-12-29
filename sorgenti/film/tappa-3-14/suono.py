import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# La valigia (quattro note). La stessa melodia due volte: nella seconda cambia solo la prima nota.
fine=lambda n:I[n]+DUR[n]
VAL=[-10,-5,-3,2]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
c=I['nome'];a,b=PA['alfonso0'],PA['lucrezia0'];corde(c+.3,c+a[1]+.2,VAL[:3],.08);put(mus,c+b[0],corda(9,1.4),.16);put(eff,c+b[1]+.4,fruscio(.8,120,600),.35)
corde(I['casa']+.4,fine('casa'),[-10,-5,-3,2,-8,-5,-3,2],.12)
f=I['versioni'];a,b=PA['lettore1'];w=b-a
put(eff,f+1.2,fruscio(.4,200,1400),.25)
for i,n in enumerate((0,4,7)):put(mus,f+a+w*(.53+.14*i),corda(n,1.6),.12)
put(eff,f+b+2.4,fruscio(.5,150,900),.25)
for i,n in enumerate(VAL):put(mus,f+b+2.6+i*.5,corda(n,2.0),.11)
corde(I['perche']+.3,fine('perche'),[-3,2,1],.12);corde(I['missione']+.4,fine('missione'),VAL,.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.6,[2,4,6,9],.18)
chiudi()
