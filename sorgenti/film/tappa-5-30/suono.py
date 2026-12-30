import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../attrezzi')
from suoni import *
fine=lambda n:I[n]+DUR[n]
def corde(t0,t1,N,v=.12):
    for i,n in enumerate(N):put(mus,t0+i*(t1-t0)/len(N),corda(n,2.6),v)
s=I['legge'];b=PA['lettore0'][1];corde(s+.6,fine('legge'),[4,8,11,16],.11);put(eff,s+b-.8,fruscio(1.2,900,3800),.10)
corde(I['carri']+.3,fine('carri'),[-8,-1,3,4,8],.11);corde(I['studio']+.3,fine('studio'),[1,4,8,3,6],.10);corde(I['traslochi']+.3,fine('traslochi'),[1,4,8,11],.11)
corde(I['pagine']+.3,fine('pagine'),[-8,1,4,8,11,13],.11);put(eff,I['acqua'],fruscio(DUR['acqua'],120,900),.30);put(eff,I['acqua']+.5,fruscio(.9,60,260),.5);corde(I['acqua']+.3,fine('acqua'),[-8,1,4,8],.13)
put(eff,I['titolo'],fruscio(.8,150,1200),.35);corde(I['titolo']+.6,I['titolo']+2.9,[-8,1,4,8,13],.16)
chiudi()
