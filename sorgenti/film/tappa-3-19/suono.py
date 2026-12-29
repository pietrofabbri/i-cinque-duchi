import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# La valigia (quattro note). I segni sono tocchi secchi; quando diventano titolo o grassetto, la nota si apre in un accordo.
fine=lambda n:I[n]+DUR[n]
VAL=[-10,-5,-3,2]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
c=I['biglietto'];a,b=PA['alfonso0'],PA['lucrezia0'];corde(c+.3,c+a[1]+.2,VAL[:3],.08);put(mus,c+b[0],corda(9,1.4),.16);put(eff,c+b[1]+.4,fruscio(.8,120,600),.35)
corde(I['studio']+.4,fine('studio'),[-10,-5,-1,0,-3,-8,-10],.13)
f=I['segni'];a,b=PA['lettore1'];w=b-a
put(mus,f+.4,corda(9,.4),.10)
for q,A in((.55,[-10,-3,2]),(.87,[-10,-1,4])):
    put(eff,f+a+w*q,fruscio(.2,300,1600),.2)
    for i,n in enumerate(A):put(mus,f+a+w*q+.1+i*.04,corda(n,2.2),.11)
corde(I['asterisco']+.3,fine('asterisco'),[-3,2,1],.12);corde(I['missione']+.4,fine('missione'),VAL[:3],.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.6,[2,4,6,9],.18)
chiudi()
