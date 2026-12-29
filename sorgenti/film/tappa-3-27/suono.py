import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# La valigia (quattro note). Sei note che salgono a scatti sono i gradini; la rampa fa la stessa salita scivolando.
fine=lambda n:I[n]+DUR[n]
VAL=[-10,-5,-3,2]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
c=I['porta'];a,b=PA['alfonso0'],PA['lucrezia0'];corde(c+.3,c+a[1]+.2,VAL[:3],.08);put(eff,c+a[1]+.3,fruscio(.22,60,260),1.1);put(mus,c+b[0],corda(9,1.4),.15)
corde(I['parigi']+.4,fine('parigi'),[-10,-5,-3,2,4,2,-3],.12)
f=I['gradini'];a,b=PA['olympe1']
for i,n in enumerate((-10,-8,-7,-5,-3,-1)):put(mus,f+a+(b-a)*(.45+.09*i),corda(n,.7),.13)
put(eff,f+b+2.6,fruscio(2.0,80,420),.6)
for i,n in enumerate((-10,-8,-7,-5,-3,-1,2)):put(mus,f+b+2.7+i*.26,corda(n,2.4),.08)
f=I['pagina'];a,b=PA['lettore1'];w=b-a;put(mus,f+a+w*.50,corda(1,1.2),.13);put(mus,f+a+w*.78,corda(1,1.2),.13);put(mus,f+b+1.0,corda(-3,2.2),.13);put(mus,f+b+1.9,corda(2,2.4),.13)
corde(I['missione']+.4,fine('missione'),VAL[:3],.11)
put(eff,I['titolo'],fruscio(.8,150,1200),.30);corde(I['titolo']+.6,I['titolo']+2.6,[2,4,6,9],.16)
chiudi()
