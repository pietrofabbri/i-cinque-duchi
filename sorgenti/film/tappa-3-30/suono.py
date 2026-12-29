import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# La valigia (quattro note) si sente per intero solo qui, quando si apre: e la quarta nota arriva con Ercole e il mappamondo.
fine=lambda n:I[n]+DUR[n]
VAL=[-10,-5,-3,2]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
c=I['elenco'];put(eff,c+.2,fruscio(.7,120,600),.35);corde(c+1.0,fine('elenco'),[-10,-5],.11)
corde(I['studiolo']+.4,fine('studiolo'),[-10,-5,-3,2,4,2,-3,-5],.12)
f=I['ordine'];b=PA['isabella1'][1]
for t0,N in((b*.55,[-10,-5,-3,2]),(b+1.6,[2,-3,-10,-5])):
    put(eff,f+t0,fruscio(1.0,200,1400),.22);corde(f+t0,f+t0+1.1,N,.10)
corde(f+b+3.2,fine('ordine'),[-5,-3,2],.10)
put(mus,I['manca']+PA['lettore1'][0],corda(1,2.0),.13)
c=I['vuota'];put(eff,c+.6,fruscio(1.1,80,500),.5);corde(c+.9,c+PA['alfonso0'][0],VAL[:3],.13)
c=I['nave'];put(mus,c+.5,corda(2,3.4),.18);corde(c+PA['ercole0'][1]*.7,fine('nave'),[-5,2,6],.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.8,[-10,-5,-3,2,6,9],.17)
chiudi()
