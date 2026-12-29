import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
# La valigia (quattro note). La melodia perde note, una alla volta: resta riconoscibile, ma qualcuno manca.
fine=lambda n:I[n]+DUR[n]
VAL=[-10,-5,-3,2]
def corde(t0,t1,N,v=.14):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
c=I['uscita'];a,b=PA['alfonso0'],PA['lucrezia0'];corde(c+.3,c+a[1]+.2,VAL[:3],.08);put(mus,c+b[0],corda(9,1.4),.16);put(eff,c+b[1]+.4,fruscio(.8,120,600),.35)
corde(I['mulini']+.4,fine('mulini'),[-10,-3,2,1,-3,-8,-10],.13);put(eff,I['mulini'],fruscio(min(6,DUR['mulini']-.5),80,300),.12)
f=I['butto'];a,b=PA['lettore1'];M=[-10,-6,-5,-4,-3,0,1,2]
for k,(t0,L) in enumerate(((.3,M),(a+(b-a)*.55,[-10,-5,-3,2]),(b+.9,[-10,2]))):
    for i,n in enumerate(L):put(mus,f+t0+i*1.5/len(L),corda(n,1.4),.10)
put(mus,I['sancio']+.3,corda(-3,1.6),.12);put(eff,I['sancio']+DUR['sancio']*.45,fruscio(.6,150,800),.25)
corde(I['accorto']+.2,fine('accorto'),[-3,2],.12);corde(I['missione']+.4,fine('missione'),VAL,.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.6,[2,4,6,9],.18)
chiudi()
